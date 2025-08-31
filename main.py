from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

service = Service(executable_path=ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://monitoring.tecel.ru/#!/garage#login")

# поиск и ввод логина
time.sleep(1)
login_field = driver.find_element(By.ID, "inp-login-1")
print("Поле логина найдено!")
login_field.send_keys("Логин")

# поиск и обработка кнопки "далее"
login_button = driver.find_element(By.ID, "btn-submit-1")
login_button.click()

# поиск и ввод пароля
time.sleep(1)
pass_field = driver.find_element(By.ID, "inp-pass-1")
print("Поле пароля найдено!")
pass_field.send_keys("Пароль")


# поиск и обработка кнопки "войти"
login_button = driver.find_element(By.ID, "btn-submit-2")
login_button.click()
print("Авторизация выполнена успешно!")

# Пауза перед войти
time.sleep(15)
driver.quit()

