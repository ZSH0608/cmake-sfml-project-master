from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

# 设置浏览器驱动路径
#driver_path = "/Users/zhangshuhan/Downloads/chromedriver-mac-arm64/chromedriver"
#service = Service(driver_path)
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.maximize_window()
driver.implicitly_wait(5)


print("正在打开目标网站...")
driver.get("https://tyggl.nankai.edu.cn/Views/User/UserChoose.html")

# 创建显式等待
wait = WebDriverWait(driver, 10)

# 登陆
try:
    # 等待并点击校内统一身份认证
    print("正在点击‘校内统一身份认证’...")
    button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "button-transition")))
    button.click()

   # 滚动到底部并点击“我已阅读”
    print("正在定位‘我已阅读’按钮...")
    submit_button = wait.until(EC.element_to_be_clickable((By.ID, "iconxy")))
    print("正在将按钮滚动到视图中...")
    driver.execute_script("arguments[0].scrollIntoView(true);", submit_button)
    wait = WebDriverWait(driver, 1)
    wait.until(EC.element_to_be_clickable((By.ID, "iconxy"))).click()
    print("‘我已阅读’已成功点击！")

    # 点击下一步按钮
    print("正在点击‘下一步’...")
    next_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "buton")))
    next_button.click()

except Exception as e:
    driver.quit()
try:

    # 等待并输入用户名和密码
    print("正在输入用户名和密码...")
    username_input = wait.until(EC.presence_of_element_located((By.ID, "password_account_input")))
    username_input.send_keys("2413157") 

    password_input = wait.until(EC.presence_of_element_located((By.ID, "password_password_input")))
    password_input.send_keys("Sbjbbn007!") 

    # 点击统一身份认证平台“我已阅读”
    print("正在勾选统一认证平台的‘我已阅读’...")
    auth_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "arco-checkbox")))
    auth_button.click()

    # 点击统一身份认证平台登录
    print("正在点击登录...")
    login_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "arco-btn-primary")))
    login_button.click()
    
except Exception as e:
    print("在登录过程中出现错误：", e)
   

# 进入选场页面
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

    
        # 1. 配置您的场地偏好
    FIRST_HOUR_PREFERENCES = [
        {'court': '羽06', 'time': '14:00'},
        {'court': '羽08', 'time': '14:00'},
        {'court': '羽07', 'time': '14:00'},
        {'court': '羽04', 'time': '14:00'},
    ]
    SECOND_HOUR_PREFERENCES = [
        {'court': '羽07', 'time': '12:00'},
        {'court': '羽08', 'time': '12:00'},
        {'court': '羽04', 'time': '12:00'},
        {'court': '羽02', 'time': '12:00'},
    ]

    # 2. 配置您想预定的日期和时段
    target_date = "11-29" 
    target_period = "下午"


    print(f"选择日期: {target_date}...")
    wait = WebDriverWait(driver, 10) 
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
    available_elements_xpath = "//li[@fieldname and div[contains(@class,'kyd')]]"
    available_elements = WebDriverWait(driver, 5).until(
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
    print("决策第1个小时...")
    for pref in FIRST_HOUR_PREFERENCES:
        hour = int(pref['time'].split(':')[0])
        start_time = f"{hour:02d}:00"
        # 检查这个偏好是否在可用场地快照中
        if (pref['court'], start_time) in available_slots_map:
            print(f"决策成功: 找到第一个场地 {pref['court']} @ {start_time}")
            slots_to_book_elements.append(available_slots_map[(pref['court'], start_time)])
            break 
            print("决策第1个小时完成。")    
    # 决策第2个小时 (前提是已预定场地少于2个)
    if len(slots_to_book_elements) < 2:
        for pref in SECOND_HOUR_PREFERENCES:
            # 检查是否与已决策的场地冲突
            is_duplicate = False
            if slots_to_book_elements:
                existing_court = slots_to_book_elements[0].get_attribute('fieldname')
                existing_time = slots_to_book_elements[0].get_attribute('begintime')
                if pref['court'] == existing_court and pref['time'] == existing_time:
                    is_duplicate = True
            
            if is_duplicate: continue

            hour = int(pref['time'].split(':')[0])
            start_time = f"{hour:02d}:00"
            if (pref['court'], start_time) in available_slots_map:
                print(f"决策成功: 找到第二个场地 {pref['court']} @ {start_time}")
                slots_to_book_elements.append(available_slots_map[(pref['court'], start_time)])
                break
        
    # 步骤4：瞬间执行点击
    if slots_to_book_elements:
        print("\n--- 决策完成，正在高速执行点击... ---")
        for element_to_click in slots_to_book_elements:
            court = element_to_click.get_attribute('fieldname')
            time_str = element_to_click.get_attribute('begintime')
            driver.execute_script("arguments[0].click();", element_to_click)
            print(f"成功点击: {court} @ {time_str}")
           

        # 确认预定
        print("确认预定...")
        confirm_button = wait.until(EC.element_to_be_clickable((By.ID, "atj")))
        confirm_button.click()

        # 提交预约订单
        print("提交订单...")
        confirm_button_xpath = "//a[contains(@class, 'primary') and text()='确定']"
        submit_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, confirm_button_xpath))
        )
        submit_button.click()
        print("订单已提交！")

except Exception as e:
    print("在选场过程中出现错误：", e)


# 等待页面加载
try:
    # 检查是否出现托放验证码
    print("检查是否存在拖放验证码...")
    # Using a shorter wait time here in case it doesn't appear
    captcha_wait = WebDriverWait(driver, 5)
    captcha_element = captcha_wait.until(EC.presence_of_element_located((By.ID, "drag"))) # 替换为实际的验证码元素ID
    print("!!! 托放验证码出现，请手动完成拖动验证。!!!")

    # 暂停脚本，等待你手动完成验证码
    input("按 Enter 键继续，等你完成拖动验证...")

    # 验证通过后，继续执行后续操作
    print("验证码验证通过，继续后续操作")
    
except Exception as e:
    print("没有找到托放验证码，脚本执行完毕。")

# 结束操作
print("关闭浏览器。")
time.sleep(5) # Wait 5 seconds before closing to see the final result
driver.quit()
