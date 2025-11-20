from dotenv import load_dotenv
load_dotenv()

from source.route_warps import show_errors
from httpx import ProxyError

@show_errors
async def test():
    print("called")
    raise ProxyError("ini cuman test")


async def main():
    await test()


if __name__ == "__main__":
    from asyncio import run

    run(main())
