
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

def main():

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

    month_tag = "2025/10"
    week_tag = "1～15"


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
    wait = WebDriverWait(driver,10)


    selector = driver.find_element(By.NAME, "lstMS_Admin")
    select = Select(selector)
    select.select_by_value("all")

    btns = driver.find_elements(By.XPATH,"//input[@value='詳細']")

    data_shifts_dict = dict()
    for i in range(len(btns)):
        wait = WebDriverWait(driver,10)
        wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@value='詳細']")))

        trs = driver.find_elements(By.XPATH, "//tr[td[contains(text(), '西-MS1-1-1')]]")
        tds = trs[i].find_elements(By.TAG_NAME,"td")
        member_name = tds[1].get_attribute("innerText")

        obj_month = tds[2].get_attribute("innerText")
        obj_week = tds[3].get_attribute("innerText")
        
        print()
        print(member_name, obj_month, obj_week)
        this_member_shift_dict = dict()
        if obj_month == month_tag and obj_week == week_tag:
            btns = driver.find_elements(By.XPATH,"//input[@value='詳細']")
            btn = btns[i]
            btn.click()
            wait = WebDriverWait(driver, 10)
            wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@value='戻る']")))
            
            table = driver.find_element(By.XPATH, "//table[.//th[contains(text(), '日付')]]")
            trs = table.find_elements(By.TAG_NAME,"tr")
            for j in range(1,len(trs)):
                try:
                    trs = table.find_elements(By.TAG_NAME,"tr")
                    tr = trs[j]
                    tds = tr.find_elements(By.TAG_NAME, "td")
                    day = tds[0].get_attribute("innerText")
                    raw_shift = tds[3].get_attribute("innerText")
                    start_time = tds[3].get_attribute("innerText")
                    end_time = tds[4].get_attribute("innerText")

                    overtime_flag = False
                    error_flag = False
                    if raw_shift == "09:00":
                        shift = "日勤"
                        if end_time != "17:30":
                            overtime_flag = True
                    elif raw_shift == "01:15":
                        shift = "明  "
                        if end_time != "09:15":
                            overtime_flag = True
                    elif raw_shift == "17:00":
                        shift = "宿  "
                        if end_time != "25:15":
                            error_flag = True
                    elif raw_shift == ":":
                        shift = "〇  "
                        start_time = ""
                        end_time = ""
                    else:
                        shift = "    "
                        error_flag = True

                    if overtime_flag:
                        print("  ", day, shift, start_time, end_time, "  ->  残業・半休？")
                    elif error_flag:
                        print("  ", day, shift, start_time, end_time, "  -> ERROR:標準時刻外")
                    this_member_shift_dict[day] = shift.strip()
                except:
                    pass
            data_shifts_dict[member_name] = this_member_shift_dict
            driver.find_element(By.XPATH,"//input[@value='戻る']").click()

    driver.close()
    return data_shifts_dict

if __name__ == "__main__":
    data = main()
    print(data)