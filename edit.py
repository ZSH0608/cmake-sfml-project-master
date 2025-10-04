import time
import re

def edit_information(output_file="personal_info.txt"):
    name="张三"
    age=20
    hobby="阅读、编程"
    motto="每天进步一点点"
    information={
        "name":name,
        "age":age,
        "hobby":hobby,
        "motto":motto
    }
    content=f"""姓名：{information['name']}
年龄：{information['age']}
爱好：{information['hobby']}
座右铭：{information['motto']}
"""
    with open(output_file,"a",encoding="utf-8")as file:
        file.write(content)
    print(f"文件创建成功！")

edit_information()