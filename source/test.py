from dotenv import load_dotenv
load_dotenv()
from .lib.places import Places, GmapsUrl


async def main():

    place = Places()
    place.init()
    
    place.comparePb(
        "!1m24!1s0x2e69fbb6427bbaa5:0xbb838e3f25ee09c1!3m12!1m3!1d39163.64452094197!2d106.70684064159448!3d-6.27179359150869!2m3!1f0!2f0!3f0!3m2!1i488!2i948!4f13.1!4m2!3d-6.2737045!4d106.68950629999999!15m6!1m5!1s0x2e69fbb6427bbaa5:0xbb838e3f25ee09c1!4s/g/11snpgzc4q!5sChIJpbp7Qrb7aS4RwQnuJT-Og7s!6s12330945567659919929!7s109120678156887053188!6scoffee shop !12m4!2m3!1i360!2i120!4i8!13m57!2m2!1i203!2i100!3m2!2i4!5b1!6m6!1m2!1i86!2i86!1m2!1i408!2i240!7m33!1m3!1e1!2b0!3e3!1m3!1e2!2b1!3e2!1m3!1e2!2b0!3e3!1m3!1e8!2b0!3e3!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e10!2b0!3e4!1m3!1e9!2b1!3e2!2b1!9b0!15m8!1m7!1m2!1m1!1e2!2m2!1i195!2i195!3i20!14m2!1s3WqVaY2_LOv3seMPz-S2kQg!7e81!15m111!1m32!4e2!13m9!2b1!3b1!4b1!6i1!8b1!9b1!14b1!20b1!25b1!18m20!3b1!4b1!5b1!6b1!9b1!13b1!14b1!17b1!20b1!21b1!22b1!27m1!1b0!28b0!30b1!32b1!33m1!1b1!34b1!36e2!10m1!8e3!11m1!3e1!14m1!3b0!17b1!20m2!1e3!1e6!24b1!25b1!26b1!27b1!29b1!30m1!2b1!36b1!37b1!39m3!2m2!2i1!3i1!43b1!52b1!54m1!1b1!55b1!56m1!1b1!61m2!1m1!1e1!65m5!3m4!1m3!1m2!1i224!2i298!72m22!1m8!2b1!5b1!7b1!12m4!1b1!2b1!4m1!1e1!4b1!8m10!1m6!4m1!1e1!4m1!1e3!4m1!1e4!3sother_user_google_review_posts__and__hotel_and_vr_partner_review_posts!6m1!1e1!9b1!89b1!98m3!1b1!2b1!3b1!103b1!113b1!114m3!1b1!2m1!1b1!117b1!122m1!1b1!126b1!127b1!21m0!22m2!1e81!8e4!29m0!30m6!3b1!6m1!2b1!7m1!2b1!9b1!34m5!7b1!10b1!14b1!15m1!1b0!37i767!38sCgtjb2ZmZWUgc2hvcFoNIgtjb2ZmZWUgc2hvcJIBBGNhZmWaASNDaFpEU1VoTk1HOW5TMFZKUTBGblRVTlphRXBmT1ZkUkVBReABAPoBBAgAEEc!39sDistrict 9 Coffee & Space!41b1",
        "!1m24!1s0x2e69fbc427e3767b:0x1f42acba2ea1c621!3m12!1m3!1d39163.64452094197!2d106.70684064159448!3d-6.27179359150869!2m3!1f0!2f0!3f0!3m2!1i488!2i948!4f13.1!4m2!3d-6.2735118!4d106.68845879999999!15m6!1m5!1s0x2e69fbc427e3767b:0x1f42acba2ea1c621!4s/g/11g2xccnj0!5sChIJe3bjJ8T7aS4RIcahLrqsQh8!6s3584151371534557563!7s117577965181037449352!6scoffee shop !12m4!2m3!1i360!2i120!4i8!13m57!2m2!1i203!2i100!3m2!2i4!5b1!6m6!1m2!1i86!2i86!1m2!1i408!2i240!7m33!1m3!1e1!2b0!3e3!1m3!1e2!2b1!3e2!1m3!1e2!2b0!3e3!1m3!1e8!2b0!3e3!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e10!2b0!3e4!1m3!1e9!2b1!3e2!2b1!9b0!15m8!1m7!1m2!1m1!1e2!2m2!1i195!2i195!3i20!14m2!1s3WqVaY2_LOv3seMPz-S2kQg!7e81!15m111!1m32!4e2!13m9!2b1!3b1!4b1!6i1!8b1!9b1!14b1!20b1!25b1!18m20!3b1!4b1!5b1!6b1!9b1!13b1!14b1!17b1!20b1!21b1!22b1!27m1!1b0!28b0!30b1!32b1!33m1!1b1!34b1!36e2!10m1!8e3!11m1!3e1!14m1!3b0!17b1!20m2!1e3!1e6!24b1!25b1!26b1!27b1!29b1!30m1!2b1!36b1!37b1!39m3!2m2!2i1!3i1!43b1!52b1!54m1!1b1!55b1!56m1!1b1!61m2!1m1!1e1!65m5!3m4!1m3!1m2!1i224!2i298!72m22!1m8!2b1!5b1!7b1!12m4!1b1!2b1!4m1!1e1!4b1!8m10!1m6!4m1!1e1!4m1!1e3!4m1!1e4!3sother_user_google_review_posts__and__hotel_and_vr_partner_review_posts!6m1!1e1!9b1!89b1!98m3!1b1!2b1!3b1!103b1!113b1!114m3!1b1!2m1!1b1!117b1!122m1!1b1!126b1!127b1!21m0!22m2!1e81!8e4!29m0!30m6!3b1!6m1!2b1!7m1!2b1!9b1!34m5!7b1!10b1!14b1!15m1!1b0!37i767!38sCgtjb2ZmZWUgc2hvcFoNIgtjb2ZmZWUgc2hvcJIBC2NvZmZlZV9zaG9wmgFEQ2k5RFFVbFJRVU52WkVOb2RIbGpSamx2VDJ4V1VGcElSbWxUUmxZeFkxaGpNMkZVWkdsaU1scEpUakpHZVdSclJSQULgAQD6AQQIABA4!39sKedai 123 Bintaro!41b1",
    )

    



    url_real = "https://www.google.com/maps/place/Kedai+123+Bintaro/@-6.2717936,106.6893312,14z/data=!4m10!1m2!2m1!1scoffee+shop+!3m6!1s0x2e69fbc427e3767b:0x1f42acba2ea1c621!8m2!3d-6.2735118!4d106.6884588!15sCgtjb2ZmZWUgc2hvcFoNIgtjb2ZmZWUgc2hvcJIBC2NvZmZlZV9zaG9wmgFEQ2k5RFFVbFJRVU52WkVOb2RIbGpSamx2VDJ4V1VGcElSbWxUUmxZeFkxaGpNMkZVWkdsaU1scEpUakpHZVdSclJSQULgAQD6AQQIABA4!16s%2Fg%2F11g2xccnj0?entry=ttu&g_ep=EgoyMDI2MDIxMS4wIKXMDSoASAFQAw%3D%3D"
    # second_url = "https://www.google.com/maps/place/District+9+Coffee+%26+Space/@-6.2717928,106.6893312,14z/data=!4m10!1m2!2m1!1scoffee+shop+!3m6!1s0x2e69fbb6427bbaa5:0xbb838e3f25ee09c1!8m2!3d-6.2737045!4d106.6895063!15sCgtjb2ZmZWUgc2hvcFoNIgtjb2ZmZWUgc2hvcJIBBGNhZmWaASNDaFpEU1VoTk1HOW5TMFZKUTBGblRVTlphRXBmT1ZkUkVBReABAPoBBAgAEEc!16s%2Fg%2F11snpgzc4q?entry=ttu&g_ep=EgoyMDI2MDIxMS4wIKXMDSoASAFQAw%3D%3D"
    print("\n\n===\n\n")
    gmaps_url = GmapsUrl.from_url(url_real)
    print(gmaps_url)

    print(await place.detailPlace(gmaps_url))


if __name__ == "__main__":
    from asyncio import run

    run(main())
