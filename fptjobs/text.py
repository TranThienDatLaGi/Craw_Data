from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
# Khởi tạo trình duyệt
driver = webdriver.Chrome()

# Mở URL
driver.get("https://fptjobs.com/chuyen-vien-kinh-doanh-khach-hang-doanh-nghiep-17844")

# Tìm phần tử chứa toàn bộ nội dung công việc
main_content_body = driver.find_element(By.XPATH, '//div[@class="main--content--body"]')

# Tìm tất cả các thẻ h4 trong phần main--content--body
h4_elements = main_content_body.find_elements(By.TAG_NAME, 'h4')

# Khởi tạo danh sách để lưu trữ dữ liệu
data = []
# Lặp qua các thẻ h4
for h4_element in h4_elements:
                    job_title = h4_element.text
                    li_elements = h4_element.find_elements(By.XPATH, './following-sibling::ul[1]/li')
                    paragraphs = []
                    for li in li_elements:
                        # Thử tìm phần tử <span> trong phần tử <li>
                        try:
                            paragraph_span = li.find_element(By.TAG_NAME, 'span')
                            paragraph_text = paragraph_span.text.strip()
                            paragraphs.append(paragraph_text)
                        except NoSuchElementException:
                            # Nếu không tìm thấy phần tử <span>, bỏ qua và in thông báo lỗi
                            print("Không tìm thấy phần tử <span> trong phần tử <li>")
                    if paragraphs:
                        data.append({"job_title": job_title, "text": paragraphs})

            
                
if not data:  
                for h4_element in h4_elements:
                    job_title = h4_element.text
                    p_elements = h4_element.find_elements(By.XPATH, 'following-sibling::ul/li/p')
                    paragraphs = [p.text.strip() for p in p_elements]
                    if paragraphs:
                        data.append({"text": paragraphs})
                    
if not data:  
                for h4_element in h4_elements:
                    job_title = h4_element.text
                    p_elements = h4_element.find_elements(By.XPATH, 'following-sibling::ul/li')
                    paragraphs = [p.text.strip() for p in p_elements]
                    if paragraphs:
                        data.append({"text": paragraphs})
# Đóng trình duyệt
driver.quit()

# In ra dữ liệu
for item in data:
    print(item)
