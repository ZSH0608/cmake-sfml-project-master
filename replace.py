def replace(file_path,new_file,old_str,new_str):
    with open(file_path,"r",encoding="utf_8")as f:
        content=f.read()
        new_content=content.replace(old_str,new_str)
    with open(new_file,"a",encoding="utf_8")as f:
        f.write(new_content)
if __name__=="__main__":
    file_path="/Users/zhangshuhan/Downloads/cmake-sfml-project-master/message.txt"
    new_file="/Users/zhangshuhan/Downloads/cmake-sfml-project-master/new_message.txt"
    replace(file_path,new_file,"公园","图书馆")