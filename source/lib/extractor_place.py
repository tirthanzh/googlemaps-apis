import jmespath
import json


class ExtractorPlace:
    def __init__(self, data: list):
        self.data = data
        with open("temp/raw.json", "w") as f:
            f.write(json.dumps(data))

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
        return {"scheduler": result}

    def getDetail(self):
        result = {}
        try:
            keys = {
                206434: "website",
                206433: "phone",
                206430: "category",
                206432: "open_hours",
            }
            for item in self.data[96][10][1][0]:
                try:
                    key = keys[item[3]]
                    if key:
                        result[key] = item[2][1]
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
        result = None
        try:
            result = {
                "check_in": self.data[196][1][0][1][0].split(": ")[-1].strip(),
                "check_out": self.data[196][1][0][10][0][0].split(": ")[-1].strip(),
            }
        except:
            pass
        return {"hotel_check_in_out": result}

    def extract(self):
        return {
            **self.base(),
            **self.getScheduler(),
            **self.getDetail(),
            **self.getTags(),
            **self.getDescription(),
            **self.getHotelCheckInOut(),
        }
