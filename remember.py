from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import traceback

DRIVER_PATH = "/Users/zhangshuhan/Downloads/chromedriver-mac-arm64/chromedriver"
# --- 抢票策略配置 ---
MAX_ATTEMPTS = 1  # 最多自动重试次数
RETRY_DELAY = 0.5    # 每次失败后等待的秒数（建议0.5-2秒之间）
#配置您的场地偏好
FIRST_HOUR_PREFERENCES = [
    {'court': '羽08', 'time': '9:00'},
    {'court': '羽07', 'time': '9:00'},
    {'court': '羽04', 'time': '9:00'},
    {'court': '羽05', 'time': '9:00'},
    {'court': '羽03', 'time': '9:00'}
]
SECOND_HOUR_PREFERENCES = [
    {'court': '羽07', 'time': '8:00'},
    {'court': '羽08', 'time': '8:00'},
    {'court': '羽04', 'time': '8:00'},
    {'court': '羽02', 'time': '8:00'},
    {'court': '羽03', 'time': '8:00'}
]

# 配置您想预定的日期和时段
target_date = "10-22" 
target_period = "上午"

def run_booking_attempt():
    """
    执行一次完整的抢票尝试。
    如果成功抢到并提交订单，返回 True。
    如果中途失败或未找到合适场地，返回 False。
    """
    driver = None
    try:
        # --- 1. 初始化浏览器 ---
        service = Service(DRIVER_PATH)
        options = webdriver.ChromeOptions()
        driver = webdriver.Chrome(service=service, options=options)
        driver.maximize_window()
        driver.implicitly_wait(5)
        wait = WebDriverWait(driver, 10)

        # 打开目标网站
        driver.get("https://tyggl.nankai.edu.cn/Views/User/UserChoose.html")
        button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "button-transition")))
        button.click()

        # 滚动到底部并点击“我已阅读”
        submit_button = wait.until(EC.element_to_be_clickable((By.ID, "iconxy")))
        driver.execute_script("arguments[0].scrollIntoView(true);", submit_button)
        wait.until(EC.element_to_be_clickable((By.ID, "iconxy"))).click()

        # 点击下一步按钮
        next_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "buton")))
        next_button.click()
    except Exception as e:
        driver.quit()

    try:   
        # 等待并输入用户名和密码
        username_input = wait.until(EC.presence_of_element_located((By.ID, "password_account_input")))
        username_input.send_keys("2413157") 

        password_input = wait.until(EC.presence_of_element_located((By.ID, "password_password_input")))
        password_input.send_keys("Sbjbbn007!") 

        # 点击统一身份认证平台“我已阅读”
        auth_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "arco-checkbox")))
        auth_button.click()

        # 点击统一身份认证平台登录
        login_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "arco-btn-primary")))
        login_button.click()
    except Exception as e:
        print("在登录过程中出现错误：", e)
        driver.quit()

    try:
        # 等待并点击场地预定按钮
        print("进入场地预定页面...")
        venue_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "icon-box")))
        venue_button.click()

        # 等待并点击津南校区体育馆
        print("选择津南校区体育馆...")
        gym_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[text()='津南校区体育馆']")))
        gym_button.click()

        # 等待并点击场地类别-津南羽毛球馆
        print("选择津南羽毛球馆...")
        court_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//li[text()='津南羽毛球馆']")))
        court_button.click()
        
        # --- 4. 执行高速抢票逻辑 ---
        print(f"选择日期: {target_date}...")
        loading_overlay_xpath = "//div[contains(@class, 'loading-block')]"
        wait.until(EC.invisibility_of_element_located((By.XPATH, loading_overlay_xpath)))
        wait.until(EC.visibility_of_element_located((By.XPATH,"//div[@class='datecontainer']")))
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, f"//li[span[text()='{target_date}']]"))).click()

        print(f"选择时段: {target_period}...")
        wait = WebDriverWait(driver, 10) 
        #loading_overlay_xpath = "//div[contains(@class, 'loading-block')]"
        #wait.until(EC.invisibility_of_element_located((By.XPATH, loading_overlay_xpath)))
        wait.until(EC.visibility_of_element_located((By.XPATH,"//ul[@class='flNavUl1 nyMainTA']")))
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, f"//li/a[span[text()='{target_period}']]"))).click()

        print("\n--- 正在获取所有可用场地信息... ---")
        available_elements_xpath = "//li[div[contains(@class,'kyd')]]"
        #available_elements_xpath = "////li[@fieldname and div[contains(@class,'kyd')]]"
        available_elements = WebDriverWait(driver, 3).until(
            EC.presence_of_all_elements_located((By.XPATH, available_elements_xpath))
        )

        print("--- 以下是它看到的详细列表 ---")
        for index, element in enumerate(available_elements):
            fieldname = element.get_attribute('fieldname')
            begintime = element.get_attribute('begintime')
            # 获取class属性，看看是不是我们想要的'kyd'
            inner_div_class = element.find_element(By.TAG_NAME, 'div').get_attribute('class')
            print(f"  {index+1}: 场地='{fieldname}', 时间='{begintime}', 内部class='{inner_div_class}'")
        print("--- 详细列表打印完毕 ---\n")

        available_slots_map = {}
        for element in available_elements:
            fieldname = element.get_attribute('fieldname')
            begintime = element.get_attribute('begintime')
            available_slots_map[(fieldname, begintime)] = element
        
        print(f"快照成功！发现 {len(available_slots_map)} 个可用时段。")
        print("--- 正在根据您的偏好进行高速决策... ---")
        slots_to_book_elements = []

        # 决策第1个小时
        for pref in FIRST_HOUR_PREFERENCES:
            start_time = pref['time']
            if (pref['court'], start_time) in available_slots_map:
                print(f"决策成功: 找到第一个场地 {pref['court']} @ {start_time}")
                slots_to_book_elements.append(available_slots_map[(pref['court'], start_time)])
                break
        
        # 决策第2个小时
        if len(slots_to_book_elements) < 2:
            for pref in SECOND_HOUR_PREFERENCES:
                is_duplicate = False
                if slots_to_book_elements:
                    existing_court = slots_to_book_elements[0].get_attribute('fieldname')
                    existing_time = slots_to_book_elements[0].get_attribute('begintime')
                    if pref['court'] == existing_court and pref['time'] == existing_time:
                        is_duplicate = True
                
                if is_duplicate: continue

                start_time = pref['time']
                if (pref['court'], start_time) in available_slots_map:
                    print(f"决策成功: 找到第二个场地 {pref['court']} @ {start_time}")
                    slots_to_book_elements.append(available_slots_map[(pref['court'], start_time)])
                    break

        if slots_to_book_elements:
            print("\n--- 决策完成，正在高速执行点击... ---")
            for element_to_click in slots_to_book_elements:
                court = element_to_click.get_attribute('fieldname')
                time_str = element_to_click.get_attribute('begintime')
                print(f"点击: {court} @ {time_str}")
                driver.execute_script("arguments[0].click();", element_to_click)
            
            print("确认预定...")
            wait.until(EC.element_to_be_clickable((By.ID, "atj"))).click()
            print("提交订单...")
            confirm_button_xpath = "//a[contains(@class, 'primary') and text()='确定']"
            submit_button = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, confirm_button_xpath))
            )
            submit_button.click()
            print("订单已提交！")
    
            # 检查验证码
            try:
                WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.ID, "drag")))
                print("!!! 托放验证码出现，请手动完成拖动验证。!!!")
                input("按 Enter 键继续，等你完成拖动验证...")
            except Exception as e:
                print("没有找到托放验证码。")

            return True # 成功！
        else:
            print("未找到符合偏好的场地。")
            return False # 未找到场地，本次尝试失败

    except Exception as e:
        print(f"本次尝试出现错误: {e}")
        traceback.print_exc() # 详细错误信息
        return False # 出现任何异常都算失败
        
    finally:
        if driver:
            driver.quit() # 确保每次尝试后都关闭浏览器

# --- 主程序 ---
if __name__ == "__main__":
    attempts = 0
    booking_successful = False

    while attempts < MAX_ATTEMPTS and not booking_successful:
        attempts += 1
        print(f"\n==================== 第 {attempts}/{MAX_ATTEMPTS} 次尝试 ====================")
        if run_booking_attempt():
            booking_successful = True
            print(f"\n恭喜！在第 {attempts} 次尝试中成功预定场地！")
        else:
            if attempts < MAX_ATTEMPTS:
                print(f"本次尝试失败。将在 {RETRY_DELAY} 秒后进行下一次尝试...")
                time.sleep(RETRY_DELAY)

    if not booking_successful:
        print(f"\n已达到最大尝试次数 ({MAX_ATTEMPTS}次)，未能成功预定场地。")