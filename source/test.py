from httpx import AsyncClient
import re
import json
from urllib.parse import unquote_plus

session = AsyncClient()


async def main():
    from .lib.suggestion import Suggestion

    suggestion = Suggestion()

    suggestion.init()

    res = await suggestion.fetch_suggestion("kopi", -6.2717952, 106.6910036, "")

    json.dump(res, open("temp/debug_suggestion.json", "w"))

    print(Suggestion.extract_suggestion(res))

if __name__ == "__main__":
    from asyncio import run

    run(main())
