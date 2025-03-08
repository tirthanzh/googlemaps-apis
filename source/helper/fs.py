from json import loads, dumps
from os import makedirs, path as pt
from typing import Dict, List


class FilePack:
    def __init__(self, path: str, mode="r", onstage=True, not_raise=False) -> None:
        if mode == "r" or mode == "rb":
            if pt.exists(path):
                self.content = (f := open(path, mode)).read()
                f.close()
            else:
                if not_raise == True:
                    self.content = b""
                else:
                    raise Exception(f"file {path} not found!")
        self.path = path
        self.mode = mode
        self.file = None
        self.onstage = onstage

    def text(self, encoding):
        return str(self.content, encoding=encoding)

    def json(self) -> Dict | List | None:
        if len(self.content) == 0:
            return None
        return loads(self.content)

    def wjson(self, obj, indent=None):
        self.write(dumps(obj, indent=indent))
        self.close()
        return self

    def write(self, data: str | bytes):
        if self.file == None:
            self.open()
        self.file.write(data)
        if self.onstage == True:
            self.close()
        return self

    def open(self):
        try:
            if dirp := pt.dirname(self.path):
                makedirs(dirp, exist_ok=True)
        except:
            pass
        self.file = open(self.path, self.mode)

    def close(self):
        if self.file.closed == False:
            self.file.close()
