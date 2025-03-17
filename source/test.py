from .lib.places import Places


async def main():
    places = Places()
    places.init()

    await places.searchByLocation(-6.2393193, 106.7323929, "restaurant")
    await places.close()


from asyncio import run

run(main())
