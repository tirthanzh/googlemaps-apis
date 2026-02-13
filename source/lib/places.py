from dotenv import load_dotenv

load_dotenv()

from .baseclass import BaseClass, re
from json import loads
from urllib.parse import quote_plus, unquote_plus
from time import time
from .extractor_place import ExtractorPlace
from .extract_region_response import ExtractRegionResponse
from jmespath.exceptions import JMESPathTypeError
from jmespath import compile
from traceback import print_exception

headers = {
    "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "accept-language": "en",
    "cache-control": "max-age=0",
    "priority": "u=0, i",
    "sec-ch-ua": '"Chromium";v="130", "Google Chrome";v="130", "Not?A_Brand";v="99"',
    "sec-ch-ua-arch": '"x86"',
    "sec-ch-ua-bitness": '"64"',
    "sec-ch-ua-full-version-list": '"Chromium";v="130.0.6723.69", "Google Chrome";v="130.0.6723.69", "Not?A_Brand";v="99.0.0.0"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-model": '""',
    "sec-ch-ua-platform": '"Linux"',
    "sec-ch-ua-platform-version": '"6.8.0"',
    "sec-ch-ua-wow64": "?0",
    "sec-fetch-dest": "document",
    "sec-fetch-mode": "navigate",
    "sec-fetch-site": "none",
    "sec-fetch-user": "?1",
    "service-worker-navigation-preload": "true",
    "upgrade-insecure-requests": "1",
    "user-agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36",
    "x-browser-channel": "stable",
    "x-browser-copyright": "Copyright 2024 Google LLC. All rights reserved.",
    "x-browser-validation": "3gQbjS+guBpGZLzijx6RZ1VZHAA=",
    "x-browser-year": "2024",
}

