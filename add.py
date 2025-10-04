import read_file

def add_info(file_path):
    with open(file_path,"a",encoding="utf-8")as f:
        f.write(f"""不空行
樊振东喜欢霉霉！
                """)
        f.write("""
空一行再出现：樊振东喜欢霉霉
                """)
add_info("article.txt") 

print(f"当前文件内容：")
print(f"\n当前文件内容：")
read_file.read_file("article.txt")#第一个read_file为文件名，第二个read_file为文件中的函数名
