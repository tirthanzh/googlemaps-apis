import srsly

with open('res.json', 'r') as f:
    res = f.read()

res_ = res.replace("/*\"\"*/", "")
print(res_)

# print(srsly.json_loads(res))