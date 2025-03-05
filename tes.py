import srsly
import jmespath

response = srsly.read_json('pop.json')

i = 0
while True:
    name = jmespath.search(
            f"[1][0][2][{i}][1][0][0]",
            response
        )
    
    data = jmespath.search(
            f"[1][0][2][{i}][1][0][3][0][0][0][2]",
            response
        )
    
    if name:
        print(
            {
                "name": name,
                "time": data
            }
        )
        i+=1
    else:
        break