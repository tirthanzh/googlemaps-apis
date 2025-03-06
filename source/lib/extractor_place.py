import jmespath
import json


class ExtractorPlace:
    def __init__(self, data: list):
        self.data = data
        with open("temp/raw.json", "w") as f:
            f.write(json.dumps(self.data))

    def base(self):
        return jmespath.search(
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
            "status": "closed" if isinstance(self.data[88][0], str) else "open",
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

    def getHotelDetail(self):
        result = {
            **self.getHotelCheckInOut()["hotel_check_in_out"],
            "prices_option": None,
            "about": None,
            "facility": None,
            "location_summary": None,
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
                result["about"] = " ".join(self.data[32][2][7][0])
                result["facility"] = [p[2] for p in self.data[64][2]]
                result["location_summary"] = {
                    _key: _value[0]
                    for _key, _value in zip(_ringkasanLokasi, self.data[161][3])
                }
            except:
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
        daymap = {
            7: "Minggu",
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
            # "schedule_oprational": schedule_oprational
        }

    def extract(self):
        return {
            **self.base(),
            **self.getScheduler(),
            **self.getDetail(),
            **self.getTags(),
            **self.getDescription(),
            **self.getHotelDetail(),
            **self.getRestaurantDetail(),
            **self.getPopularTimes(),
        }
