from dotenv import load_dotenv
load_dotenv()
from source.route_warps import show_errors
from httpx import AsyncClient, Timeout
from srsly import json_loads, write_json
from . import GooglemapsAPIs


async def main():

    googlemaps = GooglemapsAPIs()
    googlemaps.init()

    print(await googlemaps.getAddressByCoordinate(-6.2717952,106.6864119))

    

if __name__ == "__main__":
    from asyncio import run

    run(main())
