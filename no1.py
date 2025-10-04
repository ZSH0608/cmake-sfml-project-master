import time
import re
def analyze_text(file_path,new_file):
    total_words=0
    total_lines=0
    no_meaning=set(input("请输入无意义元素：").split(',',' '))#no_meaning是列表吧
    
    word_count={}#字典

    with open(file_path,"r",encoding="utf_8")as f:
        for line in f:
            line_stripped=line.strip()
            if line_stripped:
                total_lines+=1
                words=re.split(r'[\s,.?!;:\'\"]+',line_stripped)#words是列表，可以自动扩容，存储不同类型的元素
                for word in words:
                    low_word=word.lower()
                    if low_word and low_word not in no_meaning:
                        if low_word in word_count:
                            word_count[low_word]+=1
                        else:
                            word_count[low_word]=1
    total_words=sum(word_count.values())
    top_3_words=sorted(word_count,key=lambda k: word_count[k],reverse=True)[:3]

    #建立结果字典
    result={
    "time":time.strftime("%Y-%m-%d %H:%M:%S",time.localtime()),
    "source":file_path,
    "total_words":total_words,
    "total_lines":total_lines,
    "top_3_words":top_3_words
    }
    content=f"""
统计时间：{result["time"]}
文章来源：{result["source"]}
总单词数：{result["total_words"]}
总行数：{result["total_lines"]}
高频单词Top3：{result["top_3_words"]}"""
   
    with open(new_file,"a",encoding="utf-8")as f:
        f.write(content)
        

if __name__=="__main__":
    analyze_text("article.txt","article_stats.txt")