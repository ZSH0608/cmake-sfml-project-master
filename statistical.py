def statistic(file_path):
    with open(file_path,"r",encoding="utf_8")as f:
        target="我"
        count=0
        for line in f:
            line_stripped=line.strip()
            if line_stripped:
                count+=line_stripped.count(target)
    print(f"‘我’字共出现了{count}次")
    
if __name__=="__main__":
    statistic("/Users/zhangshuhan/Downloads/cmake-sfml-project-master/message.txt")
