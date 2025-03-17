from .lib.places import Places


async def main():
    places = Places()
    places.init()

    await places.searchByLocation(-6.2527692, 106.7606981, "resto")
    await places.close()


from asyncio import run

run(main())
