from source.lib.review_photos import ReviewPhotos
from source.lib.search_place import SearchPlace
from json import dumps


class GooglemapsAPIs(ReviewPhotos, SearchPlace):
    def __init__(self) -> None:
        super().__init__()

    pbs = {}

    async def getListentityPhotos(
        self, url: str, categoryId: str | None = None, nextCursor: str | None = None
    ):
        url = url.strip()
        result, pb = await self.firstGetListentityPhotos(url)
        if not categoryId and not nextCursor:
            return result
        return await self.nexterGetListentityPhotos(pb, categoryId, nextCursor)
