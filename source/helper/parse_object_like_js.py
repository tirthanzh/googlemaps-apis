import json
import re
def parseObjectLikeJs(code: str):
    output = []
    for line in code.split('\r'):
        out = line.strip().replace("'", '"')
        if ': ' in out:
            out = '"' + out.replace(': ', '": ')
        output.append(out)
    return json.loads(' '.join(output))