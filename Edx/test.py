from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Khởi tạo trình duyệt Firefox
driver = webdriver.Chrome()

# Mở trang web
driver.get("https://www.edx.org/learn/how-to-learn/edx-how-to-learn-online?index=product&queryID=c50b981ae38c8a1423f0dbb23a2998ec&position=1&results_level=second-level-results&term=&objectID=course-0e575a39-da1e-4e33-bb3b-e96cc6ffc58e&campaign=How+to+Learn+Online&source=edX&product_category=course&placement_url=https%3A%2F%2Fwww.edx.org%2Fsearch")

# Chờ trang web tải hoàn thành
time.sleep(5)

# Lấy tất cả các thẻ a có class là "w-100 w-sm-auto"
instructor_cards = driver.find_elements(By.CSS_SELECTOR, "a.w-100.w-sm-auto")

# Duyệt qua từng thẻ và lấy nội dung của thẻ h3
for card in instructor_cards:
    instructor_name = card.find_element(By.TAG_NAME, "h3").text
    print(instructor_name)

# Đóng trình duyệt
driver.quit()
