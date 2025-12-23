from dotenv import load_dotenv
load_dotenv()
from source.route_warps import show_errors
from httpx import AsyncClient, Timeout
from srsly import json_loads, write_json
from . import GooglemapsAPIs


async def main():

    googlemaps = GooglemapsAPIs()
    googlemaps.init()

    for keyword in [
        "JL JAMIN GINTING ( TEPATNYA DI GEREJA GBKP TIGA BARU ), RT -, RW -, TITIK KOORDINAT -",
        "JL PELABUHAN II, RT 001, RW 004, TITIK KOORDINAT -",
        "JL BLOK MEKAR JAYA, RT 029, RW 007, TITIK KOORDINAT -",
        "JL UMUM SALAMAN - PANCAR TEPATNYA DI DSN. BRENGKEL, RT -, RW -, TITIK KOORDINAT -7,5795019 1101325522",
        "JL MESJID TAQWAN NO 30, RT -, RW -, TITIK KOORDINAT -",
        "Sekitaran Rumah Pelapor",
        "JL LUMBA LUMBA I NO. 140B, RT 02, RW 15, TITIK KOORDINAT -",
        "JL KRG MAKKAWARI, RT -, RW -, TITIK KOORDINAT -"
    ]:
        print(await googlemaps.search(keyword))

    

if __name__ == "__main__":
    from asyncio import run

    run(main())
