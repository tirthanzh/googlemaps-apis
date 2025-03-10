from httpx import AsyncClient, Response, Timeout
import re
from bs4 import BeautifulSoup
from datetime import datetime
from math import radians, sin, cos, sqrt, atan2


class BaseClass:
    clientConf = {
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
    }

    def init(self):
        self.req = AsyncClient(**self.clientConf)

    async def close(self):
        await self.req.aclose()

    async def getSoup(self, inp: str | Response | bytes):
        if isinstance(inp, str) and inp.startswith("http"):
            inp = await (await self.req.get(inp)).aread()
        return BeautifulSoup(inp, "html.parser")

    def normalizeS3Path(self, sub_paths: list[str] = [], root_s3: str = None):
        for i, path in enumerate(sub_paths):
            path = re.sub(r"[:/\"']|(\.\.)", "", path.lower())
            sub_paths[i] = re.sub(r"\s", "_", path)
        return f'{root_s3 if root_s3 else self.root_s3}{"/".join(sub_paths)}'

    @staticmethod
    def parseISODate(str, dateObj=False):
        # 2023-10-24T07:49:09.000Z
        try:
            date = datetime.fromisoformat(str).astimezone()
            if dateObj:
                return dateObj
            return date.strftime("%Y-%m-%d %H:%M:%S")
        except:
            return None

    def comparePb(self, pb: str, pb2: str):
        pb = pb.split("!")
        pb2 = pb2.split("!")
        for i, v in enumerate(pb):
            try:
                if v != pb2[i]:
                    print("index:", i)
                    print(v)
                    print(pb2[i])
            except:
                print("index:", i)
                print(v)
                print(None)

    # ini method yang digunakan firstGetListentityPhotos
    @staticmethod
    def extract_requirement_from_page(html: str):
        data = html.split("function(){var kEI='", 2)[-1].split("</script>")[0]
        result = {
            "_3": "1s" + re.search(r'"0x[^:]+:0x[^\\]+', data).group()[1:],
            "_5": "11s" + re.search(r'/g/[^"]+', data).group(),
            "_58": "1s" + data.split("';", 2)[0],
        }
        return result

    @staticmethod
    def setModifedPb(source_pb: str, sets: dict[int, str]):
        splited = source_pb.split("!")
        for i in sets:
            splited[i] = sets[i]

        return "!".join(splited)

    @staticmethod
    def convertTimeRange(time_list):
        start_hour, start_minute, end_hour, end_minute = time_list
        return f"{start_hour:02}.{start_minute:02}-{end_hour:02}.{end_minute:02}"

    @staticmethod
    def haversine_distance(lat1, lon1, lat2, lon2):
        R = 6371  # Radius bumi dalam kilometer
        d_lat = radians(lat2 - lat1)
        d_lon = radians(lon2 - lon1)
        lat1 = radians(lat1)
        lat2 = radians(lat2)

        a = sin(d_lat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(d_lon / 2) ** 2
        c = 2 * atan2(sqrt(a), sqrt(1 - a))
        return R * c  # Hasil dalam kilometer

    @staticmethod
    def sort_by_distance(items, target_lat, target_lon):
        return sorted(
            items,
            key=lambda item: BaseClass.haversine_distance(
                item["coordinate"][0], item["coordinate"][1], target_lat, target_lon
            ),
        )
