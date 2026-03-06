from dotenv import load_dotenv
load_dotenv()
from .lib.direction import Direction
from jmespath import compile
from srsly import read_json

# DIRECTION_SUMARY_JMESPATH = compile("""
# {

# }
# """)


async def main():

    direction = Direction()
    direction.init()
    
    direction.comparePb(
        "!1m5!3m2!3d-6.2724309!4d106.7126859!6e2!19sGhIJ7K03IPgWGcARgDRSpZytWkA!1m4!3m2!3d-6.150768265449775!4d106.60890672918812!6e2!3m12!1m3!1d27926.072951212096!2d106.60226755360256!3d-6.168958607427765!2m3!1f0!2f0!3f0!3m2!1i1057!2i948!4f13.1!6m51!1m5!18b1!30b1!31m1!1b1!34e1!2m4!5m1!6e2!20e3!39b1!6m23!49b1!66b1!74i150000!85b1!91b1!114b1!149b1!206b1!209b1!212b1!216b1!222b1!223b1!232b1!234b1!235b1!244b1!246b1!250b1!253b1!258b1!260b1!266b1!10b1!12b1!13b1!14b1!16b1!17m1!3e1!20m4!5e2!6b1!8b1!14b1!46m1!1b0!96b1!99b1!15m4!1ssgupadLEHaaP4-EP7fWK2QU!4m1!2i8145!7e81!20m28!1m6!1m2!1i0!2i0!2m2!1i530!2i948!1m6!1m2!1i1007!2i0!2m2!1i1057!2i948!1m6!1m2!1i0!2i0!2m2!1i1057!2i20!1m6!1m2!1i0!2i928!2m2!1i1057!2i948!27b1!28m0!40i769!47m2!8b1!10e2!50s",
        "!1m5!3m2!3d-6.2451756!4d106.7085573!6e2!19sGhIJ1Bv_Tw_7GMAR5bW3AFmtWkA!1m4!3m2!3d-6.290095370398897!4d106.67688575017107!6e2!3m12!1m3!1d19581.395608080093!2d106.67697158085937!3d-6.283142234675279!2m3!1f0!2f0!3f0!3m2!1i940!2i948!4f13.1!6m50!1m5!18b1!30b1!31m1!1b1!34e1!2m4!5m1!6e2!20e3!39b1!6m22!49b1!66b1!74i150000!85b1!91b1!114b1!149b1!206b1!209b1!212b1!216b1!222b1!223b1!232b1!234b1!244b1!246b1!250b1!253b1!258b1!260b1!266b1!10b1!12b1!13b1!14b1!16b1!17m1!3e1!20m4!5e2!6b1!8b1!14b1!46m1!1b0!96b1!99b1!15m4!1shjCpaZnhItngseMP4IHK8QM!4m1!2i8145!7e81!20m28!1m6!1m2!1i0!2i0!2m2!1i530!2i948!1m6!1m2!1i890!2i0!2m2!1i940!2i948!1m6!1m2!1i0!2i0!2m2!1i940!2i20!1m6!1m2!1i0!2i928!2m2!1i940!2i948!27b1!28m0!40i769!47m2!8b1!10e2!50s",
    )

    print(await direction.summary_direction(
        (-6.2764159,106.7455663), (-6.3460292,106.7803277)   
    ))

    # raw = read_json("temp/direction_raw.json")
    # print(DIRECTION_SUMARY_JMESPATH.search(raw))

    

if __name__ == "__main__":
    from asyncio import run

    run(main())