templatePbSearch = "!4m12!1m3!1d63462.474160147576!2d106.7970297!3d-6.210227199999999!2m3!1f0!2f0!3f0!3m2!1i1318!2i649!4f13.1!7i20!8i20!10b1!12m37!1m2!18b1!30b1!2m3!5m1!6e2!20e3!6m13!4b1!49b1!63m0!66b1!74i150000!75b1!85b1!89b1!91b1!114b1!149b1!196b1!206b1!10b1!12b1!13b1!14b1!16b1!17m1!3e1!20m4!5e2!6b1!8b1!14b1!46m1!1b0!94b1!96b1!19m4!2m3!1i360!2i120!4i8!20m57!2m2!1i203!2i100!3m2!2i4!5b1!6m6!1m2!1i86!2i86!1m2!1i408!2i240!7m42!1m3!1e1!2b0!3e3!1m3!1e2!2b1!3e2!1m3!1e2!2b0!3e3!1m3!1e8!2b0!3e3!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e9!2b1!3e2!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e10!2b0!3e4!2b1!4b1!9b0!22m2!1sW_soZ8b6C5eTseMPoozP2Ac!7e81!24m108!1m29!13m9!2b1!3b1!4b1!6i1!8b1!9b1!14b1!20b1!25b1!18m18!3b1!4b1!5b1!6b1!13b1!14b1!17b1!21b1!22b1!25b1!27m1!1b0!28b0!32b0!33m1!1b0!34b0!36e1!5m5!2b1!5b1!6b1!7b1!10b1!10m1!8e3!11m1!3e1!14m1!3b1!17b1!20m2!1e3!1e6!24b1!25b1!26b1!29b1!30m1!2b1!36b1!39m3!2m2!2i1!3i1!43b1!52b1!54m1!1b1!55b1!56m1!1b1!65m5!3m4!1m3!1m2!1i224!2i298!71b1!72m19!1m5!1b1!2b1!3b1!5b1!7b1!4b1!8m10!1m6!4m1!1e1!4m1!1e3!4m1!1e4!3sother_user_reviews!6m1!1e1!9b1!89b1!98m3!1b1!2b1!3b1!103b1!113b1!114m3!1b1!2m1!1b1!117b1!122m1!1b1!125b0!126b1!127b1!26m4!2m3!1i80!2i92!4i8!30m28!1m6!1m2!1i0!2i0!2m2!1i530!2i649!1m6!1m2!1i1268!2i0!2m2!1i1318!2i649!1m6!1m2!1i0!2i0!2m2!1i1318!2i20!1m6!1m2!1i0!2i629!2m2!1i1318!2i649!34m19!2b1!3b1!4b1!6b1!7b1!8m6!1b1!3b1!4b1!5b1!6b1!7b1!9b1!12b1!14b1!20b1!23b1!25b1!26b1!37m1!1e81!42b1!46m1!1e4!47m0!49m9!3b1!6m2!1b1!2b1!7m2!1e3!2b1!8b1!9b1!50m15!1m11!2m7!1u3!4sBuka+sekarang!5e1!9s0ahUKEwiCkZOrkcOJAxWXSWwGHSLGE3sQ_KkBCMAGKBY!10m2!3m1!1e1!3m1!1u3!4BIAE!2e2!3m1!3b1!59BQ2dBd0Fn!61b1!67m3!7b1!10b1!14b0!69i711"
templatePbSearchDetail = "!4m7!3m6!1s0x2e69fb81d3659859:0x83a7983ca17aa370!8m2!3d-6.2808121!4d106.7028206!16s%2Fg%2F11p101lq45!19sChIJWZhl04H7aS4RcKN6oTyYp4M"
templatePbDirection = "!1m6!1sBekasi, Kota Bks, Jawa Barat!2s0x2e698c6900964f69:0xd00495351896398!3m2!3d-6.2382699!4d106.97557259999999!6e0!1m6!1sTangerang Selatan, Kota Tangerang Selatan, Banten!2s0x2e69fab10419c095:0x8706481c2c4aafe4!3m2!3d-6.2835218!4d106.7112933!6e0!3m15!1m3!1d635192.7475345043!2d106.51102958649133!3d-6.286902967569204!2m3!1f0!2f0!3f0!3m2!1i1041!2i961!4f13.1!6m2!1f0!2f0!6m39!1m5!18b1!30b1!31m1!1b1!34e1!2m3!5m1!6e2!20e3!4b0!6m9!49b1!66b1!74i150000!85b1!91b1!114b1!149b1!193b1!206b1!10b1!12b1!13b1!14b1!16b1!17m2!3e1!3e1!20m6!1e0!2e3!5e2!6b1!8b1!14b1!46m1!1b0!96b1!8m1!1e0!15m4!1sMrjOZ_v8GLLH4-EPus64uQc!4m1!2i13227!7e81!20m28!1m6!1m2!1i0!2i0!2m2!1i530!2i961!1m6!1m2!1i991!2i0!2m2!1i1041!2i961!1m6!1m2!1i0!2i0!2m2!1i1041!2i20!1m6!1m2!1i0!2i941!2m2!1i1041!2i961!27b1!28m0!40i722!47m2!8b1!10e2"
templatePbSearchDirectionFirst = "!4m15!1m3!1d317621.3751222036!2d106.67895952805891!3d-6.245829256638144!2m3!1f0!2f0!3f0!3m2!1i1041!2i961!4f13.1!6m2!1f0!2f0!7i20!10b1!12m25!1m5!18b1!30b1!31m1!1b1!34e1!2m3!5m1!6e2!20e3!4b0!10b1!12b1!13b1!16b1!17m1!3e1!20m4!5e2!6b1!8b1!14b1!46m1!1b0!96b1!19m4!2m3!1i360!2i120!4i8!20m48!2m2!1i203!2i100!3m2!2i4!5b1!6m6!1m2!1i86!2i86!1m2!1i408!2i240!7m33!1m3!1e1!2b0!3e3!1m3!1e2!2b1!3e2!1m3!1e2!2b0!3e3!1m3!1e8!2b0!3e3!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e10!2b0!3e4!1m3!1e9!2b1!3e2!2b1!9b0!22m6!1sfuHOZ92ILtON4-EPxdWz4QI:68!2s1i:0,t:11886,p:fuHOZ92ILtON4-EPxdWz4QI:68!7e81!12e5!17sfuHOZ92ILtON4-EPxdWz4QI:152!18e15!24m108!1m32!13m9!2b1!3b1!4b1!6i1!8b1!9b1!14b1!20b1!25b1!18m21!3b1!4b1!5b1!6b1!9b1!12b1!13b1!14b1!17b1!20b1!21b1!22b1!25b1!27m1!1b0!28b0!32b1!33m1!1b1!34b0!36e1!10m1!8e3!11m1!3e1!14m1!3b0!17b1!20m2!1e3!1e6!24b1!25b1!26b1!29b1!30m1!2b1!36b1!39m3!2m2!2i1!3i1!43b1!52b1!54m1!1b1!55b1!56m1!1b1!65m5!3m4!1m3!1m2!1i224!2i298!71b1!72m22!1m8!2b1!5b1!7b1!12m4!1b1!2b1!4m1!1e1!4b1!8m10!1m6!4m1!1e1!4m1!1e3!4m1!1e4!3sother_user_google_reviews!6m1!1e1!9b1!89b1!98m3!1b1!2b1!3b1!103b1!113b1!114m3!1b1!2m1!1b1!117b1!122m1!1b1!125b0!126b1!127b1!26m4!2m3!1i80!2i92!4i8!30m28!1m6!1m2!1i0!2i0!2m2!1i530!2i961!1m6!1m2!1i991!2i0!2m2!1i1041!2i961!1m6!1m2!1i0!2i0!2m2!1i1041!2i20!1m6!1m2!1i0!2i941!2m2!1i1041!2i961!34m18!2b1!3b1!4b1!6b1!8m6!1b1!3b1!4b1!5b1!6b1!7b1!9b1!12b1!14b1!20b1!23b1!25b1!26b1!37m1!1e81!42b1!44m91!3b1!4e2!6m88!1m2!1sBekasi, Kota Bks, Jawa Barat!12slR1I_E4twz-YY4lRU0kADWlPlgBpjGku!1m2!1sTangerang Selatan!12s7jVB_OXZmj_kr0osHEgGh5XAGQSx-mku!4i0!6m40!1m6!8e3!18b1!30b1!31m1!1b1!34e1!2m3!5m1!6e2!20e3!4b1!6m10!49b1!63m0!66b1!74i150000!85b1!91b1!114b1!149b1!193b1!206b1!10b1!12b1!13b1!14b1!16b1!17m2!3e1!3e1!20m6!1e0!2e3!5e2!6b1!8b1!14b1!46m1!1b0!8m2!1e0!7b1!20m28!1m6!1m2!1i0!2i0!2m2!1i530!2i961!1m6!1m2!1i991!2i0!2m2!1i1041!2i961!1m6!1m2!1i0!2i0!2m2!1i1041!2i20!1m6!1m2!1i0!2i941!2m2!1i1041!2i961!21sSCJHh1cjb37WI-AESAnNsHV0x1z4lkeHOZw==,DU_pCsyHgnQGJnIp!23i1741611408!27b1!28m0!40i722!47m2!8b1!10e2!47m0!49m10!3b1!6m2!1b1!2b1!7m2!1e3!2b1!8b1!9b1!10e2!50m4!2e2!3m2!1b1!3b1!67m3!7b1!10b1!14b1!69i722"
templatePbSearchByLoc = "!4m12!1m3!1d4962.768160591251!2d106.75812317499056!3d-6.252769193735697!2m3!1f0!2f0!3f0!3m2!1i1920!2i961!4f13.1!7i20!10b1!12m25!1m5!18b1!30b1!31m1!1b1!34e1!2m3!5m1!6e2!20e3!4b0!10b1!12b1!13b1!16b1!17m1!3e1!20m4!5e2!6b1!8b1!14b1!46m1!1b0!96b1!19m4!2m3!1i360!2i120!4i8!20m48!2m2!1i203!2i100!3m2!2i4!5b1!6m6!1m2!1i86!2i86!1m2!1i408!2i240!7m33!1m3!1e1!2b0!3e3!1m3!1e2!2b1!3e2!1m3!1e2!2b0!3e3!1m3!1e8!2b0!3e3!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e10!2b0!3e4!1m3!1e9!2b1!3e2!2b1!9b0!22m6!1sUObTZ53yO-ecseMP4p2d4A0:6!2s1i:0,t:11886,p:UObTZ53yO-ecseMP4p2d4A0:6!7e81!12e5!17sUObTZ53yO-ecseMP4p2d4A0:171!18e15!24m108!1m32!13m9!2b1!3b1!4b1!6i1!8b1!9b1!14b1!20b1!25b1!18m21!3b1!4b1!5b1!6b1!9b1!12b1!13b1!14b1!17b1!20b1!21b1!22b1!25b1!27m1!1b0!28b0!32b1!33m1!1b1!34b0!36e1!10m1!8e3!11m1!3e1!14m1!3b0!17b1!20m2!1e3!1e6!24b1!25b1!26b1!29b1!30m1!2b1!36b1!39m3!2m2!2i1!3i1!43b1!52b1!54m1!1b1!55b1!56m1!1b1!65m5!3m4!1m3!1m2!1i224!2i298!71b1!72m22!1m8!2b1!5b1!7b1!12m4!1b1!2b1!4m1!1e1!4b1!8m10!1m6!4m1!1e1!4m1!1e3!4m1!1e4!3sother_user_google_reviews!6m1!1e1!9b1!89b1!98m3!1b1!2b1!3b1!103b1!113b1!114m3!1b1!2m1!1b1!117b1!122m1!1b1!125b0!126b1!127b1!26m4!2m3!1i80!2i92!4i8!27m4!2s-6.2527691999999995,106.7606981!4m2!3d-6.2527691999999995!4d106.7606981!30m28!1m6!1m2!1i0!2i0!2m2!1i530!2i961!1m6!1m2!1i1870!2i0!2m2!1i1920!2i961!1m6!1m2!1i0!2i0!2m2!1i1920!2i20!1m6!1m2!1i0!2i941!2m2!1i1920!2i961!34m18!2b1!3b1!4b1!6b1!8m6!1b1!3b1!4b1!5b1!6b1!7b1!9b1!12b1!14b1!20b1!23b1!25b1!26b1!37m1!1e81!42b1!47m0!49m10!3b1!6m2!1b1!2b1!7m2!1e3!2b1!8b1!9b1!10e2!50m4!2e2!3m2!1b1!3b1!67m3!7b1!10b1!14b1!69i723"
templatePbSearchNearby = "!4m12!1m3!1d4894.772046756717!2d106.73458047585434!3d-6.34416759364562!2m3!1f0!2f0!3f0!3m2!1i1054!2i948!4f13.1!7i20!10b1!12m26!1m5!18b1!30b1!31m1!1b1!34e1!2m4!5m1!6e2!20e3!39b1!10b1!12b1!13b1!16b1!17m1!3e1!20m4!5e2!6b1!8b1!14b1!46m1!1b0!96b1!99b1!19m4!2m3!1i360!2i120!4i8!20m65!2m2!1i203!2i100!3m2!2i4!5b1!6m6!1m2!1i86!2i86!1m2!1i408!2i240!7m33!1m3!1e1!2b0!3e3!1m3!1e2!2b1!3e2!1m3!1e2!2b0!3e3!1m3!1e8!2b0!3e3!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e10!2b0!3e4!1m3!1e9!2b1!3e2!2b1!9b0!15m16!1m7!1m2!1m1!1e2!2m2!1i195!2i195!3i20!1m7!1m2!1m1!1e2!2m2!1i195!2i195!3i20!22m6!1sEsWOafi_PNqF4-EPi7KRwQg:3!2s1i:0,t:11886,p:EsWOafi_PNqF4-EPi7KRwQg:3!7e81!12e5!17sEsWOafi_PNqF4-EPi7KRwQg:662!18e15!24m109!1m30!13m9!2b1!3b1!4b1!6i1!8b1!9b1!14b1!20b1!25b1!18m19!3b1!4b1!5b1!6b1!9b1!13b1!14b1!17b1!20b1!21b1!22b1!27m1!1b0!28b0!32b1!33m1!1b1!34b1!36e2!10m1!8e3!11m1!3e1!14m1!3b0!17b1!20m2!1e3!1e6!24b1!25b1!26b1!27b1!29b1!30m1!2b1!36b1!37b1!39m3!2m2!2i1!3i1!43b1!52b1!54m1!1b1!55b1!56m1!1b1!61m2!1m1!1e1!65m5!3m4!1m3!1m2!1i224!2i298!72m22!1m8!2b1!5b1!7b1!12m4!1b1!2b1!4m1!1e1!4b1!8m10!1m6!4m1!1e1!4m1!1e3!4m1!1e4!3sother_user_google_review_posts__and__hotel_and_vr_partner_review_posts!6m1!1e1!9b1!89b1!98m3!1b1!2b1!3b1!103b1!113b1!114m3!1b1!2m1!1b1!117b1!122m1!1b1!126b1!127b1!26m4!2m3!1i80!2i92!4i8!27m5!2sPamulang University, Jl. Suryakencana No.1, West Pamulang, Pamulang, South Tangerang City, Banten 15417!3s0x2e69ef77956ae9a9:0x68c63c11c8d2c0e9!4m2!3d-6.3441676!4d106.73715539999999!30m28!1m6!1m2!1i0!2i0!2m2!1i530!2i948!1m6!1m2!1i1004!2i0!2m2!1i1054!2i948!1m6!1m2!1i0!2i0!2m2!1i1054!2i20!1m6!1m2!1i0!2i928!2m2!1i1054!2i948!34m19!2b1!3b1!4b1!6b1!8m6!1b1!3b1!4b1!5b1!6b1!7b1!9b1!12b1!14b1!20b1!23b1!25b1!26b1!31b1!37m1!1e81!42b1!47m0!49m10!3b1!6m2!1b1!2b1!7m2!1e3!2b1!8b1!9b1!10e2!50m4!2e2!3m2!1b1!3b1!67m5!7b1!10b1!14b1!15m1!1b0!69i766!77b1"

