def read_file(file_path):
    with open(file_path,"r",encoding="utf-8")as f:
        number=0
        for line in f:
            line_stripped=line.strip()
            if line_stripped:
                number+=1
                print(f"{number}.{line_stripped}")
                
        print(f"文件读取完成，共{number}行")
        print(f"文件路径：{file_path}")

if __name__=="__main__":
    #read_file("/Users/zhangshuhan/Downloads/cmake-sfml-project-master/article.txt")
    read_file("article.txt")


