import json
import re
import time
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager # 记得 pip install webdriver-manager

# --- 1. 数据清洗工具函数 ---
def clean_text(text):
    if not text: return ""
    text = re.sub(r'\[.*?\]', '', text)
    return text.strip()

def parse_parameters(param_str):
    clean_str = clean_text(param_str).upper()
    match = re.search(r'([\d\.,]+)', clean_str)
    if not match: return None
    number = float(match.group(1).replace(',', ''))
    if 'T' in clean_str or 'TRILLION' in clean_str: return number * 1000
    elif 'M' in clean_str or 'MILLION' in clean_str: return number / 1000
    return number

def parse_date(date_str):
    date_str = clean_text(date_str)
    try:
        return datetime.strptime(date_str, '%B %Y').strftime('%Y-%m-01')
    except:
        try:
            return datetime.strptime(date_str, '%Y').strftime('%Y-01-01')
        except:
            return None

# --- 2. 爬虫主逻辑 ---
def run_scraper():
    # 设置浏览器选项
    chrome_options = Options()
    # chrome_options.add_argument("--headless") # 调试时建议先注释掉，看到浏览器弹出来比较安心
    
    # 【核心修改】使用 webdriver_manager 自动安装匹配的驱动
    # 这样就不用管本地那个路径对不对了
    try:
        service = Service(ChromeDriverManager().install())
    except Exception as e:
        print(f"驱动自动安装失败，请检查网络或 pip install webdriver-manager: {e}")
        return

    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.maximize_window()
    
    target_url = "https://en.wikipedia.org/wiki/List_of_large_language_models"
    output_data = []

    try:
        print(f"正在打开目标网站: {target_url} ...")
        driver.get(target_url)

        wait = WebDriverWait(driver, 10)
        # 定位所有 wikitable
        tables = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "table.wikitable")))
        
        target_table = None
        
        # 寻找正确的表格：检查表头 (<th>) 是否包含所需关键词
        print(f"找到 {len(tables)} 个可能的表格。正在检查表头...")
        
        for table in tables:
            # 找到当前表格的所有表头元素
            header_elements = table.find_elements(By.TAG_NAME, "th")
            # 提取表头文本并转为小写，以便模糊匹配
            header_texts = [h.text.lower() for h in header_elements]
            
            # 判断条件：表头中是否包含 'parameter' 和 'date' 关键词
            has_params = any("parameter" in h for h in header_texts)
            has_date = any("date" in h or "released" in h for h in header_texts)
            
            if has_params and has_date:
                target_table = table
                print("✅ 已成功匹配目标表格。")
                break
        
        if not target_table:
            print("❌ 未能找到包含模型数据的表格。请手动检查维基百科页面的列名。")
            return

        print("✅ 找到表格，开始解析...")
        rows = target_table.find_elements(By.TAG_NAME, "tr")[1:]
        
        for row in rows:
            cols = row.find_elements(By.XPATH, "./*")
            if len(cols) < 4: continue 

            raw_name = cols[0].text
            raw_date = cols[1].text
            raw_org = cols[2].text
            raw_params = cols[3].text
            
            name = clean_text(raw_name)
            date = parse_date(raw_date)
            params = parse_parameters(raw_params)
            org = clean_text(raw_org)

            if name and date and params:
                parent_model = "Transformer"
                n_lower = name.lower()
                if "gpt-4" in n_lower: parent_model = "GPT-3"
                elif "gpt-3" in n_lower: parent_model = "GPT-2"
                elif "gpt-2" in n_lower: parent_model = "GPT-1"
                elif "llama 2" in n_lower: parent_model = "LLaMA"
                elif "bert" in n_lower: parent_model = "Transformer"

                item = {
                    "id": re.sub(r'\W+', '_', name).lower(),
                    "name": name,
                    "organization": org,
                    "release_date": date,
                    "params_billion": params,
                    "parent": parent_model
                }
                output_data.append(item)
                print(f"  -> 抓取: {name} | {params}B")

    except Exception as e:
        print(f"⚠️ 运行时发生错误: {e}")
    finally:
        driver.quit()
        print("🛑 浏览器已关闭")

    if output_data:
        output_data.sort(key=lambda x: x['release_date'])
        with open("ai_models_data.json", 'w', encoding='utf-8') as f:
            json.dump(output_data, f, ensure_ascii=False, indent=2)
        print(f"\n✨ 成功保存 {len(output_data)} 条数据！")

if __name__ == "__main__":
    run_scraper()