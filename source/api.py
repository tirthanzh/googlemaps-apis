from fastapi import FastAPI, HTTPException
from uvicorn import run
from dotenv import load_dotenv
from urllib.parse import unquote_plus
from typing import Dict, Any
import re

load_dotenv()
import os
from . import GooglemapsAPIs

app = FastAPI(
    title="Googlemaps APIs",
    version="1.0.2",
    description="As new endpoints are requested, it is likely that this api will be able to get all googlemaps data.</br>Contact creator <a href='https://t.me/me_tirtha' title='Tirtha, Scrapper Enginner'>Tirtha</a>",
)
googlemapsapis = GooglemapsAPIs()

googlemapsapis.init()


@app.get(
    "/photos_reviews",
    tags=["Media"],
    name="Photos or videos review of place",
)
async def route_photos_reviews(
    url: str, categoryId: str | None = None, nextCursor: str | None = None
):
    return await googlemapsapis.getListentityPhotos(url, categoryId, nextCursor)


@app.get("/category_id", tags=["Media"], name="Get Category Id of place")
async def route_categoryId(url: str):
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
async def route_search_place(
    keyword: str, place_specific: str = None, next_cursor: Dict[str, Any] = None
):
    return await googlemapsapis.search(keyword, place_specific, next_cursor)


@app.get("/detail_place", tags=["Place"], name="Get details of place")
async def route_detail_place(url: str):
    if m := re.search(r"^http(s)?://.*/maps/place/([^/]+).+/data=!.+", url):
        k = unquote_plus(m.group(2))
        link = url.replace("/place/", "/search/")
        requiredInput = await googlemapsapis.extractFirstHtmlSearch(link, k)
        return requiredInput["items"][0]
    else:
        raise HTTPException(status_code=400, detail="Invalid URL")


run(app, host="0.0.0.0", port=int(os.getenv("PORT")))
