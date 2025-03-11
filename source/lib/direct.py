import json
import requests
import jmespath

from redis import StrictRedis
redis = StrictRedis.from_url("redis://192.168.20.175:6379", db=3)

class DirectController:
    def __init__(self):
        pass

    async def get_data(self, start_location, end_location, type):
        pb = ""
        match (type):
            case "car":
                pb = f"!1m6!1s{start_location}!2s!3m2!3d0!4d0!6e0!1m5!1s{end_location}!2s0!3m2!3d0!4d112.16090559999999!3m12!1m3!1d3135306.8295445745!2d109.49191270000001!3d-7.158249399999988!2m3!1f0!2f0!3f0!3m2!1i533!2i594!4f13.1!6m39!1m5!18b1!30b1!31m1!1b1!34e1!2m3!5m1!6e2!20e3!4b0!6m9!49b1!66b1!74i150000!85b1!91b1!114b1!149b1!193b1!206b1!10b1!12b1!13b1!14b1!16b1!17m2!3e1!3e1!20m6!1e0!2e3!5e2!6b1!8b1!14b1!46m1!1b0!96b1!8m1!1e0!15m4!1s-1_JZ5rrIvCJ4-EPkJ-D2Ac!4m1!2i13227!7e81!20m0!27b1!28m0!40i722!47m2!8b1!10e2"
            case "motorcycles":
                pb = f"!1m6!1s{start_location}!2s!3m2!3d0!4d0!6e0!1m5!1s{end_location}!2s0!3m2!3d0!4d0!3m12!1m3!1d3135374.5568127064!2d109.48729465000002!3d-7.1483876999999945!2m3!1f0!2f0!3f0!3m2!1i533!2i594!4f13.1!6m39!1m5!18b1!30b1!31m1!1b1!34e1!2m3!5m1!6e2!20e3!4b0!6m9!49b1!66b1!74i150000!85b1!91b1!114b1!149b1!193b1!206b1!10b1!12b1!13b1!14b1!16b1!17m2!3e1!3e1!20m6!1e9!2e3!5e2!6b1!8b1!14b1!46m1!1b0!96b1!8m1!1e0!15m4!1s41_JZ8raI4yfg8UP9bqJoQ4!4m1!2i53963!7e81!20m0!27b1!28m0!40i722!47m2!8b1!10e2"
            case _:
                pb = f"!1m6!1s{start_location}!2s!3m2!3d0!4d0!6e0!1m6!1s{end_location}!2s!3m2!3d0!4d0!6e0!3m15!1m3!1d6266170.6674285!2d111.2945508!3d-7.474547499999997!2m3!1f0!2f0!3f0!3m2!1i502!2i594!4f13.1!6m2!1f0!2f0!6m36!1m5!18b1!30b1!31m1!1b1!34e1!2m3!5m1!6e2!20e3!4b0!6m9!49b1!66b1!74i150000!85b1!91b1!114b1!149b1!193b1!206b1!10b1!12b1!13b1!14b1!16b1!17m1!3e1!20m4!5e2!6b1!8b1!14b1!46m1!1b0!96b1!8m1!1e0!15m4!1sA4DIZ4S9LPa4juMP84KgiAc!4m1!2i10305!7e81!20m1!2b1!27b1!28m0!40i722!47m2!8b1!10e2"

        # proxy = "http://81fb307f0467ebbbdc78:9db6327785d5c441@gw.dataimpulse.com:823"
        # proxies = {
        #     "http": proxy,
        #     "https": proxy,
        # }
        
        response = requests.get(
            "https://www.google.com/maps/preview/directions",
            params={"authuser": 0, "hl": "en", "gl": "id", "pb": pb},
            # proxies=proxies
        )

        return json.loads((response.text).split("\n")[1])

    async def get_data_direct(self, start_location, end_location, type):
        import hashlib
        import json
        
        name_cache = hashlib.md5(f"{start_location}-{end_location}-{type}".encode()).hexdigest()
        
        cached_result = redis.get(name_cache)
        if cached_result:
            print("Cache hit")
            result_final = json.loads(cached_result)
            return result_final

        print("Cache miss, fetching data...")
        
        data = await self.get_data(start_location, end_location, type)
        
        result_final = self.routes_map(data)
        redis.setex(name_cache, 900, json.dumps(result_final))
        
        return result_final

    def routes_map(self, data):
        routes = jmespath.search("[0][1][*]", data)
        result = []

        for route in routes:
            try:
                obj = dict()
                obj["description"] = jmespath.search("[0][1]", route)
                obj["distance"] = {
                    "numeric": jmespath.search("[0][2][0]", route),
                    "string": jmespath.search("[0][2][1]", route),
                }
                obj["estimated_time"] = {
                    "numeric": jmespath.search("[0][3][0]", route),
                    "string": jmespath.search("[0][3][1]", route),
                }
                obj["toll"] = jmespath.search("[0][9][0][1]", route)
                steps_data = jmespath.search("[1][0][1][*]", route)
                steps = list()
                for step in steps_data:
                    obj_step = dict()

                    obj_step["description"] = ""
                    try:
                        text = list()
                        texts = jmespath.search("[0][14]", step)
                        for txt in texts:
                            text.append(jmespath.search("[1][0]", txt))
                        obj_step["description"] = " ".join(text)
                    except Exception as e:
                        pass

                    obj_step["distance"] = {
                        "numeric": jmespath.search("[0][2][0]", step),
                        "string": jmespath.search("[0][2][1]", step),
                    }
                    obj_step["estimated_time"] = {
                        "numeric": jmespath.search("[0][3][0]", step),
                        "string": jmespath.search("[0][3][1]", step),
                    }
                    details_data = step[1]
                    details = list()
                    idx = 0
                    for detail in details_data:
                        idx_next = idx + 1
                        if idx_next < len(details_data):
                            obj_detail = dict()
                            det = detail[0]
                            det_2 = details_data[idx_next][0]

                            obj_detail["description"] = ""
                            try:
                                text = list()
                                texts = jmespath.search("[0][14]", detail)
                                for txt in texts:
                                    text.append(jmespath.search("[1][0]", txt))
                                obj_detail["description"] = " ".join(text)
                            except Exception:
                                pass

                            obj_detail["distance"] = {
                                "numeric": jmespath.search("[2][0]", det),
                                "string": jmespath.search("[2][1]", det),
                            }
                            obj_detail["elapsed_time"] = {
                                "numeric": jmespath.search("[3][0]", det),
                                "string": jmespath.search("[3][1]", det),
                            }
                            obj_detail["coordinates"] = {
                                "from": {
                                    "lat": jmespath.search("[7][1][1][2]", det),
                                    "lon": jmespath.search("[7][1][1][3]", det),
                                },
                                "to": {
                                    "lat": jmespath.search("[7][1][1][2]", det_2),
                                    "lon": jmespath.search("[7][1][1][3]", det_2),
                                },
                            }
                            details.append(obj_detail)
                        idx += 1
                    obj_step["detail"] = details
                    steps.append(obj_step)

                obj["step"] = steps
                result.append(obj)
            except Exception as e:
                pass

        return result
