from collections import Counter
import re

"""
string=input("请输入文本：")
print(Counter(string))
"""

text=input("请输入文本：")
text=text.lower()
words=re.split(r'[\s,\n]',text)
print(Counter(words))