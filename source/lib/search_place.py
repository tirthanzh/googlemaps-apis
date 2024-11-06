from .baseclass import BaseClass, re
from json import loads, dumps
from time import time
from fastapi.responses import JSONResponse
from ..helper.fs import FilePack
from urllib.parse import quote_plus, unquote, quote
import jmespath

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


templatePbDetail = "!4m7!3m6!1s0x2e69fb81d3659859:0x83a7983ca17aa370!8m2!3d-6.2808121!4d106.7028206!16s%2Fg%2F11p101lq45!19sChIJWZhl04H7aS4RcKN6oTyYp4M"


class SearchPlace(BaseClass):

    async def searchByKeyword(self, keyword: str):
        keyword = keyword.strip()
        url = f"https://www.google.com/maps/search/{quote_plus(keyword)}/"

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

        firstOutput = loads(initialData[3][2][5:])
        FilePack("temp/output2.json", "w").wjson(firstOutput, 2)
        sample = dumps(self.extractSearch(firstOutput), indent=2)
        FilePack("samples/first_search.json", "w").write(sample)

        # required pb changes index 3,4,5,119,306
        sets = {
            3: f"1d{initialData[0][0][0]}",
            4: f"2d{initialData[0][0][1]}",
            5: f"3d{initialData[0][0][2]}",
            119: f"1s{kei}",
            306: f"9s{firstOutput[0][1][0][9]}",
        }

        templatePb = "!4m12!1m3!1d63462.474160147576!2d106.7970297!3d-6.210227199999999!2m3!1f0!2f0!3f0!3m2!1i1318!2i649!4f13.1!7i20!8i20!10b1!12m37!1m2!18b1!30b1!2m3!5m1!6e2!20e3!6m13!4b1!49b1!63m0!66b1!74i150000!75b1!85b1!89b1!91b1!114b1!149b1!196b1!206b1!10b1!12b1!13b1!14b1!16b1!17m1!3e1!20m4!5e2!6b1!8b1!14b1!46m1!1b0!94b1!96b1!19m4!2m3!1i360!2i120!4i8!20m57!2m2!1i203!2i100!3m2!2i4!5b1!6m6!1m2!1i86!2i86!1m2!1i408!2i240!7m42!1m3!1e1!2b0!3e3!1m3!1e2!2b1!3e2!1m3!1e2!2b0!3e3!1m3!1e8!2b0!3e3!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e9!2b1!3e2!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e10!2b0!3e4!2b1!4b1!9b0!22m2!1sW_soZ8b6C5eTseMPoozP2Ac!7e81!24m108!1m29!13m9!2b1!3b1!4b1!6i1!8b1!9b1!14b1!20b1!25b1!18m18!3b1!4b1!5b1!6b1!13b1!14b1!17b1!21b1!22b1!25b1!27m1!1b0!28b0!32b0!33m1!1b0!34b0!36e1!5m5!2b1!5b1!6b1!7b1!10b1!10m1!8e3!11m1!3e1!14m1!3b1!17b1!20m2!1e3!1e6!24b1!25b1!26b1!29b1!30m1!2b1!36b1!39m3!2m2!2i1!3i1!43b1!52b1!54m1!1b1!55b1!56m1!1b1!65m5!3m4!1m3!1m2!1i224!2i298!71b1!72m19!1m5!1b1!2b1!3b1!5b1!7b1!4b1!8m10!1m6!4m1!1e1!4m1!1e3!4m1!1e4!3sother_user_reviews!6m1!1e1!9b1!89b1!98m3!1b1!2b1!3b1!103b1!113b1!114m3!1b1!2m1!1b1!117b1!122m1!1b1!125b0!126b1!127b1!26m4!2m3!1i80!2i92!4i8!30m28!1m6!1m2!1i0!2i0!2m2!1i530!2i649!1m6!1m2!1i1268!2i0!2m2!1i1318!2i649!1m6!1m2!1i0!2i0!2m2!1i1318!2i20!1m6!1m2!1i0!2i629!2m2!1i1318!2i649!34m19!2b1!3b1!4b1!6b1!7b1!8m6!1b1!3b1!4b1!5b1!6b1!7b1!9b1!12b1!14b1!20b1!23b1!25b1!26b1!37m1!1e81!42b1!46m1!1e4!47m0!49m9!3b1!6m2!1b1!2b1!7m2!1e3!2b1!8b1!9b1!50m15!1m11!2m7!1u3!4sBuka+sekarang!5e1!9s0ahUKEwiCkZOrkcOJAxWXSWwGHSLGE3sQ_KkBCMAGKBY!10m2!3m1!1e1!3m1!1u3!4BIAE!2e2!3m1!3b1!59BQ2dBd0Fn!61b1!67m3!7b1!10b1!14b0!69i711"
        pb = self.setModifedPb(
            templatePb,
            sets,
        )

        params = {
            "tbm": "map",
            "authuser": "0",
            "hl": "id",
            "gl": "id",
            "pb": pb,
            "q": keyword,
            "tch": "1",
            "ech": "1",
            "psi": f"{kei}.{int(time())}.1",
        }

        result = {"items": self.extractSearch(firstOutput)["items"]}

        requestsecond = await self.req.get(
            "https://www.google.com/search", params=params, headers=headers
        )
        print(requestsecond.status_code)
        allSecond = loads((await requestsecond.aread()).decode()[0:-6])
        result["items"].extend(self.extractSearch(loads(allSecond["d"][5:]))["items"])
        FilePack("samples/second_search.json", "w").wjson(result)
        return result

    @staticmethod
    def extractSearch(data: list):
        result = {"items": [], "search_user": data[0][1].pop(0)[-3:]}

        for i, item in enumerate(data[0][1]):
            try:
                res = jmespath.search(
                    """
                    {
                        name: @[14][11],
                        address: join(`, `, @[14][2]),
                        item_id: @[14][227][0][0],
                        search_path: @[14][227][0][3],
                        place_id: @[14][227][0][4],
                        coordinate: [@[14][9][2], @[14][9][3]],
                        review_count: @[14][4][8],
                        rating_star: @[14][4][7],
                        region: @[14][30]
                    }
                    """,
                    item,
                )
                # res["schedules"] = [
                #     sched | {"schedule": BaseClass.convertTimeRange(sched["schedule"])}
                #     for sched in res["schedules"]
                # ]
                pb = BaseClass.setModifedPb(
                    templatePbDetail,
                    {
                        3: quote(f"1s{res['item_id']}"),
                        5: quote(f"3d{round(res['coordinate'][0], 7)}"),
                        6: quote(f"4d{round(res['coordinate'][1], 7)}"),
                        7: quote(f"16s{res['search_path']}").replace("/", "%2F"),
                        8: quote(f"19s{res['place_id']}"),
                    },
                )
                res["url"] = (
                    f"https://www.google.com/maps/place/{quote_plus(res['name'])}/data={pb}?authuser=0&hl=id&rclk=1"
                )
                result["items"].append(res)
            except Exception as err:
                print(f"error in {i}: {err}")

        return result

    async def test(self):
        pb1 = "!4m12!1m3!1d63462.474160147576!2d106.7970297!3d-6.210227199999999!2m3!1f0!2f0!3f0!3m2!1i1318!2i649!4f13.1!7i20!8i20!10b1!12m37!1m2!18b1!30b1!2m3!5m1!6e2!20e3!6m13!4b1!49b1!63m0!66b1!74i150000!75b1!85b1!89b1!91b1!114b1!149b1!196b1!206b1!10b1!12b1!13b1!14b1!16b1!17m1!3e1!20m4!5e2!6b1!8b1!14b1!46m1!1b0!94b1!96b1!19m4!2m3!1i360!2i120!4i8!20m57!2m2!1i203!2i100!3m2!2i4!5b1!6m6!1m2!1i86!2i86!1m2!1i408!2i240!7m42!1m3!1e1!2b0!3e3!1m3!1e2!2b1!3e2!1m3!1e2!2b0!3e3!1m3!1e8!2b0!3e3!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e9!2b1!3e2!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e10!2b0!3e4!2b1!4b1!9b0!22m2!1sW_soZ8b6C5eTseMPoozP2Ac!7e81!24m108!1m29!13m9!2b1!3b1!4b1!6i1!8b1!9b1!14b1!20b1!25b1!18m18!3b1!4b1!5b1!6b1!13b1!14b1!17b1!21b1!22b1!25b1!27m1!1b0!28b0!32b0!33m1!1b0!34b0!36e1!5m5!2b1!5b1!6b1!7b1!10b1!10m1!8e3!11m1!3e1!14m1!3b1!17b1!20m2!1e3!1e6!24b1!25b1!26b1!29b1!30m1!2b1!36b1!39m3!2m2!2i1!3i1!43b1!52b1!54m1!1b1!55b1!56m1!1b1!65m5!3m4!1m3!1m2!1i224!2i298!71b1!72m19!1m5!1b1!2b1!3b1!5b1!7b1!4b1!8m10!1m6!4m1!1e1!4m1!1e3!4m1!1e4!3sother_user_reviews!6m1!1e1!9b1!89b1!98m3!1b1!2b1!3b1!103b1!113b1!114m3!1b1!2m1!1b1!117b1!122m1!1b1!125b0!126b1!127b1!26m4!2m3!1i80!2i92!4i8!30m28!1m6!1m2!1i0!2i0!2m2!1i530!2i649!1m6!1m2!1i1268!2i0!2m2!1i1318!2i649!1m6!1m2!1i0!2i0!2m2!1i1318!2i20!1m6!1m2!1i0!2i629!2m2!1i1318!2i649!34m19!2b1!3b1!4b1!6b1!7b1!8m6!1b1!3b1!4b1!5b1!6b1!7b1!9b1!12b1!14b1!20b1!23b1!25b1!26b1!37m1!1e81!42b1!46m1!1e4!47m0!49m9!3b1!6m2!1b1!2b1!7m2!1e3!2b1!8b1!9b1!50m15!1m11!2m7!1u3!4sBuka+sekarang!5e1!9s0ahUKEwiCkZOrkcOJAxWXSWwGHSLGE3sQ_KkBCMAGKBY!10m2!3m1!1e1!3m1!1u3!4BIAE!2e2!3m1!3b1!59BQ2dBd0Fn!61b1!67m3!7b1!10b1!14b0!69i711"
        pb2 = "!4m12!1m3!1d32654819.923273914!2d117.88879999999999!3d-2.4456499999999997!2m3!1f0!2f0!3f0!3m2!1i1318!2i649!4f13.1!7i20!8i20!10b1!12m37!1m2!18b1!30b1!2m3!5m1!6e2!20e3!6m13!4b1!49b1!63m0!66b1!74i150000!75b1!85b1!89b1!91b1!114b1!149b1!196b1!206b1!10b1!12b1!13b1!14b1!16b1!17m1!3e1!20m4!5e2!6b1!8b1!14b1!46m1!1b0!94b1!96b1!19m4!2m3!1i360!2i120!4i8!20m57!2m2!1i203!2i100!3m2!2i4!5b1!6m6!1m2!1i86!2i86!1m2!1i408!2i240!7m42!1m3!1e1!2b0!3e3!1m3!1e2!2b1!3e2!1m3!1e2!2b0!3e3!1m3!1e8!2b0!3e3!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e9!2b1!3e2!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e10!2b0!3e4!2b1!4b1!9b0!22m2!1sv_soZ-i1MZCQseMPjJTgkQY!7e81!24m108!1m29!13m9!2b1!3b1!4b1!6i1!8b1!9b1!14b1!20b1!25b1!18m18!3b1!4b1!5b1!6b1!13b1!14b1!17b1!21b1!22b1!25b1!27m1!1b0!28b0!32b0!33m1!1b0!34b0!36e1!5m5!2b1!5b1!6b1!7b1!10b1!10m1!8e3!11m1!3e1!14m1!3b1!17b1!20m2!1e3!1e6!24b1!25b1!26b1!29b1!30m1!2b1!36b1!39m3!2m2!2i1!3i1!43b1!52b1!54m1!1b1!55b1!56m1!1b1!65m5!3m4!1m3!1m2!1i224!2i298!71b1!72m19!1m5!1b1!2b1!3b1!5b1!7b1!4b1!8m10!1m6!4m1!1e1!4m1!1e3!4m1!1e4!3sother_user_reviews!6m1!1e1!9b1!89b1!98m3!1b1!2b1!3b1!103b1!113b1!114m3!1b1!2m1!1b1!117b1!122m1!1b1!125b0!126b1!127b1!26m4!2m3!1i80!2i92!4i8!30m28!1m6!1m2!1i0!2i0!2m2!1i530!2i649!1m6!1m2!1i1268!2i0!2m2!1i1318!2i649!1m6!1m2!1i0!2i0!2m2!1i1318!2i20!1m6!1m2!1i0!2i629!2m2!1i1318!2i649!34m19!2b1!3b1!4b1!6b1!7b1!8m6!1b1!3b1!4b1!5b1!6b1!7b1!9b1!12b1!14b1!20b1!23b1!25b1!26b1!37m1!1e81!42b1!46m1!1e4!47m0!49m9!3b1!6m2!1b1!2b1!7m2!1e3!2b1!8b1!9b1!50m15!1m11!2m7!1u3!4sBuka+sekarang!5e1!9s0ahUKEwjJhJDbkcOJAxUQSGwGHQwKOGIQ_KkBCIYGKBY!10m2!3m1!1e1!3m1!1u3!4BIAE!2e2!3m1!3b1!59BQ2dBd0Fn!61b1!67m3!7b1!10b1!14b0!69i711"
        pb3 = "!4m12!1m3!1d63462.474160147576!2d106.7970297!3d-6.210227199999999!2m3!1f0!2f0!3f0!3m2!1i1318!2i649!4f13.1!7i20!8i40!10b1!12m37!1m2!18b1!30b1!2m3!5m1!6e2!20e3!6m13!4b1!49b1!63m0!66b1!74i150000!75b1!85b1!89b1!91b1!114b1!149b1!196b1!206b1!10b1!12b1!13b1!14b1!16b1!17m1!3e1!20m4!5e2!6b1!8b1!14b1!46m1!1b0!94b1!96b1!19m4!2m3!1i360!2i120!4i8!20m57!2m2!1i203!2i100!3m2!2i4!5b1!6m6!1m2!1i86!2i86!1m2!1i408!2i240!7m42!1m3!1e1!2b0!3e3!1m3!1e2!2b1!3e2!1m3!1e2!2b0!3e3!1m3!1e8!2b0!3e3!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e9!2b1!3e2!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e10!2b0!3e4!2b1!4b1!9b0!22m2!1sW_soZ8b6C5eTseMPoozP2Ac!7e81!24m108!1m29!13m9!2b1!3b1!4b1!6i1!8b1!9b1!14b1!20b1!25b1!18m18!3b1!4b1!5b1!6b1!13b1!14b1!17b1!21b1!22b1!25b1!27m1!1b0!28b0!32b0!33m1!1b0!34b0!36e1!5m5!2b1!5b1!6b1!7b1!10b1!10m1!8e3!11m1!3e1!14m1!3b1!17b1!20m2!1e3!1e6!24b1!25b1!26b1!29b1!30m1!2b1!36b1!39m3!2m2!2i1!3i1!43b1!52b1!54m1!1b1!55b1!56m1!1b1!65m5!3m4!1m3!1m2!1i224!2i298!71b1!72m19!1m5!1b1!2b1!3b1!5b1!7b1!4b1!8m10!1m6!4m1!1e1!4m1!1e3!4m1!1e4!3sother_user_reviews!6m1!1e1!9b1!89b1!98m3!1b1!2b1!3b1!103b1!113b1!114m3!1b1!2m1!1b1!117b1!122m1!1b1!125b0!126b1!127b1!26m4!2m3!1i80!2i92!4i8!30m28!1m6!1m2!1i0!2i0!2m2!1i530!2i649!1m6!1m2!1i1268!2i0!2m2!1i1318!2i649!1m6!1m2!1i0!2i0!2m2!1i1318!2i20!1m6!1m2!1i0!2i629!2m2!1i1318!2i649!34m19!2b1!3b1!4b1!6b1!7b1!8m6!1b1!3b1!4b1!5b1!6b1!7b1!9b1!12b1!14b1!20b1!23b1!25b1!26b1!37m1!1e81!42b1!46m1!1e4!47m0!49m9!3b1!6m2!1b1!2b1!7m2!1e3!2b1!8b1!9b1!50m15!1m11!2m7!1u3!4sBuka+sekarang!5e1!9s0ahUKEwixufy6kcOJAxXAXWwGHX3cCFcQ_KkBCLkGKBY!10m2!3m1!1e1!3m1!1u3!4BIAE!2e2!3m1!3b1!59BQ2dBd0Fn!61b1!67m3!7b1!10b1!14b0!69i711"
        self.comparePb(
            pb1,
            pb3,
        )

        res = await self.req.get(
            "https://www.google.com/maps/search/Toyota/", headers=headers
        )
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

        firstOutput = loads(initialData[3][2][5:])

        # required pb changes index 3,4,5,119,306
        sets = {
            3: f"1d{initialData[0][0][0]}",
            4: f"2d{initialData[0][0][1]}",
            5: f"3d{initialData[0][0][2]}",
            119: f"1s{kei}",
            306: f"9s{firstOutput[0][1][0][9]}",
        }

        self.comparePb(pb1, self.setModifedPb(pb1, sets))

        FilePack("temp/index.html", "w").write(html)
        FilePack("temp/res1.json", "w").write(dumps(firstOutput, indent=2))
        FilePack("temp/res2.json", "w").write(dumps(initialData, indent=2))

        print(initialData[0])

    async def handler(self):
        self.init()
        await self.searchByKeyword("Toyota")
        # await self.test()
        self.comparePb(
            "!4m7!3m6!1s0x2e69fc75a7f57c1f:0xff884596a7735602!8m2!3d-6.2467484!4d106.6269226!16s%2Fg%2F1tf5h1z1!19sChIJH3z1p3X8aS4RAlZzp5ZFiP8",
            # "!4m7!3m6!1s0x2e69fb5bbf64e71d:0xb81050591f4afe21!8m2!3d-6.2908205!4d106.6656466!16s%2Fg%2F11pd0qd7bh!19sChIJHedkv1v7aS4RIf5KH1lQELg",
            "!4m7!3m6!1s0x2e69fbfc30b00c79:0x9fdf5f17fb5ae95e!8m2!3d-6.2735204!4d106.7007677!16s%2Fg%2F11vyt21_5y!19sChIJeQywMPz7aS4RXula-xdf358",
        )
        await self.close()
