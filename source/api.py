from fastapi import FastAPI, Depends, HTTPException, status, Body, Query
from uvicorn import run
from dotenv import load_dotenv

load_dotenv()
from urllib.parse import unquote_plus
from typing import Dict, Any
import re
from typing import Annotated

import jwt
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jwt.exceptions import InvalidTokenError
from passlib.context import CryptContext
from pydantic import BaseModel

from fastapi_cache import FastAPICache
from fastapi_cache.backends.redis import RedisBackend
from redis import asyncio as aioredis

from bs4 import BeautifulSoup


import os
from . import GooglemapsAPIs
from source.lib.user_database import UserDatabase
from source.lib.direct import DirectController
from source.route_warps import show_errors


app = FastAPI(
    title="Googlemaps APIs",
    version="3.1.7",
    description="As new endpoints are requested, it is likely that this api will be able to get all googlemaps data.</br>Contact creator <a href='https://t.me/me_tirtha' title='Tirtha, Scrapper Enginner'>Tirtha</a>",
)

redis_url = "redis://192.168.20.175:6379/3"


@app.on_event("startup")
async def startup():
    redis = aioredis.from_url(redis_url)
    FastAPICache.init(RedisBackend(redis), prefix="fastapi-cache")


from fastapi_cache.decorator import cache

SECRET_KEY = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"
ALGORITHM = "HS256"


class Token(BaseModel):
    access_token: str


class TokenData(BaseModel):
    username: str | None = None


class User(BaseModel):
    username: str
    disabled: bool | None = None


class UserInDB(User):
    hashed_password: str


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

db_user = UserDatabase()


def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password):
    return pwd_context.hash(password)


def get_user(username: str):
    return UserInDB(**db_user.get_user(username))


def authenticate_user(username: str, password: str):
    user = get_user(username)
    if not user:
        return False
    if not verify_password(password, user.hashed_password):
        return False
    return user


def create_access_token(data: dict):
    to_encode = data.copy()
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
        token_data = TokenData(username=username)
    except InvalidTokenError:
        raise credentials_exception
    user = get_user(username=token_data.username)
    if user is None:
        raise credentials_exception
    return user


async def get_current_active_user(
    current_user: Annotated[User, Depends(get_current_user)],
):
    if current_user.disabled:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user


