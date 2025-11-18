from httpx import AsyncClient, Timeout
import jmespath
import json
from bs4 import BeautifulSoup
from .extractor_exception import NotFoundError

proxy = "http://81fb307f0467ebbbdc78:9db6327785d5c441@gw.dataimpulse.com:823"
extractor_req = AsyncClient(
    **{
        "headers": {
            "priority": "u=1, i",
            "referer": "https://www.google.com/",
            "sec-ch-ua": '"Google Chrome";v="129", "Not=A?Brand";v="8", "Chromium";v="129"',
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": '"Linux"',
            "sec-fetch-dest": "empty",
            "sec-fetch-mode": "cors",
            "sec-fetch-site": "same-origin",
            "user-agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36",
            "x-goog-ext-353267353-jspb": "[null,null,null,147535]",
            "x-maps-diversion-context-bin": "CAE=",
        },
        "timeout": Timeout(10.0, connect=30.0, read=60.0, write=60.0),
    },
    proxies={
        "http://": proxy,
        "https://": proxy,
    },
)


class ExtractorPlace:
    def __init__(self, data: list, use_web_result=False):
        self.data = data
        self.use_web_result = use_web_result

    def base(self):
        r = jmespath.search(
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
            self.data,
        )
        try:
            r["url_v2"] = "https://www.google.com/maps/preview/place/data=!4m2!3m1!1s{}".format(r['item_id'])
        except:
            raise NotFoundError()
        return r

    def getScheduler(self):
        result = None
        try:
            result = [
                jmespath.search(
                    """
                        {
                            day: @[0],
                            schedule: @[3][0][0]
                        }
                        """,
                    item,
                )
                for item in self.data[203][0]
            ]
        except:
            pass
        return {
            "scheduler": result,
            "status": "closed" if isinstance(jmespath.search("@[88][0]", self.data), str) else "open",
        }

    def getDetail(self):
        try:
            type = self.data[88][1].split(".")[-1]
        except:
            type = None
        result = {
            "category": None,
            "website": None,
            "phone": None,
            "open_hours": None,
            "type": type,
        }
        try:
            keys = {
                206434: "website",
                206430: "category",
                206433: "phone",
                206432: "open_hours",
            }
            for item in self.data[96][10][1][0]:
                try:
                    key = keys[item[3]]
                    if key:
                        result[key] = item[2][1]
                    if "Tambah " in item[2][1]:
                        result[key] = None
                except:
                    pass

        except:
            pass
        return {"detail": result}

    def getTags(self):
        result = None
        try:
            result = [tag[0] for tag in self.data[186][2]]
        except:
            pass
        return {"tags": result}

    def getDescription(self):
        result = None
        try:
            result = self.data[154][0][0]
        except:
            pass
        return {"description": result}

    def getHotelCheckInOut(self):
        result = {
            "check_in": None,
            "check_out": None,
        }
        try:
            result = {
                "check_in": self.data[196][1][0][1][0].split(": ")[-1].strip(),
                "check_out": self.data[196][1][0][10][0][0].split(": ")[-1].strip(),
            }
        except:
            pass
        return {"hotel_check_in_out": result}

    async def getWebResults(self):
        result = list()
        response = await extractor_req.get(self.data[174][0])

        html = BeautifulSoup(await response.aread(), "html.parser")
        try:
            result = [
                {
                    "name": item.select_one('div[role="heading"]').text,
                    "desc": item.select_one("g-card-section div.r1JIJb").text,
                }
                for item in html.select('div[role="button"]')
            ]
        except:
            pass
        return {"web_results": result}

    def getHotelDetail(self):
        result = {
            **self.getHotelCheckInOut()["hotel_check_in_out"],
            "prices_option": None,
            "about": None,
            "facility": None,
            "location_summary": None,
            "similar_hotels_nearby": None,
            "in_this_place": None,
        }
        _ringkasanLokasi = [
            "Bagus untuk dikunjungi",
            "Jarak ke rekomendasi aktivitas",
            "Jarak ke transportasi umum",
            "Akses ke bandara",
        ]
        try:
            prices = []
            for item in self.data[35][44]:
                try:
                    prices.append(
                        {"domain": item[0], "price": item[1], "url": item[5][0]}
                    )
                except:
                    pass
            result["prices_option"] = prices
            try:
                result["about"] = " ".join(jmespath.search("[32][2][7][0]", self.data))
                result["facility"] = [
                    p[2] for p in jmespath.search("[64][2]", self.data) or []
                ]
                result["location_summary"] = {
                    _key: _value[0]
                    for _key, _value in zip(
                        _ringkasanLokasi, jmespath.search("[161][3]", self.data) or []
                    )
                }
                result["similar_hotels_nearby"] = [
                    {
                        "name": jmespath.search("[0][4]", item),
                        "price": jmespath.search("[3]", item),
                        "distance": jmespath.search("[2]", item),
                        "note": jmespath.search("[1]", item),
                        "average_rating": jmespath.search("[0][7]", item),
                        "rating_count": jmespath.search("[0][8]", item),
                    }
                    for item in jmespath.search("[35][29][0]", self.data) or []
                ]
                result["in_this_place"] = [
                    {
                        "name": jmespath.search("[1][1]", item),
                        "average_rating": jmespath.search("[1][4][0]", item),
                        "rating_count": jmespath.search("[1][4][2]", item),
                        "address": jmespath.search("[1][9][0][0][1][0][0]", item),
                        "type": jmespath.search("[1][5][0][0]", item),
                    }
                    for _item in jmespath.search("[204][0]", self.data) or []
                ]
            except Exception as e:
                pass
        except:
            pass
        return {"hotel_detail": result}

    def getRestaurantDetail(self):
        result = {"reservation": None, "order_online": None, "price_reports": None}
        try:
            keys = {
                21631: "reservation",
                21634: "order_online",
            }
            for item in self.data[75][0]:
                try:
                    key = keys[item[4]]
                    if key:
                        result[key] = {
                            "domain": item[2][0][0][0],
                            "url": item[2][0][1][2][0],
                        }
                except:
                    pass
        except:
            pass
        try:
            prices = []
            total = 0
            for item in self.data[4][9][0]:
                total += item[1][0]
                prices.append({"price": item[0][1], "count": item[1][0]})
            for i, price in enumerate(prices):
                prices[i]["percent"] = f"{(price['count'] / total) * 100:.2f}%"
            result["price_reports"] = {
                "prices_ranges": prices,
                "total_count": total,
            }
        except:
            pass
        return {"restaurant_detail": result or None}

    def getPopularTimes(self):
        result = None
        real_time = None
        daymap = {
            7: "Minggu",
            1: "Senin",
            2: "Selasa",
            3: "Rabu",
            4: "Kamis",
            5: "Jumat",
            6: "Sabtu",
        }
        daymap_real_time = {
            0: "Minggu",
            1: "Senin",
            2: "Selasa",
            3: "Rabu",
            4: "Kamis",
            5: "Jumat",
            6: "Sabtu",
        }
        try:
            # ["[84]"][0][0][1][0][0]
            if self.data[84][0]:
                result = {}
                for day in self.data[84][0]:
                    result[daymap[day[0]]] = {}
                    for time in day[1]:
                        result[daymap[day[0]]][time[4]] = {
                            "summary": time[2],
                            "score": time[1],
                        }
                real_time = {
                    "day": daymap_real_time[self.data[84][1]],
                    "summary": self.data[84][6],
                    "score": self.data[84][7][1],
                    "time": self.data[84][7][0],
                }

        except:
            pass
        # schedule_oprational = None
        # try:
        #     res = []
        #     response_name = jmespath.search("[62][0]", self.data)
        #     if type(response_name) == str:
        #         response = jmespath.search("[62]", self.data)
        #         i = 0
        #         while True:
        #             name = jmespath.search(f"[1][0][2][{i}][1][0][0]", response)
        #             time = jmespath.search(
        #                 f"[1][0][2][{i}][1][0][3][0][0][0][2]", response
        #             )
        #             line = jmespath.search(f"[1][0][2][{i}][5][0][1][0]", response)
        #             if name:
        #                 res.append({"name": name, "time": time, "line": line})
        #                 i += 1
        #             else:
        #                 break
        #     if res:
        #         schedule_oprational = res
        # except:
        #     pass
        return {
            "popular_times": result,
            "popular_real_time": real_time,
            # "schedule_oprational": schedule_oprational
        }

    async def extract(self):
        return {
            **(self.base() or {}),
            **(self.getScheduler() or {}),
            **(self.getDetail() or {}),
            **(self.getTags() or {}),
            **(self.getDescription() or {}),
            **(self.getHotelDetail() or {}),
            **(self.getRestaurantDetail() or {}),
            **(self.getPopularTimes() or {}),
            **(await self.getWebResults() if self.use_web_result else {}),
        }
