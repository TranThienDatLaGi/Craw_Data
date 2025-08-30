from selenium import webdriver
from selenium.webdriver.common.by import By

# Khởi tạo trình duyệt Chrome
driver = webdriver.Chrome()

# Mở trang web
driver.get("https://edumall.vn/danh-muc")
driver.implicitly_wait(10)  # Đợi tối đa 10 giây để trang web tải hoàn thành

# Tìm tất cả các div có id là "emCatCard" bằng XPath
divs = driver.find_elements(By.XPATH, '//div[@id="emCatCard"]')

# Duyệt qua từng div và trích xuất đường link (href) từ thẻ <a> bên trong
for div in divs:
    # Trích xuất đường link (href) từ thẻ <a> bên trong div
    href = div.find_element(By.TAG_NAME, "a").get_attribute("href")
    print("Link:", href)
    
    # Trích xuất nội dung của thẻ <h2> từ div
    interest_tag_name = div.find_element(By.XPATH, './/h2[@id="interestTagName"]').text
    print("Interest Tag Name:", interest_tag_name)

# Đóng trình duyệt
driver.quit()
