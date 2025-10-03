import jmespath
import json
from urllib.parse import quote_plus


class ExtractRegionResponse:
    def __init__(self, data: list):
        self.data = data

    async def base(self):
        mapping = {
            "name": None,
            "address": None,
            "item_id": None,
            "search_path": None,
            "place_id": None,
            "coordinate": [None, None],
            "review_count": None,
            "rating_star": None,
            "region": None,
            "scheduler": None,
            "status": None,
            "detail": {
                "category": None,
                "website": None,
                "phone": None,
                "open_hours": None,
                "type": "REGION",
                "address_list": [],
            },
            "tags": None,
            "description": None,
            "hotel_detail": {
                "check_in": None,
                "check_out": None,
                "prices_option": None,
                "about": None,
                "facility": None,
                "location_summary": None,
                "similar_hotels_nearby": None,
                "in_this_place": None,
            },
            "restaurant_detail": {
                "reservation": None,
                "order_online": None,
                "price_reports": None,
            },
            "popular_times": None,
            "popular_real_time": None,
            "url": None,
        }
        is_redirect = True
        try:
            self.data[0][1][0][14][245][0]

        except:
            is_redirect = False
        if (
            jmespath.search("@[8] == @[14][0]", self.data)
            and isinstance("@[8]", str)
            and isinstance("@[14][7]", list)
        ):
            is_redirect = False
            self.data = self.data[14]

        if is_redirect:
            print("is direct")
            res = jmespath.search(
                """
                {
                    name: @[0][1][0][14][11],
                    item_id: @[0][1][0][14][10],
                    place_id: @[0][1][0][9],
                    address: @[0][1][0][14][18],
                    search_path: @[0][1][0][14][89]
                    coordinate: [
                        @[0][1][0][14][9][2], @[0][1][0][14][9][3]
                    ],
                    region: @[0][1][0][14][31]
                }
                """,
                self.data,
            )
            mapping["detail"]["address_list"] = self.data[0][1][0][14][245][0]

            for k, v in res.items():
                mapping[k] = v
            mapping["url"] = "https://www.google.com/maps/place/{}/@{},{}/".format(
                quote_plus(mapping["name"]),
                round(mapping["coordinate"][0], 7),
                round(mapping["coordinate"][1], 7),
            )
            return mapping
        else:
            res = jmespath.search(
                """
                {
                    name: @[11],
                    item_id: @[10],
                    place_id: @[227][0][4],
                    search_path: @[89],
                    address: @[18],
                    coordinate: [
                        @[9][2], @[9][3]
                    ],
                    region: @[30]
                }
                """,
                self.data,
            )
            try:
                mapping["detail"]["address_list"] = self.data[245][0]
            except:
                pass
            for k, v in res.items():
                mapping[k] = v
            mapping["url"] = "https://www.google.com/maps/place/{}/@{},{}/".format(
                quote_plus(mapping["name"]),
                round(mapping["coordinate"][0], 7),
                round(mapping["coordinate"][1], 7),
            )
            return mapping

    async def extract(self):
        return await self.base()


# if __name__ == "__main__":
#     with open("temp/region.json", "r") as f:

#         print(ExtractRegionResponse(json.load(f)).extract())
