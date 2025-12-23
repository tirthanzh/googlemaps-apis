from . import GooglemapsAPIs
from urllib.parse import quote_plus
from random import randint
from srsly import write_json, read_json
from datetime import datetime
from zoneinfo import ZoneInfo

tz = ZoneInfo("Asia/Jakarta")

async def test_search_place(api: GooglemapsAPIs):
    keywords = [
        "restaurant",
        "cafe",
        "museum",
        "library",
        "hospital",
        "park",
        "theater",
        "shopping mall",
        "gym",
        "pharmacy",
        "bank",
        "hotel",
        "airport",
        "train station",
        "bus station",
        "zoo",
        "aquarium",
        "amusement park",
        "stadium",
        "university",
        "church",
        "kopi kenangan",
        "kopi tuku",
        "starbucks",
        "mcdonald's",
        "burger king",
        "pizza hut",
        "subway",
        "kfc",
        "indomaret",
        "alfamart",
        "circle k",
        "7-eleven",
    ]

    total = 0
    activate = True

    while activate:
        for keyword in keywords:
            try:
                results = await api.searchFetchWithCursor({
                    "replace": {
                        "q": quote_plus(keyword),
                        "pb": f"!1s{quote_plus(keyword)}!7i20!10b1!12m48!1m5!18b1!30b1!31m1!1b1!34e1!2m4!5m1!6e2!20e3!39b1!6m20!49b1!63m0!66b1!74i150000!85b1!91b1!114b1!149b1!206b1!212b1!213b1!223b1!227b1!232b1!233b1!244b1!246b1!250b1!253b1!263b1!10b1!12b1!13b1!14b1!16b1!17m1!3e1!20m4!5e2!6b1!8b1!14b1!46m1!1b0!96b1!99b1!19m4!2m3!1i360!2i120!4i8!20m57!2m2!1i203!2i100!3m2!2i4!5b1!6m6!1m2!1i86!2i86!1m2!1i408!2i240!7m33!1m3!1e1!2b0!3e3!1m3!1e2!2b1!3e2!1m3!1e2!2b0!3e3!1m3!1e8!2b0!3e3!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e10!2b0!3e4!1m3!1e9!2b1!3e2!2b1!9b0!15m8!1m7!1m2!1m1!1e2!2m2!1i195!2i195!3i20!22m5!1saPE3abCgGd3gseMP08-_cQ!7e81!14m1!3saPE3abCgGd3gseMP08-_cQ!15i9937!24m107!1m28!13m9!2b1!3b1!4b1!6i1!8b1!9b1!14b1!20b1!25b1!18m17!3b1!4b1!5b1!6b1!13b1!14b1!17b1!21b1!22b1!27m1!1b0!28b0!32b1!33m1!1b1!34b1!36e2!10m1!8e3!11m1!3e1!14m1!3b0!17b1!20m2!1e3!1e6!24b1!25b1!26b1!27b1!29b1!30m1!2b1!36b1!37b1!39m3!2m2!2i1!3i1!43b1!52b1!54m1!1b1!55b1!56m1!1b1!61m2!1m1!1e1!65m5!3m4!1m3!1m2!1i224!2i298!72m22!1m8!2b1!5b1!7b1!12m4!1b1!2b1!4m1!1e1!4b1!8m10!1m6!4m1!1e1!4m1!1e3!4m1!1e4!3sother_user_google_review_posts__and__hotel_and_vr_partner_review_posts!6m1!1e1!9b1!89b1!98m3!1b1!2b1!3b1!103b1!113b1!114m3!1b1!2m1!1b1!117b1!122m1!1b1!126b1!127b1!26m4!2m3!1i80!2i92!4i8!30m28!1m6!1m2!1i0!2i0!2m2!1i530!2i768!1m6!1m2!1i974!2i0!2m2!1i1024!2i768!1m6!1m2!1i0!2i0!2m2!1i1024!2i20!1m6!1m2!1i0!2i748!2m2!1i1024!2i768!34m19!2b1!3b1!4b1!6b1!8m6!1b1!3b1!4b1!5b1!6b1!7b1!9b1!12b1!14b1!20b1!23b1!25b1!26b1!31b1!37m1!1e81!42b1!49m10!3b1!6m2!1b1!2b1!7m2!1e3!2b1!8b1!9b1!10e2!50m3!2e2!3m1!3b1!61b1!67m5!7b1!10b1!14b1!15m1!1b0!69i760"
                    },
                    "type": 2
                })
                if "error" in results:
                    print(f"Error for keyword {keyword}: {results}")    
                    state = read_json("stresstest_state.json")
                    state["test_search_place"] = {
                        "total_results": total,
                        "last_keyword": keyword,
                        "last_results": results,
                    }

                    write_json("stresstest_state.json", state)
                    activate = False
                    break
                total += results["size"]
                print(f"Keyword: {keyword}, Results: {results["size"]}, Total so far: {total}")
            except Exception as e:
                print(f"Exception for keyword {keyword}: {e}")
                state = read_json("stresstest_state.json")
                state["test_search_place"] = {
                    "total_results": total,
                    "last_keyword": keyword,
                    "last_results": str(e),
                }

                write_json("stresstest_state.json", state)
                activate = False
                break


