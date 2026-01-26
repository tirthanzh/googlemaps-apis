from .baseclass import BaseClass, re
from json import loads
from urllib.parse import unquote_plus
from ..helper.fs import FilePack
from time import strptime, strftime
import dateparser

cookies = {
    '__Secure-BUCKET': 'CJIG',
    'SEARCH_SAMESITE': 'CgQI1p8B',
    'iid': '%7BFA656079-7ECA-F9D5-ECC6-6649AA496E02%7D',
    'OTZ': '8433062_28_28__28_',
    'AEC': 'AaJma5tZjqiof0qNFyVbd0y3mR1QowzlVkB89tqpTI5mXF-E7YebpBagCA',
    'SID': 'g.a0005whX-mvX3DkhB21sSXATolxBwzzE1OjGsbYMr3HwF9x8tI4uv8WOAQcNeGADhIUesOcyogACgYKAVgSARASFQHGX2MiYYvxPrKEnnCSsDr38a06ARoVAUF8yKrhHxFXStc-XIewXGStYTOy0076',
    '__Secure-1PSID': 'g.a0005whX-mvX3DkhB21sSXATolxBwzzE1OjGsbYMr3HwF9x8tI4uIsWXXVhjARXSaXhCeAlUjQACgYKAboSARASFQHGX2MiD2AZTYK9drl8j8FGu1xRQRoVAUF8yKrzS6GVRPjxv5E3X15AWtna0076',
    '__Secure-3PSID': 'g.a0005whX-mvX3DkhB21sSXATolxBwzzE1OjGsbYMr3HwF9x8tI4ur4DfLJyRM6dhwgd9sg3T6AACgYKAegSARASFQHGX2MiwrtI4_Tad8-JZVijQOcZJRoVAUF8yKomFlsRGI95pNv0Mg7fd-uY0076',
    'HSID': 'ACx6IJP6f1iYcikwL',
    'SSID': 'Ascn7acdNOuIyYwhN',
    'APISID': 'hkmiakVuQy93s_4a/Aqt0XGdDq1jcCCpoY',
    'SAPISID': '6SOhWhvvSDcIlzfl/AIbrAl4QcbOf-ZBbj',
    '__Secure-1PAPISID': '6SOhWhvvSDcIlzfl/AIbrAl4QcbOf-ZBbj',
    '__Secure-3PAPISID': '6SOhWhvvSDcIlzfl/AIbrAl4QcbOf-ZBbj',
    'NID': '528=ltfKZwbstxqAxdGooZ2e2-zA2dlK4TSF-dzDpeQBRKIZdcMJZNFc5s0Ik1s_5MeQHaBvZAZ9Ai1krZHl9qQH_HPoBSon5DbH16oKEe_XNR6nosNKXVKPQQ1ImJfKE7o2xTL7rIHB6cSyDHTSUqziRtU_YuzmYujOVaBOzlw_ZnwbfxS92012S9zctRoC07Lz965HyMhvA1tZ9i5IgvTDl5pHKVvESZGBqTxdHYSIDicjtcnaOn1GnvyRfo5wipGSaS-6INz9KUDtITSwvN88q7Gop-jXRX4dA326QvlVMZ2Ey7jw_fkcxFmedq7L-c8IlsOUsL8MhyYfEAzx4ePUA4OKlZdFOOwWwqMFn7rTpOjnecUN03ZVwdyT79pa5O7U__xSHPqs45pxZ-VSC0u_5LC4UWCipVkhnJOgmevz3r5le448C6Jf4OH8C4J43K83ySEAAXmLT09AOal_je-QF15v1TOserGUmpd8W0LFxdJD5bsAnN9QrZ0lpRNZNWNn2cE-NGQ0Rw4VcV12rbphve5iY0koT8z5vBWCnHtSeJ9uU0D1H_kXazdVXmmqeekz4jtzoFzZiAVoLbGHFTxK1v-gy_b1aNTxO2S2nygpgt3hM68w2s6-SnJM6i3qZ7-LvPzB8j57F6Hqwf_eB7gihq2sPB5d5T0bPb5-ShxiaIZqoiiE2jCnvV-Dk_Qd9SvuHckvwv8Q4HwR1_PE4sLbKY7h6tbGMNS7avctyySUu_a35ACp3EvAZ5OOW__GbcWo2ufpYp_omAFePP3MRAFC5mW9xjKO-jmngtHgF5WHtemRrm_kC-3CHZfK81PQO6KuLxJO80QLZXSbM8pwVK6EZsltVZBXJEqLkv06z1N4EgVM6AT6v55b29TSqZqT_kUulwoIq0rvjRZJdYhW3SBNiWEk3LdT271wHgdT6zbaY2pnkERsdkHIU7PtR1yV5sPBg_ZsTDiWyNMhNNbY2i-0d-AmcLs0WHotk3lZ8iulMy0LfWtddEHsDiJP_XB7b_YnPlIRhMxzQoBnPCIrpFYPywBoO771UD2TRXk9_Z8UfnVjCx-u61vtbDccqce9BtLQXWJwyl6l9ebctNLRY3eBq9QfvbHi8lHrujpUsMRU78vs3g',
    '__Secure-STRP': 'AD6Dogv2pwuE6rlFkpHfaXh42bwPRtdeSHJ_-agmK8LF5O6cCH9EsBYyJWHlROob-WswGrTpKqhCwXtGu-DfzzEtyHo0LzQcFg',
    '__Secure-1PSIDTS': 'sidts-CjEB7I_69Et4KPOOCdo6MmxhmcU7jAsyUI2TUuPHyxEXteM7DuXXPoHli8vi4p7s-q4bEAA',
    '__Secure-3PSIDTS': 'sidts-CjEB7I_69Et4KPOOCdo6MmxhmcU7jAsyUI2TUuPHyxEXteM7DuXXPoHli8vi4p7s-q4bEAA',
    'SIDCC': 'AKEyXzVZTwsYbFMjL26MT1Wf5hLr4ejsFnvYPdqfPeW0tWakubvWImpV7jf4TC5sd29466ero7g',
    '__Secure-1PSIDCC': 'AKEyXzUcBYs1yxNYlCKmavj-GG1NzrXvKWrkfvnxmBLFdbIzVscF5i_oTrngekVdS5zV3ADrmhA',
    '__Secure-3PSIDCC': 'AKEyXzVMs_Be4Mtj0-eQkjTmGvxVz4E8di-XYJsfaRwUc4VXs8Z12tW0esqTGEGfZTEL5yNVcsA',
}

