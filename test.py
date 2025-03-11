import requests


proxy = "http://81fb307f0467ebbbdc78:9db6327785d5c441@gw.dataimpulse.com:823"
proxies = {
    "http": proxy,
    "https": proxy,
}


start = "Bandung%2C+Bandung+City%2C+West+Java"
end = "Malang%2C+Kota+Malang%2C+Jawa+Timur"

param = dict(
    tbm="map",
    authuser=0,
    hl="id",
    gl="id",
    pb=f"!4m12!1m3!1d64357.99049528731!2d107.74905430229902!3d-6.9511760433973775!2m3!1f0!2f0!3f0!3m2!1i1508!2i780!4f13.1!7i20!10b1!12m25!1m5!18b1!30b1!31m1!1b1!34e1!2m3!5m1!6e2!20e3!4b0!10b1!12b1!13b1!16b1!17m1!3e1!20m4!5e2!6b1!8b1!14b1!46m1!1b0!96b1!19m4!2m3!1i360!2i120!4i8!20m48!2m2!1i203!2i100!3m2!2i4!5b1!6m6!1m2!1i86!2i86!1m2!1i408!2i240!7m33!1m3!1e1!2b0!3e3!1m3!1e2!2b1!3e2!1m3!1e2!2b0!3e3!1m3!1e8!2b0!3e3!1m3!1e10!2b0!3e3!1m3!1e10!2b1!3e2!1m3!1e10!2b0!3e4!1m3!1e9!2b1!3e2!2b1!9b0!22m5!1s4s3PZ-j8Gb_useMP29mg8A4%3A157!2s1i%3A0%2Ct%3A150715%2Cp%3A4s3PZ-j8Gb_useMP29mg8A4%3A157!7e81!12e5!17s4s3PZ-j8Gb_useMP29mg8A4%3A162!24m109!1m33!13m9!2b1!3b1!4b1!6i1!8b1!9b1!14b1!20b1!25b1!18m21!3b1!4b1!5b1!6b1!9b1!12b1!13b1!14b1!17b1!20b1!21b1!22b1!25b1!27m1!1b0!28b0!32b1!33m1!1b1!34b0!36e1!19b0!10m1!8e3!11m1!3e1!14m1!3b0!17b1!20m2!1e3!1e6!24b1!25b1!26b1!29b1!30m1!2b1!36b1!39m3!2m2!2i1!3i1!43b1!52b1!54m1!1b1!55b1!56m1!1b1!65m5!3m4!1m3!1m2!1i224!2i298!71b1!72m22!1m8!2b1!5b1!7b1!12m4!1b1!2b1!4m1!1e1!4b1!8m10!1m6!4m1!1e1!4m1!1e3!4m1!1e4!3sother_user_google_reviews!6m1!1e1!9b1!89b1!98m3!1b1!2b1!3b1!103b1!113b1!114m3!1b1!2m1!1b1!117b1!122m1!1b1!125b0!126b1!127b1!26m4!2m3!1i80!2i92!4i8!30m28!1m6!1m2!1i0!2i0!2m2!1i530!2i780!1m6!1m2!1i1458!2i0!2m2!1i1508!2i780!1m6!1m2!1i0!2i0!2m2!1i1508!2i20!1m6!1m2!1i0!2i760!2m2!1i1508!2i780!34m18!2b1!3b1!4b1!6b1!8m6!1b1!3b1!4b1!5b1!6b1!7b1!9b1!12b1!14b1!20b1!23b1!25b1!26b1!37m1!1e81!42b1!44m98!3b0!4e2!6m95!1m2!1s{start}!12skXrg-_xfJUCyFejTkx9qFH9HUoI55mgu!1m2!1s{end}!12s5GNA-zFgIkOiTRpIRpSHePvCPQYiKNYt!4i0!6m45!1m6!8e3!18b1!30b1!31m1!1b1!34e1!2m3!5m1!6e2!20e3!4b1!6m15!49b1!63m0!66b1!74i150000!85b1!91b1!114b1!149b1!193b1!197sCA!197sFR!197sJP!197sNO!206b1!213b1!10b1!12b1!13b1!14b1!16b1!17m1!3e1!20m6!1e9!2e3!5e2!6b1!8b1!14b1!46m1!1b0!71f1000!8m2!1e0!7b1!20m28!1m6!1m2!1i0!2i0!2m2!1i530!2i780!1m6!1m2!1i1458!2i0!2m2!1i1508!2i780!1m6!1m2!1i0!2i0!2m2!1i1508!2i20!1m6!1m2!1i0!2i760!2m2!1i1508!2i780!21sSCNWxtsXG86PdRxICc2QdJbwuLCX8zc9n%2CAjVYDsRLpNb75mfn!23i1741672005!27b1!28m0!40i723!43m1!2e35!47m2!8b1!10e2!47m0!49m10!3b1!6m2!1b1!2b1!7m2!1e3!2b1!8b1!9b1!10e2!50m4!2e2!3m2!1b1!3b1!67m3!7b1!10b1!14b1!69i723",
    q="hotels",
    nfpr=1,
    tch=1,
    ech=3,
    psi="4s3PZ-j8Gb_useMP29mg8A4.1741671910929.1",
)

response = requests.get(
    'https://www.google.com/search',
    params=param,
    proxies=proxies
)

print(response.status_code)

import srsly

res = response.text.replace("/*\"\"*/", "")

srsly.write_json('res.json', res)

# with open("tes", 'w') as f:
#     f.write()
