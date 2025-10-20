from httpx import AsyncClient
from typing import Callable

session = AsyncClient()


async def main():
    from . import GooglemapsAPIs

    googlemapsapis = GooglemapsAPIs()
    googlemapsapis.init()
    print(await googlemapsapis.searchByLocation(-6.205577950635714, 106.88486660474172, "", True))
    


if __name__ == "__main__":
    from asyncio import run

    run(main())
