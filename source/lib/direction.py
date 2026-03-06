from dotenv import load_dotenv

load_dotenv()

from .baseclass import BaseClass
from jmespath import compile as compile_jmespath
from srsly import json_loads, read_json

type Point = tuple[float, float]

headers = {   
    "accept": "*/*",
    "accept-language": "en-GB,en;q=0.9",
    "cache-control": "no-cache",
    "downlink": "10",
    "pragma": "no-cache",
    "priority": "u=1, i",
    "rtt": "0",
    "sec-ch-ua": "\"Not:A-Brand\";v=\"99\", \"Chromium\";v=\"145\", \"Google Chrome\";v=\"145\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "x-browser-channel": "stable",
    "x-browser-copyright": "Copyright 2025 Google LLC. All rights reserved.",
    "x-browser-validation": "cr7cHVG+SNcWXljUH9Du0os0RUg=",
    "x-browser-year": "1969",
    "x-maps-diversion-context-bin": "CAE=",
    "Referer": "https://www.google.com/"
}

TEMPLATE_DIRECTION_PREVIEW_PB = "!1m5!3m2!3d-6.2724309!4d106.7126859!6e2!19sGhIJ7K03IPgWGcARgDRSpZytWkA!1m4!3m2!3d-6.150768265449775!4d106.60890672918812!6e2!3m12!1m3!1d27926.072951212096!2d106.60226755360256!3d-6.168958607427765!2m3!1f0!2f0!3f0!3m2!1i1057!2i948!4f13.1!6m51!1m5!18b1!30b1!31m1!1b1!34e1!2m4!5m1!6e2!20e3!39b1!6m23!49b1!66b1!74i150000!85b1!91b1!114b1!149b1!206b1!209b1!212b1!216b1!222b1!223b1!232b1!234b1!235b1!244b1!246b1!250b1!253b1!258b1!260b1!266b1!10b1!12b1!13b1!14b1!16b1!17m1!3e1!20m4!5e2!6b1!8b1!14b1!46m1!1b0!96b1!99b1!15m4!1ssgupadLEHaaP4-EP7fWK2QU!4m1!2i8145!7e81!20m28!1m6!1m2!1i0!2i0!2m2!1i530!2i948!1m6!1m2!1i1007!2i0!2m2!1i1057!2i948!1m6!1m2!1i0!2i0!2m2!1i1057!2i20!1m6!1m2!1i0!2i928!2m2!1i1057!2i948!27b1!28m0!40i769!47m2!8b1!10e2!50s"
TEMPLATE_DIRECTION_PREVIEW_PB_LATLNG = "!1m4!3m2!3d-6.2841178054128655!4d106.71408244897125!6e2!1m0!3m12!1m3!1d6216.830088831683!2d106.71267225277848!3d-6.284632447349353!2m3!1f0!2f0!3f0!3m2!1i873!2i948!4f13.1!6m27!1m5!18b1!30b1!31m1!1b1!34e1!2m4!5m1!6e2!20e3!39b1!10b1!12b1!13b1!14b1!16b1!17m1!3e1!20m4!5e2!6b1!8b1!14b1!46m1!1b0!96b1!99b1!15m4!1sDQqpad_LJvG84-EPt-vYsQk!4m1!2i8145!7e81!20m28!1m6!1m2!1i0!2i0!2m2!1i530!2i948!1m6!1m2!1i823!2i0!2m2!1i873!2i948!1m6!1m2!1i0!2i0!2m2!1i873!2i20!1m6!1m2!1i0!2i928!2m2!1i873!2i948!27b1!28m0!40i769!47m2!8b1!10e2!50s"

SUMMARY_JMESPATH = compile_jmespath("""
{
origin_coordinate: [[0][0][0][0][0][2][2], [0][0][0][0][0][2][3]],
origin_address: [0][0][0][0][1][0][1],
destination_coordinate: [[0][0][1][0][0][2][2], [0][0][1][0][0][2][3]],
destination_address: [0][0][1][0][1][0][1],
best_routes: [0][1][*].{
    street: @[0][1],
    distance_meter: @[0][2][0],
    distance_text: @[0][2][1],
    estimate_second: @[0][3][0],
    estimate_text: @[0][3][1]
}
}
""")

class Direction(BaseClass):
    async def fetch_direction(self, origin: Point, destination: Point):
        response = await self.req.get(
            "https://www.google.com/maps/preview/directions",
            params={
                "authuser": "0",
                "hl": "en",
                "gl": "id",
                "pb": BaseClass.setModifedPb(
                    TEMPLATE_DIRECTION_PREVIEW_PB_LATLNG,
                    {
                        3: f"3d{origin[0]}",
                        4: f"4d{origin[1]}",
                        10: f"2d{destination[1]}",
                        11: f"3d{destination[0]}",
                        15: f"2d{destination[1]}",
                        16: f"3d{destination[0]}"
                    }
                )
            },
            headers=headers,
            timeout=12
        )
        print("request sended")
        text = (await response.aread()).decode()
        
        raw = json_loads(text[5:])

        origin_id = raw[0][0][0][0][0][18]
        destination_id = raw[4]

        print(origin, origin_id, destination, destination_id)

        pb = BaseClass.setModifedPb(
            TEMPLATE_DIRECTION_PREVIEW_PB,
            {
                3: f"3d{origin[0]}",
                4: f"4d{origin[1]}",
                6: f"19s{origin_id}",   
                9: f"3d{destination[0]}",
                10: f"4d{destination[1]}",
                15: f"2d{destination[1]}",
                16: f"3d{destination[0]}",
                78: f"1s{destination_id}"
            }
        )
        self.comparePb(TEMPLATE_DIRECTION_PREVIEW_PB, pb)

        response = await self.req.get(
            "https://www.google.com/maps/preview/directions",
            params={
                "authuser": "0",
                "hl": "en",
                "gl": "id",
                "pb": pb
            },
            headers=headers,
            timeout=12
        )
        print("request sended")

        text = (await response.aread()).decode()
        
        return json_loads(text[5:])


    async def summary_direction(self, origin: Point, destination: Point):
        raw = await self.fetch_direction(origin, destination)
        return SUMMARY_JMESPATH.search(raw)



    

        
