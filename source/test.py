from .lib.reviews import Reviews


async def main():
    reviews = Reviews()
    reviews.init()

    resfirst = await reviews.get_first_reviews(
        "https://www.google.com/maps/place/Kopi+Kenangan+-+Ruko+Pondok+Betung/data=!4m7!3m6!1s0x2e69f1266bb3bd95:0x3dfe4a6d185b88e0!8m2!3d-6.2600585!4d106.7492715!16s%2Fg%2F11ybxxg232!19sChIJlb2zaybxaS4R4IhbGG1K_j0?authuser=0&hl=id&rclk=1"
    )

    restwo = await reviews.get_next_reviews(resfirst["next_cursor"])

    print(resfirst, "\n\n---\n\n", restwo)
    await reviews.close()


from asyncio import run

run(main())
