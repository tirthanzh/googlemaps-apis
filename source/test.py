from dotenv import load_dotenv
load_dotenv()
from .lib.reviews import Reviews


async def main():

    review = Reviews()
    review.init()
    
    print(await review.get_first_reviews("https://www.google.com/maps/place/Toko+Kopi+TUKU+-+SPBU+bp+Bintaro+Emerald/data=!4m7!3m6!1s0x2e69fb901973af61%3A0x5f705ee561f0b3ba!8m2!3d-6.2739779!4d106.7015509!16s%2Fg%2F11fjyx3f3l!19sChIJYa9zGZD7aS4RurPwYeVecF8?authuser=0&hl=id&rclk=1"))
    

if __name__ == "__main__":
    from asyncio import run

    run(main())
