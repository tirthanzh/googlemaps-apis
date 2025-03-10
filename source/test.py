from .lib.places import Places


async def main():
    places = Places()
    places.init()

    await places.directionSearch("Bekasi", "Bandung Barat", "rest area")
    await places.close()


from asyncio import run

run(main())
