from .baseclass import BaseClass, re
import jmespath
from json import loads
from urllib.parse import quote_plus
from time import time
from ..helper.fs import FilePack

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
templatePbSearchSecificPlaceFirst = "!3m1!4b1!4m7!2m6!3m5!2sBekasi,+Kota+Bks,+Jawa+Barat!3s0x2e698c6900964f69:0xd00495351896398!4m2!1d106.9755726!2d-6.2382699"
templatePbSearchSecificPlace = "!4m8!1m3!1d506994.7574777184!2d107.3958961!3d-6.9029743!3m2!1i1024!2i768!4f13.1!7i20!8i40!10b1!12m37!1m2!18b1!30b1!2m3!5m1!6e2!20e3!6m13!4b1!49b1!63m0!66b1!74i150000!75b1!85b1!89b1!91b1!114b1!149b1!196b1!206b1!10b1!12b1!13b1!14b1!16b1!17m1!3e1!20m4!5e2!6b1!8b1!14b1!46m1!1b0!94b1!96b1!19m4!2m3!1i360!2i120!4i8!20m57!2m2!1i203!2i100!3m2!2i4!5b1!6m6!1m2!1i86!2i86!1m2!1i408!2i240!7m42!1m3!1e1!2b0!3e3!1m3!1e2!2b1!3e2!1m3!1e2!2b0!3e3!1m3!1e8!2b0!3e3!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e9!2b1!3e2!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e10!2b0!3e4!2b1!4b1!9b0!22m2!1sO8MsZ4-eCpeVseMP2-qkkQQ!7e81!24m108!1m29!13m9!2b1!3b1!4b1!6i1!8b1!9b1!14b1!20b1!25b1!18m18!3b1!4b1!5b1!6b1!13b1!14b1!17b1!21b1!22b1!25b1!27m1!1b0!28b0!32b0!33m1!1b1!34b0!36e1!5m5!2b1!5b1!6b1!7b1!10b1!10m1!8e3!11m1!3e1!14m1!3b1!17b1!20m2!1e3!1e6!24b1!25b1!26b1!29b1!30m1!2b1!36b1!39m3!2m2!2i1!3i1!43b1!52b1!54m1!1b1!55b1!56m1!1b1!65m5!3m4!1m3!1m2!1i224!2i298!71b1!72m19!1m5!1b1!2b1!3b1!5b1!7b1!4b1!8m10!1m6!4m1!1e1!4m1!1e3!4m1!1e4!3sother_user_reviews!6m1!1e1!9b1!89b1!98m3!1b1!2b1!3b1!103b1!113b1!114m3!1b1!2m1!1b1!117b1!122m1!1b1!125b0!126b1!127b1!26m4!2m3!1i80!2i92!4i8!27m5!2sBandung,+Kota+Bandung,+Jawa+Barat!3s0x2e68e6398252477f:0x146a1f93d3e815b2!4m2!3d-6.9174639!4d107.6191228!30m28!1m6!1m2!1i0!2i0!2m2!1i530!2i768!1m6!1m2!1i974!2i0!2m2!1i1024!2i768!1m6!1m2!1i0!2i0!2m2!1i1024!2i20!1m6!1m2!1i0!2i748!2m2!1i1024!2i768!34m19!2b1!3b1!4b1!6b1!7b1!8m6!1b1!3b1!4b1!5b1!6b1!7b1!9b1!12b1!14b1!20b1!23b1!25b1!26b1!37m1!1e81!42b1!46m1!1e9!47m0!49m9!3b1!6m2!1b1!2b1!7m2!1e3!2b1!8b1!9b1!50m25!1m21!2m7!1u3!4sBuka+sekarang!5e1!9s0ahUKEwjMjp2zrMqJAxUBSGwGHQ8CBf8Q_KkBCKYHKBY!10m2!3m1!1e1!2m7!1u2!4sRating+tertinggi!5e1!9s0ahUKEwjMjp2zrMqJAxUBSGwGHQ8CBf8Q_KkBCKcHKBc!10m2!2m1!1e1!3m1!1u3!3m1!1u2!4BIAE!2e2!3m1!3b1!59BQ2dBd0Fn!61b1!67m3!7b1!10b1!14b0!69i711"


