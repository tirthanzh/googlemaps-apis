from .lib.places import Places


async def main():
    places = Places()
    places.init()

    await places.directionSearch("bandung", "jakarta", "rest area")
    await places.close()


from asyncio import run

run(main())
