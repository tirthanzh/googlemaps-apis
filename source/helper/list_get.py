def lget(data: list, index_path: str):
    result = data
    for index_str in index_path.split(" "):
        is_break = False
        for index in index_str.split("."):
            try:
                result = result[int(index)]
            except:
                is_break = True
                break
        if is_break == False: return result
        result = data