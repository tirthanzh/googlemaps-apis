from .baseclass import BaseClass
from srsly import json_loads
from time import time
from jmespath import compile

headers = {
    'accept': '*/*',
    'accept-language': 'en-GB,en;q=0.9,en-US;q=0.8,id;q=0.7',
    'downlink': '5.2',
    'priority': 'u=1, i',
    'referer': 'https://www.google.com/',
    'rtt': '200',
    'sec-ch-ua': '"Chromium";v="142", "Not_A Brand";v="99", "Google Chrome";v="142"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36',
    'x-maps-diversion-context-bin': 'CAE=',
}

templatePbSuggestion = "!2i7!4m9!1m3!1d19705.757783598798!2d106.6910036!3d-6.2717952!2m0!3m2!1i573!2i954!4f13.1!7i20!10b1!12m26!1m5!18b1!30b1!31m1!1b1!34e1!2m4!5m1!6e2!20e3!39b1!10b1!12b1!13b1!16b1!17m1!3e1!20m4!5e2!6b1!8b1!14b1!46m1!1b0!96b1!99b1!19m4!2m3!1i360!2i120!4i8!20m57!2m2!1i203!2i100!3m2!2i4!5b1!6m6!1m2!1i86!2i86!1m2!1i408!2i240!7m33!1m3!1e1!2b0!3e3!1m3!1e2!2b1!3e2!1m3!1e2!2b0!3e3!1m3!1e8!2b0!3e3!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e10!2b0!3e4!1m3!1e9!2b1!3e2!2b1!9b0!15m8!1m7!1m2!1m1!1e2!2m2!1i195!2i195!3i20!22m3!1s5AkLacGSD-af4-EPlsa-2Ac!7e81!17s5AkLacGSD-af4-EPlsa-2Ac:88!23m2!4b1!10b1!24m109!1m30!13m9!2b1!3b1!4b1!6i1!8b1!9b1!14b1!20b1!25b1!18m19!3b1!4b1!5b1!6b1!9b1!13b1!14b1!17b1!20b1!21b1!22b1!27m1!1b0!28b0!32b1!33m1!1b1!34b1!36e2!10m1!8e3!11m1!3e1!14m1!3b0!17b1!20m2!1e3!1e6!24b1!25b1!26b1!27b1!29b1!30m1!2b1!36b1!37b1!39m3!2m2!2i1!3i1!43b1!52b1!54m1!1b1!55b1!56m1!1b1!61m2!1m1!1e1!65m5!3m4!1m3!1m2!1i224!2i298!72m22!1m8!2b1!5b1!7b1!12m4!1b1!2b1!4m1!1e1!4b1!8m10!1m6!4m1!1e1!4m1!1e3!4m1!1e4!3sother_user_google_review_posts__and__hotel_and_vr_partner_review_posts!6m1!1e1!9b1!89b1!98m3!1b1!2b1!3b1!103b1!113b1!114m3!1b1!2m1!1b1!117b1!122m1!1b1!126b1!127b1!26m4!2m3!1i80!2i92!4i8!34m19!2b1!3b1!4b1!6b1!8m6!1b1!3b1!4b1!5b1!6b1!7b1!9b1!12b1!14b1!20b1!23b1!25b1!26b1!31b1!37m1!1e81!47m0!49m10!3b1!6m2!1b1!2b1!7m2!1e3!2b1!8b1!9b1!10e2!61b1!67m5!7b1!10b1!14b1!15m1!1b0!69i757"

suggestion_jmespath_exp = compile(
"""
{
    suggestions: @[0][1][*].{
        name: @[22][1][0],
        coordinate: [@[22][11][2], @[22][11][3]],
        address: @[22][2][0],
        item_id: @[22][13][0][0],
        country_code: @[22][34]
    },
    keyword: @[0][0],
    next_kei: @[7]
}
"""
)

class Suggestion(BaseClass):
    
    async def fetch_suggestion(self, keyword: str, lat: float, lng: float, kei: str = ""):
        pb = self.setModifedPb(templatePbSuggestion, {
            1: f"2i{len(keyword)}",
            5: f"2d{lng}",
            6: f"3d{lat}",
            107: f"17s{kei}:88"
        })
        response = await self.req.get("https://www.google.com/s", params={
                "tbm":"map",
                "gs_ri":"maps",
                "suggest":"p",
                "authuser":"0",
                "hl":"en",
                "gl":"id",
                "psi":f"{kei}.{int(time())}.1",
                "q":keyword,
                "ech":"17",
                "pb": pb
            }, headers=headers)
        buf = await response.aread()
        return json_loads(buf[5::])
    
    @staticmethod
    def extract_suggestion(raw: list[list]) -> list[dict]:
        return [place if isinstance(place["coordinate"][0], (float, int)) else { "keyword": place["name"] } for place in suggestion_jmespath_exp.search(raw)["suggestions"]]

