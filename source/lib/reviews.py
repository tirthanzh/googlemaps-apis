from .baseclass import BaseClass, re
from json import loads
from urllib.parse import unquote_plus
from ..helper.fs import FilePack
from time import strptime, strftime
import dateparser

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

templatePbReviews = "!1m6!1s0x2e69f1ec124c6039:0xfeb1f9d540d84287!6m4!4m1!1e1!4m1!1e3!2m2!1i10!2s!5m2!1sCv6yZ_msNqSd4-EPk4rfqA8!7e81!8m9!2b1!3b1!5b1!7b1!12m4!1b1!2b1!4m1!1e1!11m0!13m1!1e1"
templatePbReviewsNext = "!1m6!1s0x2e69f1ec124c6039:0xfeb1f9d540d84287!6m4!4m1!1e1!4m1!1e3!2m2!1i10!2sCAESY0NBRVFGQnBFUTJwRlNVRlNTWEJEWjI5QlVEZGZURWQ1YjJsZlgxOWZSV2hCZUhveE0wSlVOV05rTlU4MFIzZERiMEZCUVVGQlIyZHVPVE5TVVVOcFZVMHplVTh3V1VGRFNVRQ==!5m2!1sCv6yZ_msNqSd4-EPk4rfqA8!7e81!8m9!2b1!3b1!5b1!7b1!12m4!1b1!2b1!4m1!1e1!11m0!13m1!1e1"


class Reviews(BaseClass):

    async def get_first_reviews(self, url: str):
        res = await self.req.get(url, headers=headers)
        html = (await res.aread()).decode()
        print("Size html first review: {}".format(len(html)))

        kei = html.split("kEI='", 1)[-1].split("';", 1)[0]
        params = unquote_plus(url.split("data=")[1].split("&")[0])
        print(params)
        itemId = re.search(r"0x[^:]+:0x[^!]+", params)[0]

        pb = self.setModifedPb(
            templatePbReviews,
            {
                2: f"1s{itemId}",
                12: f"1s{kei}",
            },
        )
        response = await self.req.get(
            "https://www.google.com/maps/rpc/listugcposts",
            params={"authuser": "0", "hl": "id", "gl": "id", "pb": pb},
        )
        print(response.status_code)
        raw_data = loads(response.text[5:])
        FilePack("temp/raw_review.json", "w").wjson(raw_data, 2)

        result = self.extract_data(raw_data, itemId, kei)
        FilePack("temp/result_reviews.json", "w").wjson(result, 2)
        return result

    async def get_next_reviews(self, next_cursor: str):
        splited_cursor = next_cursor.split("!")
        pb = self.setModifedPb(
            templatePbReviewsNext,
            {
                2: f"1s{splited_cursor[0]}",
                12: f"1s{splited_cursor[1]}",
                10: f"2s{splited_cursor[2]}",
            },
        )
        response = await self.req.get(
            "https://www.google.com/maps/rpc/listugcposts",
            params={"authuser": "0", "hl": "id", "gl": "id", "pb": pb},
        )
        print(response.status_code)
        raw_data = loads(response.text[5:])
        print("Size html next review: {}".format(len(response.text)))

        result = self.extract_data(raw_data, splited_cursor[0], splited_cursor[1])
        return result

    @staticmethod
    def extract_attacment(review):
        result = []
        try:
            for attacment_raw in review[0][2][2]:
                try:
                    height, width = attacment_raw[1][6][2]
                    result.append(
                        {
                            "url": f"{attacment_raw[1][6][0]}=w{width}",
                            "heigth": height,
                            "width": width,
                            "coordinate": {
                                "lat": attacment_raw[1][8][0][2],
                                "lon": attacment_raw[1][8][0][1],
                            },
                        }
                    )
                except:
                    pass
            return result
        except:
            return []

    def extract_data(self, raw_data: any, itemId: str, kei: str):
        result = {
            "next_cursor": f"{itemId}!{kei}!{raw_data[1]}" if raw_data[1] else None,
            "reviews": [],
        }
        for review in raw_data[2]:
            try:
                item = {
                    "user_name": review[0][1][4][5][0],
                    "review": review[0][2][15][0][0],
                    "ratting_star": review[0][2][0][0],
                    "attacments": Reviews.extract_attacment(review),
                }
                try:
                    time = review[0][2][2][0][1][21][6][8]
                    item["post_date"] = strftime(
                        "%Y-%m-%d",
                        strptime(f"{time[0]}-{time[1]}-{time[2]}", "%Y-%m-%d"),
                    )
                except:
                    if review[0][1][6]:
                        item["post_date"] = dateparser.parse(
                            review[0][1][6], region="ID", languages=["id"]
                        ).strftime("%Y-%m-%d")
                        item["post_date_predict"] = True
                    else:
                        item["post_date"] = None
                try:
                    item["user_contribute_rank"] = review[0][1][4][5][10][0]
                except:
                    item["user_contribute_rank"] = None
                result["reviews"].append(item)
            except:
                pass
        if len(result["reviews"]) < 10:
            result["next_cursor"] = None
        return result
