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



import os
from . import GooglemapsAPIs, GmapsUrl
from source.lib.places import redis as redis_place
from source.lib.user_database import UserDatabase
from source.lib.direct import DirectController
from source.route_warps import show_errors
from source.lib.hotels import Hotels

hotels = Hotels()

hotels.init()


app = FastAPI(
    title="Googlemaps APIs",
    version="3.6.0",
    description="As new endpoints are requested, it is likely that this api will be able to get all googlemaps data.</br>Contact creator <a href='https://t.me/me_tirtha' title='Tirtha, Scrapper Enginner'>Tirtha</a>",
)


@app.on_event("startup")
async def startup():
    redis = aioredis.Redis(host=os.getenv("REDIS_HOST"), port=int(os.getenv("REDIS_PORT")), password=os.getenv("REDIS_PASS") if os.getenv("REDIS_PASS") else None)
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
fitur yang dinonaktifkan: next_cursor.

fitur yang tersedia:

1. `keyword` dapat di isi kata kunci atau url

2. `place_specific` dapat di isi kata kunci atau url atau coordinate


kegunaan:
1. dapat mencari tempat berdasarkan keyword, atau url dan `place_specific` adalah nearby search
2. nearby search untuk mencari tempat disekitar `place_specific` yang diinputkan

SOP input:
1. `keyword`:
    - dapat berupa kata kunci namun tidak memiliki kata kunci khusus seperti "ke/di/dari" dan sebagainya contoh yang tidak boleh "Jakarta ke surabaya".
    - dapat berupa url dengan format seperti "https://www.google.com/maps/place/The+cafe+pinggir+X/@-6.2754466,106.6846792,17z/data=!3m1!4b1!4m6!3m5!1s0x2e69fb07b613b2af:0xccc122ebeec8020d!8m2!...".

2. `place_specific`:
    - dapat berupa kata kunci seperti nama tempat.
    - dapat berupa url dengan format seperti "https://www.google.com/maps/place/The+cafe+pinggir+X/@-6.2754466,106.6846792,17z/data=!3m1!4b1!4m6!3m5!1s0x2e69fb07b613b2af:0xccc122ebeec8020d!8m2!...".
    - dapat berupa koordinat dengan format seperti "-6.2754466,106.6846792" <latitude,longitude>.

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
    result = await googlemapsapis.search(
        keyword, place_specific, next_cursor, use_web_result=use_web_result
    )
    if "error" in result:
        from fastapi.responses import JSONResponse
        suggestion = GooglemapsAPIs.extract_suggestion(await googlemapsapis.fetch_suggestion(keyword, round(-6.2717952, 7), round(106.6910036, 7)))
        next_result = []
        for sug in suggestion:
            if sug.get("item_id"):
                try:
                    res = await googlemapsapis.extractByItemId(sug.get("item_id"), use_web_result)
                    next_result.append(res)
                except:
                    print("failed for suggestion next handle: ", sug)

        if len(next_result) > 0:
            import hashlib
            import json
            name_cache = f"fastapi-cache:places:{hashlib.md5(
                f'{keyword}-{place_specific}-{next_cursor}-{use_web_result}'.encode()
            ).hexdigest()}"
            next_result = {
                "items": next_result,
                "size": len(next_result),
                "next_cursor": None,
            }
            try:
                redis_place.set(name_cache, json.dumps(next_result), ex=86400)
            except: pass
            return next_result
        return JSONResponse({ "error": "Not found" }, 404)
    return result
    


directcontroller = DirectController()


@app.get(
    "/direct_location",
    tags=["Direct"],
)
@cache(expire=900)
@show_errors
async def route_direct_location(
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
    "/direction_summary",
    tags=["Direct"],
)
@show_errors
async def route_direction_summary(
    current_user: Annotated[User, Depends(get_current_active_user)],
    origin_lat: float,
    origin_lng: float,
    destination_lat: float,
    destination_lng: float
):
    return await googlemapsapis.summary_direction(
        (origin_lat, origin_lng),
        (destination_lat, destination_lng)
    )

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


@app.get("/hotels/search", tags=["Hotel"])
@show_errors
async def search_hotel_route(
    current_user: Annotated[User, Depends(get_current_active_user)],
    near_in: str,
    hotel_class_start: int,
    hotel_class_end: int,
):
    return await hotels.search(near_in, (hotel_class_start, hotel_class_end))

        


@app.get("/detail_place", tags=["Place"], name="Get details of place")
@cache(expire=86400)
@show_errors
async def route_detail_place(
    url: str,
    current_user: Annotated[User, Depends(get_current_active_user)],
    use_web_result: bool = False,
):
    return await googlemapsapis.detailPlace(GmapsUrl.from_url(url))

@app.get("/detail_place_v2", tags=["Place"], name="Get details of place")
@cache(expire=86400)
@show_errors
async def route_detail_place_v2(
    urlv2_or_itemId: str,
    current_user: Annotated[User, Depends(get_current_active_user)],
    use_web_result: bool = False,
):
    try:
        item_id = next(re.finditer(r"0x.{16}:0x.{16}", urlv2_or_itemId, re.DOTALL))
    except:
        HTTPException(400, {"error": "invalid urlv2_or_itemId"})
    gmaps_url = GmapsUrl.from_url("https://www.google.com/maps/place/Kedai+123+Bintaro/@-6.2717936,106.6893312,14z/data=!4m10!1m2!2m1!1scoffee+shop+!3m6!1s0x2e69fbc427e3767b:0x1f42acba2ea1c621!8m2!3d-6.2735118!4d106.6884588!15sCgtjb2ZmZWUgc2hvcFoNIgtjb2ZmZWUgc2hvcJIBC2NvZmZlZV9zaG9wmgFEQ2k5RFFVbFJRVU52WkVOb2RIbGpSamx2VDJ4V1VGcElSbWxUUmxZeFkxaGpNMkZVWkdsaU1scEpUakpHZVdSclJSQULgAQD6AQQIABA4!16s%2Fg%2F11g2xccnj0?entry=ttu&g_ep=EgoyMDI2MDIxMS4wIKXMDSoASAFQAw%3D%3D")
    gmaps_url.item_id = item_id.group(0)
    return await googlemapsapis.detailPlace(gmaps_url)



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
@cache(expire=86400 / 2)
@show_errors
async def route_address_by_loc(
    current_user: Annotated[User, Depends(get_current_active_user)],
    lat: float,
    lng: float,
):
    return await googlemapsapis.getAddressByCoordinate(lat, lng)


@app.get("/suggestion", tags=["Suggestion"], name="Get suggestion list by keyword")
@cache(expire=86400 / 2)
@show_errors
async def suggestion(current_user: Annotated[User, Depends(get_current_active_user)], keyword: str, lat: float = -6.2717952, lng: float = 106.6910036):
    return GooglemapsAPIs.extract_suggestion(await googlemapsapis.fetch_suggestion(keyword, round(lat, 7), round(lng, 7)))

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