headers = {
    'accept': '*/*',
    'accept-language': 'en-GB,en;q=0.9,en-US;q=0.8,id;q=0.7',
    'cache-control': 'no-cache',
    'downlink': '10',
    'pragma': 'no-cache',
    'priority': 'u=1, i',
    'referer': 'https://www.google.com/',
    'rtt': '50',
    'sec-ch-ua': '"Not(A:Brand";v="8", "Chromium";v="144", "Google Chrome";v="144"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36',
    'x-browser-channel': 'stable',
    'x-browser-copyright': 'Copyright 2025 Google LLC. All rights reserved.',
    'x-browser-validation': '5sIVVtVmIdhoPXzr4AHI3aD5P60=',
    'x-browser-year': '1969',
    'x-maps-diversion-context-bin': 'CAE=',
}

templatePbReviews = "!1m6!1s0x2e69fb901973af61:0x5f705ee561f0b3ba!6m4!4m1!1e1!4m1!1e3!2m2!1i10!2s!5m2!1sMiZ3ad3DKMar4-EPzo_RuAo!7e81!8m9!2b1!3b1!5b1!7b1!12m4!1b1!2b1!4m1!1e1!11m4!1e3!2e1!6m1!1i2!13m1!1e1"
templatePbReviewsNext = "!1m6!1s0x2e69fb901973af61:0x5f705ee561f0b3ba!6m4!4m1!1e1!4m1!1e3!2m2!1i10!2sCAESY0NBRVFDaHBFUTJwRlNVRlNTWEJEWjI5QlVEZGZURUZSUVVKZlgxOWZSV2hFYTJaamJFUnRka05JV1dSbE1sVkVTVUZCUVVGQlIyZHVPVEpTV1VOaFpVY3lWREpyV1VGRFNVRQ==!5m2!1sMiZ3ad3DKMar4-EPzo_RuAo!7e81!8m9!2b1!3b1!5b1!7b1!12m4!1b1!2b1!4m1!1e1!11m4!1e3!2e1!6m1!1i2!13m1!1e1"


class Reviews(BaseClass):

    async def get_first_reviews(self, url: str):
        params = unquote_plus(url.split("data=")[1].split("&")[0])
        itemId = re.search(r"0x[^:]+:0x[^!]+", params)[0]
        print(itemId)

        pb = self.setModifedPb(
            templatePbReviews,
            {
                2: f"1s{itemId}",
            },
        )
        response = await self.req.get(
            "https://www.google.com/maps/rpc/listugcposts",
            params={"authuser": "0", "hl": "id", "gl": "id", "pb": pb},
            headers=headers
        )
        print(response.status_code)
        raw_data = loads(response.text[5:])

        result = self.extract_data(raw_data, itemId, "MiZ3ad3DKMar4-EPzo_RuAo")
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
            headers=headers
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
        if len(raw_data) > 1:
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
        else:
            result["next_cursor"] = None
        return result
