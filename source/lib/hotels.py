from .baseclass import BaseClass
from time import time
from srsly import json_loads
from asyncio import gather
from source.helper.list_get import lget
from urllib.parse import quote
import re

headers = {
    'accept': '*/*',
    'accept-language': 'id-ID,en;q=0.9,en-US;q=0.8,id;q=0.7',
    'available-dictionary': ':0leZQVGIEVuEU4pFjnqgSaDYDKNxF8JYfLBIvqSYT8w=:',
    'cache-control': 'no-cache',
    'downlink': '4.95',
    'pragma': 'no-cache',
    'priority': 'u=1, i',
    'referer': 'https://www.google.com/',
    'rtt': '50',
    'sec-ch-ua': '"Chromium";v="143", "Not A(Brand";v="24", "Google Chrome";v="143"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36',
    'x-browser-channel': 'stable',
    'x-browser-copyright': 'Copyright 2025 Google LLC. All rights reserved.',
    'x-browser-validation': 'UujAs0GAwdnCJ9nvrswZ+O+oco0=',
    'x-browser-year': '1969',
    'x-maps-diversion-context-bin': 'CAE=',
}

templatePB = "!4m12!1m3!1d19581.822200054154!2d106.6893312!3d-6.2717952!2m3!1f0!2f0!3f0!3m2!1i851!2i948!4f13.1!7i20!10b1!12m26!1m5!18b1!30b1!31m1!1b1!34e1!2m4!5m1!6e2!20e3!39b1!10b1!12b1!13b1!16b1!17m1!3e1!20m4!5e2!6b1!8b1!14b1!46m1!1b0!96b1!99b1!19m4!2m3!1i360!2i120!4i8!20m65!2m2!1i203!2i100!3m2!2i4!5b1!6m6!1m2!1i86!2i86!1m2!1i408!2i240!7m33!1m3!1e1!2b0!3e3!1m3!1e2!2b1!3e2!1m3!1e2!2b0!3e3!1m3!1e8!2b0!3e3!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e10!2b0!3e4!1m3!1e9!2b1!3e2!2b1!9b0!15m16!1m7!1m2!1m1!1e2!2m2!1i195!2i195!3i20!1m7!1m2!1m1!1e2!2m2!1i195!2i195!3i20!22m6!1sIxpmaYjXH46Y4-EPs6eekQU:2!2s1i:0,t:11886,p:IxpmaYjXH46Y4-EPs6eekQU:2!7e81!12e5!17sIxpmaYjXH46Y4-EPs6eekQU:92!18e15!24m109!1m30!13m9!2b1!3b1!4b1!6i1!8b1!9b1!14b1!20b1!25b1!18m19!3b1!4b1!5b1!6b1!9b1!13b1!14b1!17b1!20b1!21b1!22b1!27m1!1b0!28b0!32b1!33m1!1b1!34b1!36e2!10m1!8e3!11m1!3e1!14m1!3b0!17b1!20m2!1e3!1e6!24b1!25b1!26b1!27b1!29b1!30m1!2b1!36b1!37b1!39m3!2m2!2i1!3i1!43b1!52b1!54m1!1b1!55b1!56m1!1b1!61m2!1m1!1e1!65m5!3m4!1m3!1m2!1i224!2i298!72m22!1m8!2b1!5b1!7b1!12m4!1b1!2b1!4m1!1e1!4b1!8m10!1m6!4m1!1e1!4m1!1e3!4m1!1e4!3sother_user_google_review_posts__and__hotel_and_vr_partner_review_posts!6m1!1e1!9b1!89b1!98m3!1b1!2b1!3b1!103b1!113b1!114m3!1b1!2m1!1b1!117b1!122m1!1b1!126b1!127b1!26m4!2m3!1i80!2i92!4i8!30m28!1m6!1m2!1i0!2i0!2m2!1i530!2i948!1m6!1m2!1i801!2i0!2m2!1i851!2i948!1m6!1m2!1i0!2i0!2m2!1i851!2i20!1m6!1m2!1i0!2i928!2m2!1i851!2i948!34m19!2b1!3b1!4b1!6b1!8m6!1b1!3b1!4b1!5b1!6b1!7b1!9b1!12b1!14b1!20b1!23b1!25b1!26b1!31b1!37m1!1e81!42b1!47m0!49m10!3b1!6m2!1b1!2b1!7m2!1e3!2b1!8b1!9b1!10e2!50m4!2e2!3m2!1b1!3b1!67m5!7b1!10b1!14b1!15m1!1b0!69i762"


