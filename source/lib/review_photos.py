from .baseclass import BaseClass, re
from json import loads
from datetime import date
from fastapi.responses import JSONResponse


class ReviewPhotos(BaseClass):
    async def nexterGetListentityPhotos(
        self,
        first_pb: str,
        categoryId: str | None = None,
        nextCursor: str | None = None,
    ):
        pb = first_pb.split("!")
        if categoryId:
            pb[63] = categoryId
        if nextCursor:
            for i in [6, 10]:
                pb[i] = f"{pb[i][:-1]}{int(pb[i][-1]) + 1}"
            pb = pb[:12] + [nextCursor] + pb[12:]
        pb = "!".join(pb)
        try:
            return await self.extractResponseListentityPhotos(pb)
        except:
            pb = first_pb.split("!")
            if categoryId:
                pb[63] = categoryId
            try:
                return await self.extractResponseListentityPhotos(pb)
            except:
                return JSONResponse({"message": "Category not found"}, status_code=404)

    # payload query pb untuk pertama kali harus mengganti untuk index 3, 5 dan 58
    async def firstGetListentityPhotos(self, page_url: str):
        res = await self.req.get(page_url)
        html = (await res.aread()).decode()
        requirement = self.extract_requirement_from_page(html)
        pb = "!1e2!3m3!1s0x2e69f37ee1d57dcf:0x1a167da913d99c6b!9e0!11s/g/11hhrhh8g4!5m50!2m2!1i203!2i100!3m2!2i20!5b1!7m42!1m3!1e1!2b0!3e3!1m3!1e2!2b1!3e2!1m3!1e2!2b0!3e3!1m3!1e8!2b0!3e3!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e9!2b1!3e2!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e10!2b0!3e4!2b1!4b1!9b0!6m3!1szWgBZ9K-OdKgnesPnfXj4AI!7e81!15i16698!16m4!1m1!1BCgIgAQ!2b1!4e1".split(
            "!"
        )
        for k in requirement:
            index = int(k[1:])
            pb[index] = requirement[k]
        pb = "!".join(pb)
        result = await self.extractResponseListentityPhotos(pb)
        return (result, pb)

    async def extractResponseListentityPhotos(self, pb: str):
        requres = await self.req.get(
            f"https://www.google.com/maps/rpc/photo/listentityphotos?authuser=0&hl=id&gl=id&pb={pb}",
        )
        print(requres.status_code)
        data = loads((await requres.aread()).decode()[5:])

        def getVideo(row):
            try:
                return row[26][1][1][3]
            except:
                return None

        result = {
            "category_ids": (
                category_ids := {
                    row[2]: f"1B{row[0].replace('=', '')}" for row in data[12][0]
                }
            ),
            "result": {
                "id": (id := f"1B{data[13][0].replace('=', '')}"),
                "category": next(
                    (name for name in category_ids if id == category_ids[name]),
                    None,
                ),
                "photos/videos": [],
            },
            "next_cursor": f"3s{data[5]}",
        }
        for row in data[0]:
            try:
                if row[6][0].startswith("https://streetviewpixels"):
                    w = 768
                    h = 768
                    url = f"{row[6][0].split('&w=')[0]}&w={w}&h={h}"
                else:
                    w = row[6][2][0]
                    h = row[6][2][1]
                    url = f'{row[6][0].split("=")[0]}=w{w}-h{h}'
                result["result"]["photos/videos"].append(
                    {
                        "dimensions": {
                            "width": w,
                            "height": h,
                        },
                        "source_image": url,
                        "source_video": getVideo(row),
                        "date": date(*row[21][6][8][:-1]).strftime("%Y-%m-%d"),
                        "coordinate": row[8][0][1:],
                    }
                )
            except:
                pass
        if len(result["result"]["photos/videos"]) < 20:
            result["next_cursor"] = None
        return result