@app.post("/token")
@show_errors
async def login_for_access_token(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
) -> Token:
    user = authenticate_user(form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = create_access_token(data={"sub": user.username})
    return Token(access_token=access_token, token_type="bearer")


# app.add_middleware(AuthMiddleware)
googlemapsapis = GooglemapsAPIs()

googlemapsapis.init()


async def extract_redirect(url: str, stop_predict=None):
    if callable(stop_predict):
        if stop_predict(url):
            return url

    response = await googlemapsapis.req.get(url, headers={})

    redirect = response.headers.get("location")

    if redirect:
        return await extract_redirect(redirect)
    return url


@app.get(
    "/photos_reviews",
    tags=["Media"],
    name="Photos or videos review of place",
)
@cache(expire=86400)
@show_errors
async def route_photos_reviews(
    url: str,
    current_user: Annotated[User, Depends(get_current_active_user)],
    categoryId: str | None = None,
    nextCursor: str | None = None,
):
    return await googlemapsapis.getListentityPhotos(url, categoryId, nextCursor)


@app.get("/category_id", tags=["Media"], name="Get Category Id of place")
@cache(expire=86400)
@show_errors
async def route_categoryId(
    url: str, current_user: Annotated[User, Depends(get_current_active_user)]
):
    return (await googlemapsapis.getListentityPhotos(url))["category_ids"]


search_place_description = """
Request body for next_cursor object.\n
2 function in this endpoint.
1. **search anyting with keywords**:
    - fill: input `keyword` name of places
    - return: list of places
    - can have next cursor
    - used for get all places by keyword
2. **search specific place**:
    - fill: input `place_specific` name/url of place, and `keyword` name of places, search places in nearby on `place_specific`
    - return: list of places
    - cant have next cursor, next_cusor always null
    - used for get 20 places in nearby, place_specific is required
"""


@app.post(
    "/search_places",
    tags=["Place"],
    name="Search places by keyword",
    description=search_place_description,
)
@show_errors
async def route_search_place(
    keyword: str,
    current_user: Annotated[User, Depends(get_current_active_user)],
    place_specific: str = None,
    use_web_result: bool = False,
    next_cursor: Dict[str, Any] = None,
):
    return await googlemapsapis.search(
        keyword, place_specific, next_cursor, use_web_result=use_web_result
    )


directcontroller = DirectController()


@app.get(
    "/direct_location",
    tags=["Direct"],
)
@cache(expire=900)
@show_errors
async def return_test(
    current_user: Annotated[User, Depends(get_current_active_user)],
    start_location: str = Query(),
    end_location: str = Query(),
    type: str = Query("best", enum=["best", "car", "motorcycles"], description="type"),
):
    try:
        response = await directcontroller.get_data_direct(
            start_location=start_location, end_location=end_location, type=type
        )
        if response:
            return response
        else:
            return HTTPException(status_code=500, detail=f"Error status: {str(e)}")
    except Exception as e:
        return HTTPException(status_code=500, detail=f"Error status: {str(e)}")


@app.get(
    "/search_places_by_rute",
    tags=["Place"],
    name="Search places by keyword in direction/rute",
    description="find places on road in rute",
)
@cache(expire=86400)
@show_errors
async def route_search_place(
    keyword: str,
    current_user: Annotated[User, Depends(get_current_active_user)],
    from_location: str = None,
    dest_location: str = None,
    use_web_result: bool = False,
):
    return await googlemapsapis.directionSearch(
        from_location, dest_location, keyword, use_web_result=use_web_result
    )


@app.get("/review_place", tags=["Review"], name="Get reviews of place")
@cache(expire=3600)
@show_errors
async def route_review_place(
    current_user: Annotated[User, Depends(get_current_active_user)],
    url: str = None,
    next_cursor: str = None,
):
    if next_cursor:
        return await googlemapsapis.get_next_reviews(next_cursor)
    if url:
        return await googlemapsapis.get_first_reviews(url)
    return HTTPException(400, "one of “url” or “next_cursor” must have a value of")


@app.get("/detail_place", tags=["Place"], name="Get details of place")
@cache(expire=86400)
@show_errors
async def route_detail_place(
    url: str,
    current_user: Annotated[User, Depends(get_current_active_user)],
    use_web_result: bool = False,
):
    if m := re.search(r"^http(s)?://.*/maps/place/([^/]+).+/data=!.+", url):
        k = unquote_plus(m.group(2))
        link = url.replace("/place/", "/search/")
        requiredInput = await googlemapsapis.extractFirstHtmlSearch(
            link, k, use_web_result=use_web_result
        )

        return requiredInput["items"][0]
    elif url.startswith("https://maps.app.goo.gl/"):
        res = await googlemapsapis.req.get(url)
        link = res.headers.get("location")
        if not link:
            return HTTPException(404, "link not found")
        if m := re.finditer(
            r"http(s)?:\/\/maps\.google\.com\?q\=[^\&]+\&ftid=([^\&]+)", link
        ).__next__():
            id = list(m.groups())[-1]
            return await googlemapsapis.extractByItemId(id)

        else:
            k = unquote_plus(link.split("/maps/place/")[1].split("/data=")[0])
        # link = link.replace("/place/", "/search/")
        try:
            requiredInput = await googlemapsapis.extractFirstHtmlSearch(
                link, k, use_web_result=use_web_result
            )

            return requiredInput["items"][0]
        except:
            print("error try with next method")
            id = re.finditer(r"!1s(0x[^\:]+:0x[^\!]+)", link).__next__().group(1)
            print(id, link)
            result = await googlemapsapis.extractByItemId(
                id, use_web_result=use_web_result
            )
            print(result)
            return result
    elif url.startswith("https://share.google/"):
        url = await extract_redirect(url)
        keyword = unquote_plus(re.finditer(r"\&q\=([^&]+)", url).__next__().group(1))
        return (await googlemapsapis.search(keyword))["items"][0]

    else:
        return (await googlemapsapis.search(url))["items"][0]


@app.get("/detail_place_v2", tags=["Place"], name="Get details of place")
@cache(expire=86400)
@show_errors
async def route_detail_place_v2(
    urlv2_or_itemId: str,
    current_user: Annotated[User, Depends(get_current_active_user)],
    use_web_result: bool = False,
):
    return await googlemapsapis.extractByItemId(urlv2_or_itemId, use_web_result)


@app.get("/search_places_by_loc", tags=["Place"], name="Search places by location")
@cache(expire=86400)
@show_errors
async def route_search_place_by_loc(
    current_user: Annotated[User, Depends(get_current_active_user)],
    keyword: str,
    lat: float,
    lng: float,
    use_web_result: bool = False,
):
    return await googlemapsapis.searchByLocation(
        lat, lng, keyword, use_web_result=use_web_result
    )


@app.get("/address_by_loc", tags=["Location"], name="Get address by location")
@cache(expire=86400)
@show_errors
async def route_address_by_loc(
    current_user: Annotated[User, Depends(get_current_active_user)],
    lat: float,
    lng: float,
):
    return await googlemapsapis.searchByLocation(lat, lng, "", True)


@app.get("/health", tags=["monitoring"])
@show_errors
def route_health():
    return True


if __name__ == "__main__":
    # run(app, host="0.0.0.0", port=int(os.getenv("PORT")), workers=5, reload=False)
    run(
        "source.api:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT")),
        # workers=1,
        workers=5,
    )
