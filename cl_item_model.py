# This Python file uses the following encoding: utf-8


class CL_item_model:
    def __init__(self, name: str, tags: str, content: str, type: str):
        self.name = name
        self.tags = tags.split(',')
        self.content = content
        self.type = type