async def test_address_by_coordinate(api: GooglemapsAPIs):
    coordinates = [
        (-6.1944, 106.8294),  # Menteng
        (-6.2439, 106.8006),  # Kebayoran Baru
        (-6.1489, 106.7352),  # Cengkareng
        (-6.1586, 106.9050),  # Kelapa Gading
        (-6.2263, 106.8583),  # Tebet
        (-6.3114, 106.8203),  # Depok
        (-6.5971, 106.8060),  # Bogor Tengah
        (-6.9147, 107.6098),  # Bandung Wetan
        (-6.8820, 107.6191),  # Coblong
        (-6.9271, 107.6205),  # Lengkong

        (-7.2575, 112.7521),  # Genteng Surabaya
        (-7.3024, 112.7390),  # Wonokromo
        (-7.2676, 112.7312),  # Tegalsari
        (-7.3295, 112.7872),  # Rungkut
        (-7.2504, 112.7688),  # Gubeng

        (-7.7956, 110.3695),  # Gondokusuman
        (-7.7600, 110.4083),  # Depok Sleman
        (-7.7281, 110.4036),  # Ngaglik
        (-7.8014, 110.3644),  # Mantrijeron
        (-7.7833, 110.5117),  # Prambanan

        (-8.7237, 115.1750),  # Kuta
        (-8.6936, 115.2230),  # Denpasar Selatan
        (-8.6705, 115.2126),  # Denpasar Barat
        (-8.4095, 115.1889),  # Ubud
        (-8.5400, 115.3250),  # Gianyar

        (3.5852, 98.6715),    # Medan Baru
        (3.5766, 98.6834),    # Medan Kota
        (3.5952, 98.6722),    # Medan Petisah
        (3.5577, 98.7003),    # Medan Tembung
        (3.6121, 98.6900),    # Medan Sunggal

        (-2.9909, 104.7458),  # Ilir Barat I
        (-2.9761, 104.7754),  # Ilir Timur I
        (-5.1477, 119.4327),  # Panakkukang
        (-5.1356, 119.4124),  # Makassar
        (-0.0447, 109.3369),  # Pontianak Selatan
        (-0.0263, 109.3425),  # Pontianak Kota
        (-1.2654, 116.8312),  # Balikpapan Selatan
        (-1.2379, 116.8529),  # Balikpapan Kota
        (-5.3971, 105.2668)   # Tanjungkarang Pusat
    ]

    activate = True
    total = 0

    while activate:
        for lat, lng in coordinates:
            print(lat, lng)
            lat += float("0.000{}".format(randint(1000, 9999)))
            lng += float("0.000{}".format(randint(1000, 9999)))
            address = {
                "address": None
            }
            try:
                address = await api.getAddressByCoordinate(lat, lng)
                print(f"Coordinate: ({lat}, {lng}), Address: {address["address"]}")
                total += 1
            except Exception as e:
                print(f"Error for coordinate ({lat}, {lng}): {e}")
                state = {}
                try:
                    state = read_json("stresstest_state.json")
                except: pass
                state["test_address_by_coordinate"] = {
                    "total_results": total,
                    "last_results": address,
                }
                activate = False
                write_json("stresstest_state.json", state)
                break

async def main():
    googlemaps = GooglemapsAPIs()
    googlemaps.init()

    write_json("stresstest_state.json", {
        "start_time": datetime.now(tz).isoformat()
    })    

    from asyncio import gather
    try:
        await gather(test_address_by_coordinate(googlemaps), test_search_place(googlemaps))
    except Exception as e:
        print(f"Stresstest terminated with exception: {e}")


    write_json("stresstest_state.json", read_json("stresstest_state.json") | {
        "end_time": datetime.now(tz).isoformat()
    })

if __name__ == "__main__":
    from asyncio import run

    run(main())