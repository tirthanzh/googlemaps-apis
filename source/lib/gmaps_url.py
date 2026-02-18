
class GmapsUrl:
    template_pb = "!4m10!1m2!2m1!1scoffee+shop+!3m6!1s0x2e69fbc427e3767b:0x1f42acba2ea1c621!8m2!3d-6.2735118!4d106.6884588!15sCgtjb2ZmZWUgc2hvcFoNIgtjb2ZmZWUgc2hvcJIBC2NvZmZlZV9zaG9wmgFEQ2k5RFFVbFJRVU52WkVOb2RIbGpSamx2VDJ4V1VGcElSbWxUUmxZeFkxaGpNMkZVWkdsaU1scEpUakpHZVdSclJSQULgAQD6AQQIABA4!16s/g/11g2xccnj0"

    def __init__(self, keyword: str, lat: float, lng: float, item_id: str, search_path: str):
        assert isinstance(keyword, str) and isinstance(lat, float) and isinstance(lng, float)
        assert item_id.startswith("0x") and ":0x" in item_id
        assert search_path[0] == "/"

        self.keyword = keyword
        self.lat = lat
        self.lng = lng
        self.item_id = item_id
        self.search_path = search_path
    
    @staticmethod
    def from_url(from_url: str):
        from urllib3.util.url import parse_url
        from urllib.parse import unquote, unquote_plus
        import re

        raw = parse_url(from_url)
        assert raw.hostname == "www.google.com"
        path, pb = raw.path.split("data=")
        m = re.fullmatch(r"\/maps\/place\/([^\/]+)\/@([-\d\.]+),([-\d\.]+),\d+z\/", path)
        assert m is not None
        keyword = unquote_plus(m.group(1))
        lat = float(m.group(2))
        lng = float(m.group(3))
        pb = unquote(pb)
        splited_pb = pb.split("!")

        assert splited_pb[6].startswith("1s0x") and ":0x" in splited_pb[6]
        assert splited_pb[6].startswith("1s0x") and ":0x" in splited_pb[6]
        assert re.findall(r"^16s\/[^\/]+/[^\/]+$", splited_pb[11])

        item_id = splited_pb[6][2:]
        search_path = splited_pb[11][3:]

        print(item_id, search_path)

        return GmapsUrl(keyword, lat, lng, item_id, search_path)
    
    @property
    def __dict__(self):
        return {
            "keyword": self.keyword,
            "lat": self.lat,
            "lng": self.lng,
            "item_id": self.item_id,
            "search_path": self.search_path
        }
    
    def __str__(self):
        from urllib.parse import quote_plus, quote

        splited_template_pb = self.template_pb.split("!")

        splited_template_pb[4] = f"1s{self.keyword}"

        splited_template_pb[6] = f"1s{self.item_id}"
        splited_template_pb[11] = f"16s{self.search_path}"
        splited_template_pb[8] = f"3d{self.lat}"
        splited_template_pb[9] = f"4d{self.lng}"

        return f"https://www.google.com/maps/place/{quote_plus(self.keyword)}/@{self.lat},{self.lng},14z/data={quote("!".join(splited_template_pb))}"

