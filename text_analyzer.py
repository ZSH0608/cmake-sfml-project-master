import time
import re

def analyze_text(file_path): # 这里使用形参file_path，更灵活
    total_chars=0#总字符数
    total_lines=0
    word_count={}#字典
    stop_words={"the", "a", "an", "is", "are", "was", "were", "i", "you", "me", "my", "your", "we", "our", "and", "but", "so", "for", "of", "to", "in", "on", "out", "with", "it", "this", "that", "they", "don't", "won't", "can", "will", "all", "there", "left", "do", "just", "say", "yes", "no", "oh", "when", "where", "how", "what", "if", "wasn't", "didn't"}
    #集合，适合判断某个元素是否存在
    with open(file_path,"r",encoding="utf-8")as f:
        for line in f:
            total_lines += 1
            line_stripped = line.strip()
            total_chars+=len(line)

            if line_stripped:
                words=re.split(r'[\s,.!?;\'"]+', line_stripped)#分割字符串函数re.split()
                #words是列表，可以自动扩容，存储不同类型的元素
                for word in words:
                    word_lower=word.lower()
                    if word_lower and word_lower not in stop_words:
                        if word_lower in word_count:#字典的相关应用
                            word_count[word_lower]+=1
                        else:
                            word_count[word_lower] = 1

    total_words = sum(word_count.values())#values获取字典中的所有数值，不是函数，是内置方法（属于对象的函数）

    sorted_words = sorted(word_count.items(), key=lambda x: x[1], reverse=True)
    """
    items = word_count.items()
    print(list(items))  
    # 转成列表后输出：[("romeo", 12), ("juliet", 10), ("love", 5), ("story", 3)]
    """
    top3_words = [word for word, count in sorted_words[:3]]

    result = {#result是一个字典
        "time": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime()),
        "source":file_path,
        "total_chars": total_chars,
        "total_words": total_words,
        "total_lines": total_lines,
        "top3_words": top3_words
    }
    return result


def save_result(result,output_file="article_stats.txt"):
    content = f"""
统计时间：{result['time']}
文章来源：{result['source']}
总字符数：{result['total_chars']}
总单词数：{result['total_words']}
总行数：{result['total_lines']}
高频单词Top3：{result['top3_words']}
{"-" * 50}
"""
  #用{}包裹的部分会自动替换成实际值，result[键]

    with open(output_file,"a",encoding="utf-8")as file:
        file.write(content)
    print(f"统计完成！结果已追加到 {output_file}")

if __name__ == "__main__":
    text_result = analyze_text("/Users/zhangshuhan/Downloads/cmake-sfml-project-master/article.txt")
    save_result(text_result)

    print("\n=== 文本统计结果 ===")
    print(f"统计时间：{text_result['time']}")
    print(f"文章来源：{text_result['source']}")
    print(f"总字符数：{text_result['total_chars']}")
    print(f"总单词数：{text_result['total_words']}")
    print(f"总行数：{text_result['total_lines']}")
    print(f"高频单词Top3：{text_result['top3_words']}")