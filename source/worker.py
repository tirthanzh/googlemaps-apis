from . import GooglemapsAPIs
from .helper.fs import FilePack


list_search_nearby = [
    "klinik",
    "apotek",
    "rumah sakit",
    "restaurant",
]

jobs = ["Bandung", "Riau", "Tangerang", "Bali", "Papua Barat"]


googlemapsapis = GooglemapsAPIs()

googlemapsapis.init()


async def work(job: str):
    result = None
    for search in list_search_nearby:
        res = await googlemapsapis.search(search, job)
        if not result:
            result = res
            result["neary_by"]["search_link"] = [result["neary_by"]["search_link"]]
        else:
            result["neary_by"]["search_link"].append(res["neary_by"]["search_link"])
            result["items"].extend(res["items"])
            print(len(result["items"]), len(res["items"]))

    items = [a[1] for a in {i["item_id"]: i for i in result["items"]}.items()]
    result["items"] = googlemapsapis.sort_by_distance(
        items, *result["neary_by"]["coordinate"]
    )
    result["size"] = len(result["items"])
    FilePack("temp/worker1.json", "w").wjson(result, 2)


async def main():
    await work(jobs[0])

    await googlemapsapis.close()


import asyncio

asyncio.run(main())