cookies_detail = {
    '__Secure-BUCKET': 'CO8G',
    'DV': 'k7RqdLZOT30fEKMYZTqdNnFqAzlxuxk',
    '__Secure-STRP': 'AD6DogtcL4fkDUXrHw0VF5rSYJqZuggQTnx-INRQCw1O7G6BiFkrb1CwXNh22Ir29GL0jON_AcVZ6tMhkU5XTKm5UdEpAYUf_iMe',
    'NID': '528=cHxYxeuXLhMyhfdBTHp7HiI_tLQVAqp5QhCuiPTmQa_89o7pput_dJH9XUwkI-PbIaNXajAonR1HyMlmd7ZMzJW7B49SAYqYdHXC9XXDCRIxywKkp-tEsz2dn2a_dUCFahAZ8AY6a-P1_K2Ica0s8rLaY0mAKogLrdOQO5zuqxFSrnlK5rX56zFzhQgRQFloKa-uiKTcJnwCk_1q0LdhJ4kYhs9ZYxoD',
}

headers_detail = {
    'accept': '*/*',
    'accept-language': 'en-GB,en;q=0.9',
    'cache-control': 'no-cache',
    'downlink': '10',
    'pragma': 'no-cache',
    'priority': 'u=1, i',
    'referer': 'https://www.google.com/',
    'rtt': '100',
    'sec-ch-ua': '"Chromium";v="143", "Not A(Brand";v="24", "Google Chrome";v="143"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36',
    'x-browser-channel': 'stable',
    'x-browser-copyright': 'Copyright 2025 Google LLC. All rights reserved.',
    'x-browser-validation': 'UujAs0GAwdnCJ9nvrswZ+O+oco0=',
    'x-browser-year': '1969',
    'x-maps-diversion-context-bin': 'CAE=',
}