class Places(BaseClass):
    async def search(
        self, keyword: str, place_specific: str = None, next_cursor: str = None
    ):
        keyword = keyword.strip()
        if next_cursor:
            return await self.searchFetchWithCursor(next_cursor)
        if place_specific:
            return await self.searchInSpecificPlace(place_specific, keyword)
        requiredInput = await self.extractFirstHtmlSearch(
            f"https://www.google.com/maps/search/{quote_plus(keyword)}", keyword
        )
        return requiredInput

    async def searchInSpecificPlace(self, placeKeyword: str, keyword: str):
        detailRequired = (await self.search(placeKeyword))["items"]
        if len(detailRequired) == 0:
            return {"error": "place not found"}
        detailRequired = detailRequired[0]
        print(detailRequired)

        sets = {
            6: f"2s{quote_plus(detailRequired['address'])}",
            7: f"3s{detailRequired['item_id']}",
            9: f"1d{detailRequired['coordinate'][1]}",
            10: f"{detailRequired['coordinate'][0]}",
        }
        pb = self.setModifedPb(templatePbSearchSecificPlaceFirst, sets)
        return await self.extractFirstHtmlSearch(
            f"https://www.google.com/maps/search/{quote_plus(keyword)}/@{','.join(str(round(cor, 7)) for cor in detailRequired['coordinate'])},12z/data={pb}?entry=ttu&g_ep=EgoyMDI0MTAyOS4wIKXMDSoASAFQAw%3D%3D",
            keyword,
            sets,
        )

    async def searchFetchWithCursor(self, next_cursor: dict):
        params = {
            "tbm": "map",
            "authuser": "0",
            "hl": "id",
            "gl": "id",
            "tch": "1",
            **next_cursor["replace"],
        }
        res = await self.req.get(
            "https://www.google.com/search", params=params, headers=headers
        )
        print(res.status_code)
        output = loads(loads((await res.aread()).decode()[0:-6])["d"][5:])
        splitedPb = next_cursor["replace"]["pb"].split("!")
        if next_cursor["type"] == 1:
            items = self.extractSearch(output)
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
                "items": (items := self.extractSearch(output)),
                "size": len(items),
                "next_cursor": None,
            }

    async def extractFirstHtmlSearch(self, url: str, keyword: str, setsSpecific=None):
        res = await self.req.get(url, headers=headers)
        print(res.status_code)
        html = (await res.aread()).decode()

        kei = html.split("kEI='", 1)[-1].split("';", 1)[0]
        initialData = loads(
            re.split(
                r";\s*window\.APP_",
                re.split(r"APP_INITIALIZATION_STATE\s*=\s*", html, 2)[-1],
                2,
            )[0]
        )
        FilePack("temp/initial.json", "w").wjson(initialData, 2)
        output = loads(initialData[3][2][5:])
        items = self.extractSearch(output)
        next_cursor = None
        if len(items) >= 20:
            # if setsSpecific:
            #     type = 2
            #     sets = {
            #         3: f"1d{initialData[0][0][0]}",
            #         4: f"2d{initialData[0][0][1]}",
            #         5: f"3d{initialData[0][0][2]}",
            #         115: f"1s{kei}",
            #         232: f"2s{quote_plus(keyword)}",
            #         233: f"3s{setsSpecific[7]}",
            #     }
            #     pb = self.setModifedPb(
            #         templatePbSearchSecificPlace,
            #         sets,
            #     )
            # else:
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
        if setsSpecific:
            print("setted")
            next_cursor = None
        return {
            "items": items,
            "size": len(items),
            "next_cursor": (None if len(items) < 20 else next_cursor),
        }

    @staticmethod
    def extractSearch(data: list):
        result = []
        for i, item in enumerate(data[0][1]):
            try:
                item = item[14]
                res = jmespath.search(
                    """
                    {
                        name: @[11],
                        address: join(`, `, @[2]),
                        item_id: @[227][0][0],
                        search_path: @[227][0][3],
                        place_id: @[227][0][4],
                        coordinate: [@[9][2], @[9][3]],
                        review_count: @[4][8],
                        rating_star: @[4][7],
                        region: @[30]
                    }
                    """,
                    item,
                )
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
                result.append(res)
            except Exception as err:
                print(f"error in {i}: {err}")

        return result

    async def main(self):
        self.init()
        self.comparePb(
            "!4m8!1m3!1d506994.7574777184!2d107.3958961!3d-6.9029743!3m2!1i1024!2i768!4f13.1!7i20!8i40!10b1!12m37!1m2!18b1!30b1!2m3!5m1!6e2!20e3!6m13!4b1!49b1!63m0!66b1!74i150000!75b1!85b1!89b1!91b1!114b1!149b1!196b1!206b1!10b1!12b1!13b1!14b1!16b1!17m1!3e1!20m4!5e2!6b1!8b1!14b1!46m1!1b0!94b1!96b1!19m4!2m3!1i360!2i120!4i8!20m57!2m2!1i203!2i100!3m2!2i4!5b1!6m6!1m2!1i86!2i86!1m2!1i408!2i240!7m42!1m3!1e1!2b0!3e3!1m3!1e2!2b1!3e2!1m3!1e2!2b0!3e3!1m3!1e8!2b0!3e3!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e9!2b1!3e2!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e10!2b0!3e4!2b1!4b1!9b0!22m2!1sO8MsZ4-eCpeVseMP2-qkkQQ!7e81!24m108!1m29!13m9!2b1!3b1!4b1!6i1!8b1!9b1!14b1!20b1!25b1!18m18!3b1!4b1!5b1!6b1!13b1!14b1!17b1!21b1!22b1!25b1!27m1!1b0!28b0!32b0!33m1!1b1!34b0!36e1!5m5!2b1!5b1!6b1!7b1!10b1!10m1!8e3!11m1!3e1!14m1!3b1!17b1!20m2!1e3!1e6!24b1!25b1!26b1!29b1!30m1!2b1!36b1!39m3!2m2!2i1!3i1!43b1!52b1!54m1!1b1!55b1!56m1!1b1!65m5!3m4!1m3!1m2!1i224!2i298!71b1!72m19!1m5!1b1!2b1!3b1!5b1!7b1!4b1!8m10!1m6!4m1!1e1!4m1!1e3!4m1!1e4!3sother_user_reviews!6m1!1e1!9b1!89b1!98m3!1b1!2b1!3b1!103b1!113b1!114m3!1b1!2m1!1b1!117b1!122m1!1b1!125b0!126b1!127b1!26m4!2m3!1i80!2i92!4i8!27m5!2sBandung,+Kota+Bandung,+Jawa+Barat!3s0x2e68e6398252477f:0x146a1f93d3e815b2!4m2!3d-6.9174639!4d107.6191228!30m28!1m6!1m2!1i0!2i0!2m2!1i530!2i768!1m6!1m2!1i974!2i0!2m2!1i1024!2i768!1m6!1m2!1i0!2i0!2m2!1i1024!2i20!1m6!1m2!1i0!2i748!2m2!1i1024!2i768!34m19!2b1!3b1!4b1!6b1!7b1!8m6!1b1!3b1!4b1!5b1!6b1!7b1!9b1!12b1!14b1!20b1!23b1!25b1!26b1!37m1!1e81!42b1!46m1!1e9!47m0!49m9!3b1!6m2!1b1!2b1!7m2!1e3!2b1!8b1!9b1!50m25!1m21!2m7!1u3!4sBuka+sekarang!5e1!9s0ahUKEwjMjp2zrMqJAxUBSGwGHQ8CBf8Q_KkBCKYHKBY!10m2!3m1!1e1!2m7!1u2!4sRating+tertinggi!5e1!9s0ahUKEwjMjp2zrMqJAxUBSGwGHQ8CBf8Q_KkBCKcHKBc!10m2!2m1!1e1!3m1!1u3!3m1!1u2!4BIAE!2e2!3m1!3b1!59BQ2dBd0Fn!61b1!67m3!7b1!10b1!14b0!69i711",
            # "!4m8!1m3!1d506994.7574777184!2d107.3958961!3d-6.9029743!3m2!1i1024!2i768!4f13.1!7i20!8i20!10b1!12m37!1m2!18b1!30b1!2m3!5m1!6e2!20e3!6m13!4b1!49b1!63m0!66b1!74i150000!75b1!85b1!89b1!91b1!114b1!149b1!196b1!206b1!10b1!12b1!13b1!14b1!16b1!17m1!3e1!20m4!5e2!6b1!8b1!14b1!46m1!1b0!94b1!96b1!19m4!2m3!1i360!2i120!4i8!20m57!2m2!1i203!2i100!3m2!2i4!5b1!6m6!1m2!1i86!2i86!1m2!1i408!2i240!7m42!1m3!1e1!2b0!3e3!1m3!1e2!2b1!3e2!1m3!1e2!2b0!3e3!1m3!1e8!2b0!3e3!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e9!2b1!3e2!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e10!2b0!3e4!2b1!4b1!9b0!22m2!1sO8MsZ4-eCpeVseMP2-qkkQQ!7e81!24m108!1m29!13m9!2b1!3b1!4b1!6i1!8b1!9b1!14b1!20b1!25b1!18m18!3b1!4b1!5b1!6b1!13b1!14b1!17b1!21b1!22b1!25b1!27m1!1b0!28b0!32b0!33m1!1b1!34b0!36e1!5m5!2b1!5b1!6b1!7b1!10b1!10m1!8e3!11m1!3e1!14m1!3b1!17b1!20m2!1e3!1e6!24b1!25b1!26b1!29b1!30m1!2b1!36b1!39m3!2m2!2i1!3i1!43b1!52b1!54m1!1b1!55b1!56m1!1b1!65m5!3m4!1m3!1m2!1i224!2i298!71b1!72m19!1m5!1b1!2b1!3b1!5b1!7b1!4b1!8m10!1m6!4m1!1e1!4m1!1e3!4m1!1e4!3sother_user_reviews!6m1!1e1!9b1!89b1!98m3!1b1!2b1!3b1!103b1!113b1!114m3!1b1!2m1!1b1!117b1!122m1!1b1!125b0!126b1!127b1!26m4!2m3!1i80!2i92!4i8!27m5!2sBandung,+Kota+Bandung,+Jawa+Barat!3s0x2e68e6398252477f:0x146a1f93d3e815b2!4m2!3d-6.9174639!4d107.6191228!30m28!1m6!1m2!1i0!2i0!2m2!1i530!2i768!1m6!1m2!1i974!2i0!2m2!1i1024!2i768!1m6!1m2!1i0!2i0!2m2!1i1024!2i20!1m6!1m2!1i0!2i748!2m2!1i1024!2i768!34m19!2b1!3b1!4b1!6b1!7b1!8m6!1b1!3b1!4b1!5b1!6b1!7b1!9b1!12b1!14b1!20b1!23b1!25b1!26b1!37m1!1e81!42b1!46m1!1e9!47m0!49m9!3b1!6m2!1b1!2b1!7m2!1e3!2b1!8b1!9b1!50m25!1m21!2m7!1u3!4sBuka+sekarang!5e1!9s0ahUKEwiCzfmvrMqJAxWXSmwGHVs1KUIQ_KkBCI0HKBY!10m2!3m1!1e1!2m7!1u2!4sRating+tertinggi!5e1!9s0ahUKEwiCzfmvrMqJAxWXSmwGHVs1KUIQ_KkBCI4HKBc!10m2!2m1!1e1!3m1!1u2!3m1!1u3!4BIAE!2e2!3m1!3b1!59BQ2dBd0Fn!61b1!67m3!7b1!10b1!14b0!69i711",
            "!4m8!1m3!1d15811.561589986764!2d110.357301!3d-7.801427!3m2!1i1024!2i768!4f13.1!7i20!8i20!10b1!12m37!1m2!18b1!30b1!2m3!5m1!6e2!20e3!6m13!4b1!49b1!63m0!66b1!74i150000!75b1!85b1!89b1!91b1!114b1!149b1!196b1!206b1!10b1!12b1!13b1!14b1!16b1!17m1!3e1!20m4!5e2!6b1!8b1!14b1!46m1!1b0!94b1!96b1!19m4!2m3!1i360!2i120!4i8!20m57!2m2!1i203!2i100!3m2!2i4!5b1!6m6!1m2!1i86!2i86!1m2!1i408!2i240!7m42!1m3!1e1!2b0!3e3!1m3!1e2!2b1!3e2!1m3!1e2!2b0!3e3!1m3!1e8!2b0!3e3!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e9!2b1!3e2!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e10!2b0!3e4!2b1!4b1!9b0!22m2!1snQMtZ973EuegnesPwrS6yAw!7e81!24m108!1m29!13m9!2b1!3b1!4b1!6i1!8b1!9b1!14b1!20b1!25b1!18m18!3b1!4b1!5b1!6b1!13b1!14b1!17b1!21b1!22b1!25b1!27m1!1b0!28b0!32b0!33m1!1b1!34b0!36e1!5m5!2b1!5b1!6b1!7b1!10b1!10m1!8e3!11m1!3e1!14m1!3b1!17b1!20m2!1e3!1e6!24b1!25b1!26b1!29b1!30m1!2b1!36b1!39m3!2m2!2i1!3i1!43b1!52b1!54m1!1b1!55b1!56m1!1b1!65m5!3m4!1m3!1m2!1i224!2i298!71b1!72m19!1m5!1b1!2b1!3b1!5b1!7b1!4b1!8m10!1m6!4m1!1e1!4m1!1e3!4m1!1e4!3sother_user_reviews!6m1!1e1!9b1!89b1!98m3!1b1!2b1!3b1!103b1!113b1!114m3!1b1!2m1!1b1!117b1!122m1!1b1!125b0!126b1!127b1!26m4!2m3!1i80!2i92!4i8!27m5!2sYogyakarta,+Kota+Yogyakarta,+Daerah+Istimewa+Yogyakarta!3s0x2e7a5787bd5b6bc5:0x21723fd4d3684f71!4m2!3d-7.8013672!4d110.3647568!30m28!1m6!1m2!1i0!2i0!2m2!1i530!2i768!1m6!1m2!1i974!2i0!2m2!1i1024!2i768!1m6!1m2!1i0!2i0!2m2!1i1024!2i20!1m6!1m2!1i0!2i748!2m2!1i1024!2i768!34m19!2b1!3b1!4b1!6b1!7b1!8m6!1b1!3b1!4b1!5b1!6b1!7b1!9b1!12b1!14b1!20b1!23b1!25b1!26b1!37m1!1e81!42b1!46m1!1e9!47m0!49m9!3b1!6m2!1b1!2b1!7m2!1e3!2b1!8b1!9b1!50m25!1m21!2m7!1u3!4sBuka+sekarang!5e1!9s0ahUKEwj__p3j6cqJAxVnUGcHHUKaDskQ_KkBCI0HKBY!10m2!3m1!1e1!2m7!1u2!4sRating+tertinggi!5e1!9s0ahUKEwj__p3j6cqJAxVnUGcHHUKaDskQ_KkBCI4HKBc!10m2!2m1!1e1!3m1!1u2!3m1!1u3!4BIAE!2e2!3m1!3b1!59BQ2dBd0Fn!61b1!67m3!7b1!10b1!14b0!69i711",
        )
        await self.close()


if __name__ == "__main__":

    from asyncio import run

    run(Places().main())

    print("end")