from redis import StrictRedis
from os import getenv

redis = StrictRedis(host=getenv("REDIS_HOST"), port=int(getenv("REDIS_PORT")), password=getenv("REDIS_PASS") if getenv("REDIS_PASS") else None)


class Places(BaseClass):
    async def search(
        self,
        keyword: str,
        place_specific: str = None,
        next_cursor: str = None,
        use_web_result: bool = False,
    ):
        import hashlib
        import json

        name_cache = f"fastapi-cache:places:{hashlib.md5(
            f'{keyword}-{place_specific}-{next_cursor}-{use_web_result}'.encode()
        ).hexdigest()}"
        try:
            cached_result = redis.get(name_cache)
            if cached_result:
                print("Cache hit")
                result_final = json.loads(cached_result)
                return result_final
        except: pass
        print("Cache miss, fetching data...")

        keyword = keyword.strip()
        if next_cursor:
            return await self.searchFetchWithCursor(
                next_cursor,
                use_web_result=use_web_result,
            )
        if place_specific:
            return await self.searchInSpecificPlace(
                place_specific,
                keyword,
            )
        if m := re.search(r"^http(s)?://.*/maps/place/([^/]+).+/data=!.+", keyword):
            k = unquote_plus(m.group(2))
            link = keyword.replace("/place/", "/search/")
            requiredInput = await self.extractFirstHtmlSearch(
                link,
                k,
                use_web_result=use_web_result,
            )
        else:
            requiredInput = await self.searchFetchWithCursor({
                "replace": {
                    "q": keyword,
                    "pb": "!4m12!1m3!1d19581.822200054154!2d106.68641195!3d-6.2717952!2m3!1f0!2f0!3f0!3m2!1i780!2i948!4f13.1!7i20!10b1!12m26!1m5!18b1!30b1!31m1!1b1!34e1!2m4!5m1!6e2!20e3!39b1!10b1!12b1!13b1!16b1!17m1!3e1!20m4!5e2!6b1!8b1!14b1!46m1!1b0!96b1!99b1!19m4!2m3!1i360!2i120!4i8!20m65!2m2!1i203!2i100!3m2!2i4!5b1!6m6!1m2!1i86!2i86!1m2!1i408!2i240!7m33!1m3!1e1!2b0!3e3!1m3!1e2!2b1!3e2!1m3!1e2!2b0!3e3!1m3!1e8!2b0!3e3!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e10!2b0!3e4!1m3!1e9!2b1!3e2!2b1!9b0!15m16!1m7!1m2!1m1!1e2!2m2!1i195!2i195!3i20!1m7!1m2!1m1!1e2!2m2!1i195!2i195!3i20!22m6!1sB19Kaf67LYiTseMP7rnKgAQ:3!2s1i:0,t:11886,p:B19Kaf67LYiTseMP7rnKgAQ:3!7e81!12e5!17sB19Kaf67LYiTseMP7rnKgAQ:35!18e15!24m109!1m30!13m9!2b1!3b1!4b1!6i1!8b1!9b1!14b1!20b1!25b1!18m19!3b1!4b1!5b1!6b1!9b1!13b1!14b1!17b1!20b1!21b1!22b1!27m1!1b0!28b0!32b1!33m1!1b1!34b1!36e2!10m1!8e3!11m1!3e1!14m1!3b0!17b1!20m2!1e3!1e6!24b1!25b1!26b1!27b1!29b1!30m1!2b1!36b1!37b1!39m3!2m2!2i1!3i1!43b1!52b1!54m1!1b1!55b1!56m1!1b1!61m2!1m1!1e1!65m5!3m4!1m3!1m2!1i224!2i298!72m22!1m8!2b1!5b1!7b1!12m4!1b1!2b1!4m1!1e1!4b1!8m10!1m6!4m1!1e1!4m1!1e3!4m1!1e4!3sother_user_google_review_posts__and__hotel_and_vr_partner_review_posts!6m1!1e1!9b1!89b1!98m3!1b1!2b1!3b1!103b1!113b1!114m3!1b1!2m1!1b1!117b1!122m1!1b1!126b1!127b1!26m4!2m3!1i80!2i92!4i8!30m0!34m19!2b1!3b1!4b1!6b1!8m6!1b1!3b1!4b1!5b1!6b1!7b1!9b1!12b1!14b1!20b1!23b1!25b1!26b1!31b1!37m1!1e81!42b1!47m0!49m10!3b1!6m2!1b1!2b1!7m2!1e3!2b1!8b1!9b1!10e2!50m4!2e2!3m2!1b1!3b1!67m5!7b1!10b1!14b1!15m1!1b0!69i761",
                    "psi": "B19Kaf67LYiTseMP7rnKgAQ.1766481671801.1"
                },
                "type": 2
            })
        if "error" not in requiredInput:
            try:
                redis.set(name_cache, json.dumps(requiredInput), ex=86400)
            except: pass
        return requiredInput

    async def searchByLocation(
        self,
        lat: float,
        lng: float,
        keyword: str,
        address_only=False,
        use_web_result=False,
    ):
        url = f"https://www.google.com/maps/?q={round(lat, 7)},{round(lng, 7)}"
        html = str(await (await self.req.get(url)).aread(), "utf8")

        kei = html.split("kEI='", 1)[-1].split("';", 1)[0]
        initialData = loads(
            re.split(
                r";\s*window\.APP_",
                re.split(r"APP_INITIALIZATION_STATE\s*=\s*", html, 2)[-1],
                2,
            )[0]
        )

        output = loads(initialData[3][2][5:])
        zyx = initialData[0][0]
        pb = self.setModifedPb(
            templatePbSearchByLoc,
            {
                4: f"2d{zyx[1]}",
                5: f"3d{zyx[2]}",
                97: f"1s{kei}:6",
                98: f"2s1i:0,t:11886,p:{kei}:6",
                101: f"17s{kei}:171",
                218: f"2s{zyx[2]},{zyx[1]}",
                220: f"3d{zyx[2]}",
                221: f"4d{zyx[1]}",
            },
        )
        try:
            raw_address = output[0][1][0][14][183][2][2][0]
            address = None
            address_res = await self.search(
                raw_address,
                use_web_result=use_web_result,
            )
            if len(address_res["items"]) > 0:
                address = address_res["items"][0]["address"]
        except Exception as e:
            pass
        if address_only:
            return {"coordinates": [zyx[1], zyx[2]], "address": address or raw_address}
        raw = loads(
            loads(
                str(
                    await (
                        await self.req.get(
                            "https://www.google.com/search",
                            params={
                                "tbm": "map",
                                "authuser": 0,
                                "hl": "id",
                                "gl": "id",
                                "pb": pb,
                                "q": keyword,
                                "oq": keyword,
                                "tch": 1,
                                "ech": 1,
                                "psi": f"{kei}.{time()}.{1}",
                            },
                        )
                    ).aread(),
                    "utf8",
                )[0:-6]
            )["d"][5:]
        )

        result = await self.extractSearch(
            raw,
            use_web_result=use_web_result,
        )
        return {
            "address": address or raw_address,
            "items": BaseClass.sort_by_distance(result, zyx[2], zyx[1]),
            "size": len(result),
        }

    async def directionSearch(
        self, start_loc: str, end_loc: str, keyword: str, use_web_result=False
    ):
        res = await self.req.get(
            f"https://www.google.com/maps/dir/{quote_plus(start_loc)}/{quote_plus(end_loc)}/",
            headers=headers,
        )
        html = (await res.aread()).decode()

        event_id = res.headers.get("x-event-id")

        kei = html.split("kEI='", 1)[-1].split("';", 1)[0]
        initialData = loads(
            re.split(
                r";\s*window\.APP_",
                re.split(r"APP_INITIALIZATION_STATE\s*=\s*", html, 2)[-1],
                2,
            )[0]
        )
        try:
            output = loads(initialData[3][4][5:])
        except:
            try:
                output = loads(initialData[3][6][5:])
            except:
                try:
                    output = loads(initialData[3][2][5:])
                except:
                    return { "error": "not found" }

        pb_direction = self.setModifedPb(
            templatePbDirection,
            {
                2: f"1s{output[0][0][0][0][0][0]}",
                3: f"2s{output[0][0][0][0][0][1]}",
                5: f"3d{round(output[0][0][0][0][0][2][2])}",
                6: f"4d{round(output[0][0][0][0][0][2][3])}",
                9: f"1s{output[0][0][1][0][0][0]}",
                10: f"2s{output[0][0][1][0][0][1]}",
                12: f"3d{round(output[0][0][1][0][0][2][2])}",
                13: f"4d{round(output[0][0][1][0][0][2][3])}",
                17: f"1d{initialData[0][0][0]}",
                18: f"2d{initialData[0][0][1]}",
                19: f"3d{initialData[0][0][2]}",
                74: f"1s{kei}",
            },
        )
        text_direction_res = str(
            await (
                await self.req.get(
                    "https://www.google.com/maps/preview/directions",
                    params={
                        "authuser": 0,
                        "hl": "id",
                        "gl": "id",
                        "pb": pb_direction,
                    },
                    headers=headers,
                )
            ).aread(),
            "utf8",
        )[5:]
        direction_res = loads(text_direction_res)

        session = loads(f'"{direction_res[6][4][0][1][3][2][20]}"')

        pb_direction_search = self.setModifedPb(
            templatePbSearchDirectionFirst,
            {
                3: f"1d{initialData[0][0][0]}",
                4: f"2d{initialData[0][0][1]}",
                5: f"3d{initialData[0][0][2]}",
                100: f"1s{kei}:72",
                101: f"2s1i:0,t:11886,p:{kei}:72",
                104: f"17s{kei}:129",
                276: f"1s{direction_res[0][0][0][0][0][0]}",
                277: f"12s{direction_res[0][0][0][0][8][11]}",
                279: f"1s{direction_res[0][0][1][0][0][0]}",
                280: f"12s{direction_res[0][0][1][0][8][11]}",
                355: f"21s{session}",
                356: f"23i{int(time())}",
            },
        )

        first_res = await self.req.get(
            "https://www.google.com/search",
            params={
                "tbm": "map",
                "authuser": 0,
                "hl": "id",
                "gl": "id",
                "pb": pb_direction_search,
                "q": keyword,
                "oq": keyword,
                "tch": 1,
                "ech": 1,
                "psi": f"{event_id}.{time()}.{1}",
            },
        )
        first_result = loads((await first_res.aread())[:-6])
        result = await self.extractSearch(
            loads(first_result["d"][5:]),
            use_web_result=use_web_result,
        )

        result_final = {
            "items": BaseClass.sort_by_distance(
                result, output[0][0][0][0][0][2][2], output[0][0][0][0][0][2][3]
            ),
            "size": len(result),
        }

        return result_final

    async def searchInSpecificPlace(
        self, placeKeyword: str, keyword: str
    ):
        detailRequired = (await self.search(placeKeyword)).get("items", [])
        if len(detailRequired) == 0:
            return {"error": "place not found"}
        detailRequired = detailRequired[0]

        params = {
            "tbm": "map",
            "authuser": "0",
            "hl": "id",
            "gl": "id",
            "pb": self.setModifedPb(
                templatePbSearchNearby,
                {
                    4: f'2d{detailRequired["coordinate"][1]}',
                    5: f'3d{detailRequired["coordinate"][0]}',
                    237: f'2s{detailRequired["name"] + ", " + detailRequired["address"]}',
                    238: f'3s{detailRequired["item_id"]}',
                    240: f'3d{detailRequired["coordinate"][0]}',
                    241: f'4d{detailRequired["coordinate"][1]}',
                }
            ),
            "q": keyword,
            "oq": keyword,
            "gs_l": "maps.3..38i377k1j38i426k1l3j38i377k1.5515.10345.4.10733.10.10.....210.1063.7j2j1.10.....0....1..maps..0.10.1103.0..38.",
            "tch": "1",
            "ech": "1",
            "psi": ""
        }

        response = await self.req.get(
            "https://www.google.com/search", params=params, headers=headers
        )

        first_result = loads((await response.aread())[:-6])
        result = await self.extractSearch(loads(first_result["d"][5:]))

        return {
            "nearby": detailRequired,
            "items": BaseClass.sort_by_distance(
                result, detailRequired["coordinate"][0], detailRequired["coordinate"][1]),
            "size": len(result),
            "next_cursor": None
        }
        

    async def searchFetchWithCursor(
        self,
        next_cursor: dict,
        use_web_result=False,
    ):
        params = {
            "tbm": "map",
            "authuser": "0",
            "hl": "id",
            "gl": "id",
            "tch": "1",
            "ech": "1",
            **next_cursor["replace"],
        }
        params["oq"] = params["q"]
        res = await self.req.get(
            "https://www.google.com/search", params=params, headers=headers
        )
        output = loads(loads((await res.aread()).decode()[0:-6])["d"][5:])

        splitedPb = next_cursor["replace"]["pb"].split("!")
        if next_cursor["type"] == 1:
            items = await self.extractSearch(
                output,
                use_web_result=use_web_result,
            )
            if len(items) >= 20:
                sets = {
                    149: "1b1",
                    306: f"9s{output[29][0][1][0][8]}",
                    15: f"8i{int(splitedPb[15][2:]) + 20}",
                }
                pb = self.setModifedPb(next_cursor["replace"]["pb"], sets)
                next_cursor["replace"]["pb"] = pb
                next_cursor["replace"]["ech"] += 1
            return {
                "items": items,
                "size": len(items),
                "next_cursor": None if len(items) < 20 else next_cursor,
            }
        elif next_cursor["type"] == 2:
            return {
                "items": (
                    items := await self.extractSearch(
                        output,
                        use_web_result=use_web_result,
                    )
                ),
                "size": len(items),
                "next_cursor": None,
            }

    async def extractByItemId(self, url_or_itemId: str, use_web_result=False):
        from fastapi.exceptions import HTTPException

        if url_or_itemId.startswith("http"):
            res = await self.req.get(url_or_itemId, headers=headers)
        elif url_or_itemId.startswith("0x") and ":" in url_or_itemId:
            res = await self.req.get(
                f"https://www.google.com/maps/preview/place/data=!4m2!3m1!1s{url_or_itemId}",
                headers=headers,
            )
        else:
            raise HTTPException(400, "invalid Input")

        html = (await res.aread()).decode()

        initialData = loads(
            re.split(
                r";\s*window\.APP_",
                re.split(r"APP_INITIALIZATION_STATE\s*=\s*", html, 2)[-1],
                2,
            )[0]
        )
        try:
            output = loads(initialData[3][2][5:])
            items = await self.extractSearch(
                output,
                use_web_result=use_web_result,
            )
        except:
            try:
                output = loads(initialData[3][6][5:])
            except:
                output = loads(initialData[3][2][5:])
            items = await self.extractSearch(
                output,
                True,
                use_web_result=use_web_result,
            )
        if items == 404 or not items:
            return HTTPException(404, "Not Found")
        try:
            return items[0]
        except:
            return HTTPException(404, "Not Found")

    async def extractFirstHtmlSearch(
        self,
        url: str,
        keyword: str = None,
        setsSpecific=None,
        use_web_result=False,
    ):

        res = await self.req.get(url, headers=headers)
        print(res.request.url, res.request.headers, self.req.cookies)
        html = (await res.aread()).decode()
        

        print("Size html first search place: {}".format(len(html)))

        kei = html.split("kEI='", 1)[-1].split("';", 1)[0]
        initialData = loads(
            re.split(
                r";\s*window\.APP_",
                re.split(r"APP_INITIALIZATION_STATE\s*=\s*", html, 2)[-1],
                2,
            )[0]
        )

        try:
            try:
                output = loads(initialData[3][2][5:])
                items = await self.extractSearch(
                    output,
                    use_web_result=use_web_result,
                )
            except:
                try:
                    output = loads(initialData[3][6][5:])
                except:
                    output = loads(initialData[3][2][5:])
                items = await self.extractSearch(
                    output,
                    True,
                    use_web_result=use_web_result,
                )
                if items == 404:
                    return {"error": "not found"}
        except:
            return {"error": "not found"}
        next_cursor = None
        if len(items) >= 20:
            try:
                type = 1
                sets = {
                    3: f"1d{initialData[0][0][0]}",
                    4: f"2d{initialData[0][0][1]}",
                    5: f"3d{initialData[0][0][2]}",
                    119: f"1s{kei}",
                    306: f"9s{output[0][1][0][9]}",
                }
                pb = self.setModifedPb(
                    templatePbSearch,
                    sets,
                )
                next_cursor = {
                    "type": type,
                    "replace": {
                        "q": keyword,
                        "psi": f"{kei}.{int(time())}.1",
                        "ech": 1,
                        "pb": pb,
                    },
                }
            except:
                pass
        if setsSpecific:
            next_cursor = None
        return {
            "items": items,
            "size": len(items),
            "next_cursor": (None if len(items) < 20 else next_cursor),
        }

    @staticmethod
    async def extractEachPlaceList(item: list, store: dict, use_web_result=False):
        try:
            if isinstance(item, list) and item[0] == None and isinstance(item[1], list):
                item = item[1]
            try:
                if item and item[4] == None and isinstance(item[17], int):
                    print("is region")
                    res = await ExtractRegionResponse(item).extract()
                else:
                    res = await ExtractorPlace(item).extract()
                    try:
                        pb = BaseClass.setModifedPb(
                            templatePbSearchDetail,
                            {
                                3: quote_plus(f"1s{res['item_id']}"),
                                5: quote_plus(f"3d{round(res['coordinate'][0], 7)}"),
                                6: quote_plus(f"4d{round(res['coordinate'][1], 7)}"),
                                7: quote_plus(f"16s{res['search_path']}").replace(
                                    "/", "%2F"
                                ),
                                8: quote_plus(f"19s{res['place_id']}"),
                            },
                        )
                        res["url"] = (
                            f"https://www.google.com/maps/place/{quote_plus(res['name'])}/data={pb}?authuser=0&hl=id&rclk=1"
                        )
                    except:
                        pass
                store["result"].append(res)
            except JMESPathTypeError:
                try:
                    res = await ExtractRegionResponse(item).extract()
                    store["result"].append(res)
                except Exception as e:

                    print_exception(e)
        except Exception as e:
            print(e)
            store["has_err"] = e
            pass

    
    ADDR_IS_PLACE = compile("@[2][88][1]")

    async def getAddressByCoordinate(self, lat: float, lng: float):
        url = f"https://www.google.com/maps/preview/reveal?authuser=0&hl=id&gl=id&pb=!2m12!1m3!1d0.1!2d{lng}!3d{lat}!2m3!1f0!2f0!3f0!3m2!1i800!2i600!4f13.1!3m2!2d{lng}!3d{lat}"
        response = await self.req.get(
            url,
            headers={
                'sec-ch-ua-full-version-list': '"Google Chrome";v="143.0.7499.111", "Chromium";v="143.0.7499.111", "Not A(Brand";v="24.0.0.0"',
                'sec-ch-ua-platform': '"Windows"',
                'sec-ch-ua': '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
                'sec-ch-ua-bitness': '"64"',
                'sec-ch-ua-model': '""',
                'sec-ch-ua-mobile': '?0',
                'x-maps-diversion-context-bin': 'CAE=',
                'sec-ch-ua-wow64': '?0',
                'sec-ch-ua-form-factors': '"Desktop"',
                'sec-ch-ua-arch': '"x86"',
                'sec-ch-ua-full-version': '"143.0.7499.111"',
                'downlink': '10',
                'Referer': 'https://www.google.com/',
                'sec-ch-prefers-color-scheme': 'dark',
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36',
                'DNT': '1',
                'rtt': '50',
                'sec-ch-ua-platform-version': '"19.0.0"'
            }
        )

        data = loads((await response.aread())[5:])



        if self.ADDR_IS_PLACE.search(data):
            return {"coordinates": [data[1][2][2], data[1][2][3]], "address": data[0][1]}
        return {"coordinates": [data[1][2][2], data[1][2][3]], "address": data[1][0]}



    @staticmethod
    async def extractSearch(data: list, isSingleResult=False, use_web_result=False):
        result = []
        if isSingleResult:
            item = data[6]

            if not isinstance(item, list):
                item = data[0][1][0][14]
            try:
                res = await ExtractorPlace(item, use_web_result).extract()
            except JMESPathTypeError:
                return [await ExtractRegionResponse(item).extract()]
            if (
                (res.get("search_path", "") or "").startswith("/m/") or res.get("search_path", None) == None
                and res.get("rating_star") == None
            ):
                return [await ExtractRegionResponse(item).extract()]
            try:
                pb = BaseClass.setModifedPb(
                    templatePbSearchDetail,
                    {
                        3: quote_plus(f"1s{res['item_id']}"),
                        5: quote_plus(f"3d{round(res['coordinate'][0], 7)}"),
                        6: quote_plus(f"4d{round(res['coordinate'][1], 7)}"),
                        7: quote_plus(f"16s{res['search_path']}").replace("/", "%2F"),
                        8: quote_plus(f"19s{res['place_id']}"),
                    },
                )
                res["url"] = (
                    f"https://www.google.com/maps/place/{quote_plus(res['name'])}/data={pb}?authuser=0&hl=id&rclk=1"
                )
            except:
                pass
            result.append(res)
        else:
            if isinstance(data[64], list):
                place_list = data[64]
                print("is 64")
            else:
                if len(data[0][1]) == 1:
                    try:
                        place_list = [data[0][1][14]]
                    except:
                        place_list = [data[0][1][0][14]]
                elif len(data[0][1]) > 1:
                    place_list = [i[14] for i in data[0][1][1:]]
                    print("is 0.1", len(place_list))

                else:
                    print("undefined error")
                    return []
            task = []
            store = {"result": result, "has_err": None}
            for item in place_list:
                task.append(Places.extractEachPlaceList(item, store, use_web_result))
            from asyncio import gather

            await gather(*task)

            if len(result) == 0 and store["has_err"]:
                from source.lib.extractor_exception import ExtractorError

                raise ExtractorError("Extract Error: ", store["has_err"]) from store[
                    "has_err"
                ]
        return result

    async def main(self):
        self.init()
        self.comparePb(
            "!3m1!4b1!4m7!2m6!3m5!2sKopi+Kenangan+-+U+Town+Bintaro,+Jl.+Perum+Dasana+Indah+No.A-08,+Sawah+Baru,+Ciputat,+South+Tangerang+City,+Banten+15413!3s0x2e69ef847f039e49:0x1fddd20442ba99e1!4m2!1d106.7266464!2d-6.2918998",
            "!3m1!4b1!4m7!2m6!3m5!2sKopi+Kenangan+-+U+Town+Bintaro+Jl.+Perum+Dasana+Indah+No.A-08%2C+Sawah+Baru%2C+Ciputat%2C+South+Tangerang+City%2C+Banten+15413!3s0x2e69ef847f039e49:0x1fddd20442ba99e1!4m2!1d106.72664639999999!-6.2918997999999995",
        )
        await self.close()


if __name__ == "__main__":

    from asyncio import run

    run(Places().main())

    print("end")
