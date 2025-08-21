
# Seleniumによる自動Chrome操作を実装
# pip install selenium　のコマンド実行が必要
from selenium import webdriver # Selenium本体　Chromeを自動操作するメインモジュール
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from bs4 import BeautifulSoup as bs
from openpyxl import load_workbook
from time import sleep
import os

base_path = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(base_path, "database.xlsx")

# Chromeを使うよ、っていう宣言
driver = webdriver.Chrome()

# 対象のWebページを開く命令
driver.get("https://mtc.e-staffing.ne.jp/000_002.cfm")

# 書き換えてください
comp_id = ""
user_id = ""
user_pw = ""

# HTMLに書かれている属性（ID/クラス）やName属性とかで、
# 対象の要素を選択する
# ブラウザからF12キーを押して、開発ウィンドウから
# 対象の要素の情報をとってくる必要がある
compInput = driver.find_element(By.NAME, "comid_text")
compInput.clear()
compInput.send_keys(comp_id)

userId = driver.find_element(By.NAME, "userid_text")
userId.clear()
userId.send_keys(user_id)

userPw = driver.find_element(By.NAME, "passwd_text")
userPw.clear()
userPw.send_keys(user_pw)

# ログインボタンの押下
driver.find_element(By.XPATH,"//img[@alt='ログイン']").click()
WebDriverWait(driver,10)

selector = driver.find_element(By.NAME, "lstMS_Admin")
select = Select(selector)
select.select_by_value("all")

detail_buttons = driver.find_elements(By.TAG_NAME,"input")
for i in range(len(detail_buttons)):
    detail_buttons = driver.find_elements(By.TAG_NAME,"input")
    detail = detail_buttons[i]
    if detail.get_attribute("value") == "詳細":
        detail.click()

        trs = driver.find_elements(By.TAG_NAME,"tr")
        for tr in trs:
            tds = tr.find_elements(By.TAG_NAME,"td")
            for j in range(len(tds)):
                tds = tr.find_elements(By.TAG_NAME,"td")
                td = tds[j]
                print(td.get_attribute("innerText"))

        back_buttons = driver.find_elements(By.TAG_NAME,"input")
        for back_button in back_buttons:
            if back_button.get_attribute("value") == "戻る":
                back_button.click()
                WebDriverWait(driver, 10)
                break

input("Waiting for input:")
driver.close()