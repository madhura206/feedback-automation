from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.alert import Alert
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("http://127.0.0.1:5501/feedback.html")
time.sleep(2)


def fill_form(name="", email="", mobile="", dept=None, gender=None, feedback=""):
    
    # clear fields
    driver.find_element(By.ID,"name").clear()
    driver.find_element(By.ID,"email").clear()
    driver.find_element(By.ID,"mobile").clear()
    driver.find_element(By.ID,"feedback").clear()

    # fill fields
    if name:
        driver.find_element(By.ID,"name").send_keys(name)

    if email:
        driver.find_element(By.ID,"email").send_keys(email)

    if mobile:
        driver.find_element(By.ID,"mobile").send_keys(mobile)

    select = Select(driver.find_element(By.ID,"department"))
    select.select_by_index(0)   # "Select Department"
    
    if dept:
        select.select_by_visible_text(dept)
# reset gender
    gender_buttons = driver.find_elements(By.NAME, "gender")
    for g in gender_buttons:
        driver.execute_script("arguments[0].checked = false;", g)

# then select if provided
    if gender:
        driver.find_element(By.XPATH,f"//input[@value='{gender}']").click()

    if feedback:
        driver.find_element(By.ID,"feedback").send_keys(feedback)


def submit_and_print():
    driver.find_element(By.ID,"submitBtn").click()
    time.sleep(1)
    alert = Alert(driver)
    print("ALERT:", alert.text)
    alert.accept()
    time.sleep(1)


# ✅ 1. VALID CASE
print("\n--- VALID TEST ---")
fill_form(
    name="Madhura",
    email="test@gmail.com",
    mobile="9876543210",
    dept="CSE",
    gender="Female",
    feedback="This system is very useful and helpful"
)
submit_and_print()


# ❌ 2. EMPTY NAME
print("\n--- EMPTY NAME ---")
fill_form(
    name="",
    email="test@gmail.com",
    mobile="9876543210",
    dept="CSE",
    gender="Female",
    feedback="This system is very useful and helpful"
)
submit_and_print()


# ❌ 3. INVALID EMAIL
print("\n--- INVALID EMAIL ---")
fill_form(
    name="Madhura",
    email="wrongemail",
    mobile="9876543210",
    dept="CSE",
    gender="Female",
    feedback="This system is very useful and helpful"
)
submit_and_print()


# ❌ 4. INVALID MOBILE
print("\n--- INVALID MOBILE ---")
fill_form(
    name="Madhura",
    email="test@gmail.com",
    mobile="12345",
    dept="CSE",
    gender="Female",
    feedback="This system is very useful and helpful"
)
submit_and_print()


# ❌ 5. NO DEPARTMENT
print("\n--- NO DEPARTMENT ---")
fill_form(
    name="Madhura",
    email="test@gmail.com",
    mobile="9876543210",
    dept=None,
    gender="Female",
    feedback="This system is very useful and helpful"
)
submit_and_print()


# ❌ 6. NO GENDER
print("\n--- NO GENDER ---")
fill_form(
    name="Madhura",
    email="test@gmail.com",
    mobile="9876543210",
    dept="CSE",
    gender=None,
    feedback="This system is very useful and helpful"
)
submit_and_print()


# ❌ 7. FEEDBACK LESS THAN 5 WORDS
print("\n--- SHORT FEEDBACK ---")
fill_form(
    name="Madhura",
    email="test@gmail.com",
    mobile="9876543210",
    dept="CSE",
    gender="Female",
    feedback="Good system only"
)
submit_and_print()


driver.quit()