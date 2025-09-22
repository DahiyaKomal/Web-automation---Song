from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from openpyxl import Workbook
import time

def setup_environment():

    wb_output = Workbook()
    out_sheet = wb_output.active

    out_headers = [
        "Song Name","Description"
    ]
    for col, head in enumerate(out_headers, start=1):
        out_sheet.cell(row=1, column=col, value=head)

    chrome_options = Options()
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    return wb_output, out_sheet, driver, wait

def chosic(search,wb_output,out_sheet,driver,wait):

    driver.get("https://www.chosic.com/find-song-by-lyrics/")

    find_search_bar = driver.find_element(By.XPATH, '//*[@id="search-word"]')
    find_search_bar.send_keys(search)
    find_search_bar.send_keys(Keys.RETURN)

    time.sleep(10)

    # try:
    #     robot_click = driver.find_element(By.XPATH, '//*[@id="recaptcha-anchor"]/div[1]').click()
    # except:
    #     ...

    try:
        song_name = driver.find_elements(By.CLASS_NAME, "song-title")
        # print(song_name)

    except:
        song_name = ''

    try:    
        description = driver.find_elements(By.CLASS_NAME, "gs-snippet")
        # print(description)
    except:
        description = ''

    for s,d in zip(song_name,description):
        # print(s,d)
        out_sheet.append([s.text,d.text])
    
    excel_path = r'C:\Users\HP\Desktop\Komal_office_folder\web+git_task_shashi_sir\song.xlsx'
    wb_output.save(excel_path)

def main():
    wb_output, out_sheet, driver, wait = setup_environment()

    try:
        chosic('tera',wb_output,out_sheet,driver,wait)
    finally:
        driver.quit()
        print("Done!!!")

if __name__ == "__main__":
    main()



    