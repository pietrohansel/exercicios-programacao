import re

default = re.compile("^p")

string = "pietro"

x = re.fullmatch(default, string)
print(x)