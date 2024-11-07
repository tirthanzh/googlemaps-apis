from fastapi import FastAPI
from uvicorn import run
from dotenv import load_dotenv
from typing import Dict, Any

load_dotenv()
import os
from . import GooglemapsAPIs

app = FastAPI(
    title="Googlemaps APIs",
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


@app.post("/search_places", tags=["Place"], name="Search places by keyword")
async def route_search_place(
    keyword: str, place_specific: str = None, next_cursor: Dict[str, Any] = None
):
    return await googlemapsapis.search(keyword, place_specific, next_cursor)


run(app, host="0.0.0.0", port=int(os.getenv("PORT")))
