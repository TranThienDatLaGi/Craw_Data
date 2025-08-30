from selenium import webdriver
from selenium.webdriver.common.by import By
import scrapy
import json
import time
from selenium.common.exceptions import NoSuchElementException
class FptSpider(scrapy.Spider):
    name = "FPT"
    allowed_domains = ["fptjobs.com"]
    start_urls = ["https://fptjobs.com/tuyen-dung"]

    def parse(self, response):
        driver = webdriver.Chrome()
        driver.get(response.url)
        hrefs = []
        scroll_count = 0 

        try:
            while True:
                driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                time.sleep(2)
                elements = driver.find_elements(By.XPATH, '//a[@class="job__href"]')
                hrefs.extend(element.get_attribute("href") for element in elements)
                scroll_count += 1

                if scroll_count >= 5: 
                    break
        finally:
            for href in hrefs:
                yield scrapy.Request(url=response.urljoin(href), callback=self.parse_courses)
            driver.quit()   

    def parse_courses(self, response):
        driver = webdriver.Chrome()
        driver.get(response.url)
        try:
            main_content_head = driver.find_element(By.XPATH, '//div[@class="main--content--head"]')
            vitri_elements = main_content_head.find_elements(By.XPATH, './h3')
            vitri = ' '.join([element.text for element in vitri_elements])
            
            main_content_subhead = driver.find_element(By.XPATH, '//div[@class="main--content--subhead"]')
            li_elements = main_content_subhead.find_elements(By.XPATH, './ul/li')
            
            info = []
            for li in li_elements:
                icon_class = li.find_element(By.CSS_SELECTOR, 'i').get_attribute('class')
                strong_text = li.find_element(By.CSS_SELECTOR, 'strong').text
                info.append({'icon_class': icon_class, 'text': strong_text})

            soluong = info[0]['text']
            loaihinh = info[1]['text']
            donvi = info[2]['text']
            mucluong = info[3]['text']
            hannophoso = info[4]['text']
            
            main_content_body = driver.find_element(By.XPATH, '//div[@class="main--content--body"]')
            h4_elements = main_content_body.find_elements(By.TAG_NAME, 'h4')
            data = []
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
            
            
            
            contact_info = driver.find_element(By.CLASS_NAME, 'main--content--foot')
            contact_rows = contact_info.find_elements(By.XPATH, './table/tbody/tr')
            contact_details = []
            for row in contact_rows:
                td_elements = row.find_elements(By.TAG_NAME, 'td')
                if len(td_elements) >= 2:
                    detail_name = td_elements[0].text.strip()
                    detail_value = td_elements[1].text.strip()
                    contact_details.append({'name': detail_name, 'value': detail_value})
                    
            thongtin=contact_details[0]['value']
            email=contact_details[1]['value']
            phonecodinh=contact_details[2]['value']
            phonedidong=contact_details[3]['value']
            
            thongtinlienhe={
                "Thông tin liên hệ: ": thongtin,
                "Email: ":email,
                "Điện thoại cố định: ":phonecodinh,
                "Điện thoại di động: ":phonedidong
            }

            # Tạo dictionary chứa các thông tin
            result = {
                "Link": response.url,
                "Vị trí tuyển dụng": vitri,
                "Số lượng": soluong,
                "Loại hình": loaihinh,
                "Đơn vị": donvi,
                "Mức lương": mucluong,
                "Hạn nộp hồ sơ": hannophoso,
                "Chi tiết công việc": data[0]['text'],
                "Yêu cầu công việc": data[1]['text'],
                "Quyền lợi": data[2]['text'],
                "Thông tin liên hệ": thongtinlienhe
            }

            # Lưu thông tin vào file JSON
            with open('output.json', 'a', encoding='utf-8') as json_file:
                json.dump(result, json_file, ensure_ascii=False)
                json_file.write('\n')

            # Trả về kết quả
            yield result
        finally:
            driver.quit()