class Hotels(BaseClass):
    def init(self):
        super().init()
        self.req.headers = headers
    
    async def extract(self, raw_item: list[list], keyword: str):
        try:
            raw_item = raw_item[1]
            undetailted = {
                "hotel_url": lget(raw_item, "7.0"),
                "hotel_domain": lget(raw_item, "7.1"),
                "item_id": raw_item[10],
                "item_query": "!".join([
                    raw_item[10],
                    *(str(f) for f in raw_item[9][-2:]),
                    raw_item[89],
                    raw_item[0],
                    raw_item[209],
                    raw_item[11],
                ]),
                "name": raw_item[11],
                "coordinate": raw_item[9][-2:],
                "address": ", ".join(raw_item[2]),
            }

            detail_raw = await self.fetch_detail(undetailted["item_query"])
            m = re.match(r"^\d", lget(detail_raw, "6.35.6") or "")
            
            result = undetailted | {
                "hotel_star": m.group() if m else None,
                "rating_star": lget(detail_raw, "6.4.7"),
                "review_count": lget(detail_raw, "6.4.8"),
                "coordinate": lget(detail_raw, "4.0")[1:],
                "categories": lget(detail_raw, "6.13"),
                "checkin_out_date": ":".join(lget(detail_raw, "6.35")[:2]) if lget(detail_raw, "6.35") else None,
                "prices": [],
                "desc": "\n".join(lget(detail_raw, "6.32.2.7.0") or [])
            }

            for service in lget(detail_raw, "6.35.44"):
                result["prices"].append({
                    "site_checkin_url": service[5][0],
                    "site_name": service[0],
                    "start_price": service[22],
                    "end_price": service[21],
                    "rooms": [{
                        "beds_avaliable": lget(i, "0"),
                        "room_checkin_url":lget(i, "2.0.0"),
                        "room_price": lget(i, "2.3"),
                    } for i in lget(service, "27") or []],

                })
            
            return result
        except: pass

    async def fetch_detail(self, item_query: str):
        item_id, lat, lng, search_path, second_hash, strong_hash, name = item_query.split("!")
        res = await self.req.get(
            f'https://www.google.com/maps/preview/place?authuser=0&hl=en&gl=id&pb=!1m16!1s{quote(item_id)}!3m8!1m3!1d311659.6063684381!2d{lng}!3d{lat}!3m2!1i851!2i948!4f13.1!4m2!3d{lat}!4d{lng}!15m2!1m1!4s{quote(search_path)}!12m4!2m3!1i360!2i120!4i8!13m57!2m2!1i203!2i100!3m2!2i4!5b1!6m6!1m2!1i86!2i86!1m2!1i408!2i240!7m33!1m3!1e1!2b0!3e3!1m3!1e2!2b1!3e2!1m3!1e2!2b0!3e3!1m3!1e8!2b0!3e3!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e10!2b0!3e4!1m3!1e9!2b1!3e2!2b1!9b0!15m8!1m7!1m2!1m1!1e2!2m2!1i195!2i195!3i20!14m2!1s{quote(second_hash)}!7e81!15m113!1m34!4e1!13m9!2b1!3b1!4b1!6i1!8b1!9b1!14b1!20b1!25b1!15m1!1i2!18m20!3b1!4b1!5b1!6b1!9b1!13b1!14b1!17b1!20b1!21b1!22b1!27m1!1b0!28b0!30b1!32b1!33m1!1b1!34b1!36e2!10m1!8e3!11m1!3e1!14m1!3b0!17b1!20m2!1e3!1e6!24b1!25b1!26b1!27b1!29b1!30m1!2b1!36b1!37b1!39m3!2m2!2i1!3i1!43b1!52b1!54m1!1b1!55b1!56m1!1b1!61m2!1m1!1e1!65m5!3m4!1m3!1m2!1i224!2i298!72m22!1m8!2b1!5b1!7b1!12m4!1b1!2b1!4m1!1e1!4b1!8m10!1m6!4m1!1e1!4m1!1e3!4m1!1e4!3sother_user_google_review_posts__and__hotel_and_vr_partner_review_posts!6m1!1e1!9b1!89b1!98m3!1b1!2b1!3b1!103b1!113b1!114m3!1b1!2m1!1b1!117b1!122m1!1b1!126b1!127b1!21m28!1m6!1m2!1i0!2i0!2m2!1i530!2i948!1m6!1m2!1i801!2i0!2m2!1i851!2i948!1m6!1m2!1i0!2i0!2m2!1i851!2i20!1m6!1m2!1i0!2i928!2m2!1i851!2i948!22m1!1e81!30m7!3b1!4b1!6m1!2b1!7m1!2b1!9b1!34m5!7b1!10b1!14b1!15m1!1b0!37i762!38s{quote(strong_hash)}!39s{quote(name)}',
            cookies=cookies_detail,
            headers=headers_detail,
        )

        return json_loads((await res.aread()).decode()[5:])

    async def search(self, near_in: str, start_range: tuple[int, int]):
        keyword = f"Hotels near {near_in} {start_range[0]}-{start_range[1]} star"
        res = await self.req.get("https://www.google.com/search", params={
            "tbm": "map",
            "authuser": "0",
            "hl": "id",
            "gl": "id",
            "pb": templatePB,
            "q": keyword,
            "oq": keyword,
            "gs_l": "maps.3..38i377i430i446k1j38i377i430i444k1l3j38i377i430i426k1.12518.18154.1.18402.16.16.....275.1362.7j4j1.12.....0....1..maps..4.11.1152.0..38i426k1j38i376k1j38i377k1.",
            "tch": "1",
            "ech": "1",
            "psi": f"IxpmaYjXH46Y4-EPs6eekQU.{int(time())}.1"
        })
        upper = json_loads((await res.aread()).decode()[:-6])
        data = json_loads(upper["d"][5:])

        items = [i for i in (await gather(*[self.extract(r, keyword) for r in data[64]])) if i]

        return {
            "size": len(items),
            "items": items
        }



