from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# 设置浏览器驱动路径
driver_path = "/Users/zhangshuhan/Downloads/chromedriver-mac-arm64/chromedriver"
service = Service(driver_path)
driver = webdriver.Chrome(service=service)
driver.maximize_window()
driver.implicitly_wait(5) # Add a small implicit wait for stability

# 打开目标网站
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
    time.sleep(0.5)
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
    password_input.send_keys("Sbjbbn007") 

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

    # 等待并选择日期
    print("选择日期...")
    # This XPath is hardcoded. You may want to make this dynamic in the future.
    date_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//li[span[text()='10-05']]")))
    date_button.click()

    # 等待并选择早上场地
    print("选择时段...")
    time_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//li/a[span[text()='上午']]")))
    time_button.click()

    # 选择具体场地
    print("选择具体场地和时间...")
    venue_time_button = wait.until(EC.visibility_of_element_located((By.XPATH, "//li[@fieldname='羽02' and @begintime='9:00' and @endtime='10:00']")))
    driver.execute_script("arguments[0].click();", venue_time_button)
    print("选择成功")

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