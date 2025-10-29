from httpx import AsyncClient
import re
import json
from urllib.parse import unquote_plus

session = AsyncClient()


async def main():
    from . import GooglemapsAPIs

    googlemapsapis = GooglemapsAPIs()
    googlemapsapis.init()

    async def extract_redirect(url: str, stop_predict=None):
        if callable(stop_predict):
            if stop_predict(url):
                return url

        response = await googlemapsapis.req.get(url, headers={})

        redirect = response.headers.get("location")

        if redirect:
            return await extract_redirect(redirect)
        return url
    

    NOMAL_LINK_EXP = re.compile(r"http(s)?\:\/\/www\.google\.com\/maps\/place\/[^\/]+\/@[\-\d\.]+\,")
    UNNOMAL_LINK_EXP = re.compile(r"http(s)?\:\/\/www\.google\.com\/maps\/place\/[^\/]+\/data=\!")
    UNNOMAL_LINK_EXP2 = re.compile(r"http(s)?\:\/\/www\.google\.com\/maps\?q=")
    SHARE_GMAPS_EXP = re.compile(r"http(s)?\:\/\/maps\.app\.goo\.gl/")
    SHARE_GOOGLE_EXP = re.compile(r"http(s)?\:\/\/share\.google\/")
    EXTRACT_KEYWORD_EXP = re.compile(r"\&q\=([^&]+)")

    async def handle_detail_place(url: str):
        url = url.strip()
        if NOMAL_LINK_EXP.match(url) or UNNOMAL_LINK_EXP.match(url) or UNNOMAL_LINK_EXP2.match(url):
            return await googlemapsapis.extractFirstHtmlSearch(url)
        if SHARE_GMAPS_EXP.match(url):
            url = await extract_redirect(url)
            return await handle_detail_place(url)
        if SHARE_GOOGLE_EXP.match(url):
            url = await extract_redirect(url)
            keyword = unquote_plus(EXTRACT_KEYWORD_EXP.finditer(url).__next__().group(1))
            return await googlemapsapis.search(keyword)
        print(url)
        raise Exception("unimplemented")
            

    
    fd = open("temp/testing", "w")

    for url in [
        # "https://maps.app.goo.gl/4itcXzNB3s215dEY8?g_st=ipc",
        # "https://maps.app.goo.gl/wcNCR1PAryLWi3Hu9?g_st=ipc",
        # "https://maps.app.goo.gl/h3fjtR2WhoH22Sqr6",
        # "https://maps.app.goo.gl/47e3TJoWjJThu5mp7"
        # "https://maps.app.goo.gl/yq3eRSVXSV2e2bNc9?g_st=ipc",
        # "https://maps.app.goo.gl/K284d6mDi3fWPzVZA?g_st=ipc",
        # "https://maps.app.goo.gl/mGLfbjLpaYdNDYqX6?g_st=ipc",
        # "https://maps.app.goo.gl/nGJZgGgXtGWbovjPA?g_st=ipc",
        # "https://www.google.com/maps/place/Pejaten+village/@-6.2841857,106.7835985,13.35z/data=!4m6!3m5!1s0x2e69f387cd6bc589:0x2d11e0f500710979!8m2!3d-6.2801726!4d106.8290117!16s%2Fg%2F1237d8l8?entry=ttu&g_ep=EgoyMDI1MTAyMC4wIKXMDSoASAFQAw%3D%3D",
        # "https://maps.app.goo.gl/epEgQB4DZqKEz9h67",
        # "https://share.google/meIFMxf2OC289hRE3",
        # "https://maps.app.goo.gl/pLBcnTYNrk5NT3LJA",
        # "https://www.google.com/maps/place/Bintaro+Plaza/@-6.2727177,106.7316176,15z/data=!3m1!4b1!4m6!3m5!1s0x2e69f068c3a99685:0x7857d07e357e2606!8m2!3d-6.2727178!4d106.7419173!16s%2Fg%2F11ddx7d_zc?entry=ttu&g_ep=EgoyMDI1MTAyMC4wIKXMDSoASAFQAw%3D%3D",
        # "https://maps.app.goo.gl/2aWcyyUh3qTQz6ji6",
        # "https://share.google/CFPKui4GRniWDzetD",
        # "https://maps.app.goo.gl/Tcb8pRYu23UMh4H97",
        # "https://www.google.com/maps/place/Aviary+Hotel+Bintaro/@-6.2740667,106.7082541,15.1z/data=!4m9!3m8!1s0x2e69fa9c4fbb29c1:0x3ead378cfe048185!5m2!4m1!1i2!8m2!3d-6.2721229!4d106.7125521!16s%2Fg%2F11c5nbnz5s?entry=ttu&g_ep=EgoyMDI1MTAyMC4wIKXMDSoASAFQAw%3D%3D",
        # "https://maps.app.goo.gl/NWP4Xsstb1t6Y5PF8",
        # "https://maps.app.goo.gl/WhQ7ftojrSGxFbHaA",
        # "https://www.google.com/maps/place/Grand+Mercure+Kemayoran/@-6.1757661,106.8526395,13.6z/data=!4m9!3m8!1s0x2e69f591f9506b29:0x56298d0e7de66992!5m2!4m1!1i2!8m2!3d-6.1538059!4d106.8495936!16s%2Fg%2F11bwfknxn1?entry=ttu&g_ep=EgoyMDI1MTAyMC4wIKXMDSoASAFQAw%3D%3D",
        # "https://maps.app.goo.gl/dpoHK3cZ9CNt4rmEA",
        # "https://maps.app.goo.gl/PGggNFnb8oh5XxZK6",
    ]:
        
        fd.write(f"\n\n[{url}]\n {json.dumps(await handle_detail_place(url), indent=2)}")


    print(await googlemapsapis.search("lampung"))

if __name__ == "__main__":
    from asyncio import run

    run(main())
