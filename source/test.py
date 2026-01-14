from dotenv import load_dotenv
load_dotenv()
from .lib.hotels import Hotels


async def main():

    hotel = Hotels()
    hotel.init()
    
    # await hotel.fetch_detail("0x2dd2409b0e5e80db:0x3d410f454cdae814!-8.8036174!115.2331825!/g/1tg83ryq!VSlmab6yNeSNseMP0ImU0QY!ChlIb3RlbHMgbmVhciBCYWxpIDQtNSBzdGFykgEMcmVzb3J0X2hvdGVsqgFOEAEqCiIGaG90ZWxzKCYyHxABIhtRbThhNLa_M36ZtdbDVEX5Zxfr9TplIJsd9vkyHRACIhlob3RlbHMgbmVhciBiYWxpIDQgNSBzdGFy4AEA!Grand Hyatt Bali")
    await hotel.search("Bali", (4, 5))
    

if __name__ == "__main__":
    from asyncio import run

    run(main())
