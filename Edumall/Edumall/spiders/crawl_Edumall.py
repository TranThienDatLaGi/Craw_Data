import scrapy
from selenium import webdriver
from selenium.webdriver.common.by import By
import json
from unidecode import unidecode
import re

class CrawlEdumallSpider(scrapy.Spider):
    name = "crawl_Edumall"
    allowed_domains = ["edumall.vn"]
    # edumall
    def start_requests(self):
        yield scrapy.Request(url="https://edumall.vn/danh-muc", callback=self.parse)

    def parse(self, response):
        driver = webdriver.Chrome()
        driver.get(response.url)
        driver.implicitly_wait(10)
        divs = driver.find_elements(By.XPATH, '//div[@id="emCatCard"]')

        for div in divs:
            Category_URL = div.find_element(By.TAG_NAME, "a").get_attribute("href")
            Category = div.find_element(By.XPATH, './/h2[@id="interestTagName"]').text

            yield scrapy.Request(url=response.urljoin(Category_URL), callback=self.parse_courses, meta={'Category': Category})

        driver.quit()

    @staticmethod
    def chuyen_doi_chuoi(chuoi):
        # Chuyển đổi các ký tự sang chữ thường và loại bỏ ký tự có dấu
        chuoi = unidecode(chuoi.lower())
        
        # Loại bỏ các ký tự không mong muốn và thay thế bằng dấu gạch ngang
        chuoi = re.sub(r'[^a-z0-9]+', '-', chuoi)
        
        # Loại bỏ dấu gạch ngang ở đầu và cuối chuỗi nếu có
        chuoi = chuoi.strip('-')
        
        return chuoi
    
    def parse_courses(self, response):
        Category = response.meta['Category']
        Course = []

        for i in range(1, 16):  # Loop over range 1 to 15
            Title = response.xpath(f'//div[@id="emCatCrsCardRsv{i}"]/button/div[2]/h6/text()').get()
            Introduction = response.xpath(f'normalize-space(//div[@id="emCatCrsCardRsv{i}"]/button/div[2]/p/text())').get()
            Teacher = response.xpath(f'//div[@id="emCatCrsCardRsv{i}"]/button/div[2]/div[2]/text()').get()
            Price_root = response.xpath(f'//div[@id="emCatCrsCardRsv{i}"]/button/div[2]/div[3]/p[2]/text()').get()
            Price_sale = response.xpath(f'//div[@id="emCatCrsCardRsv{i}"]/button/div[2]/div[3]/p[1]/text()').get()
            root=int(Price_root.replace(',', ''))
            sale=int(Price_sale.replace(',', ''))
            url_c = self.chuyen_doi_chuoi(Title)  # Use self to call the static method
            if not Price_root:  # Check if Price_root is None
                Course.append({
                    'Link': 'https://edumall.vn/khoa-hoc/'+url_c,  # Added missing comma
                    'Title': Title,
                    'Introduction': Introduction,
                    'Teacher': Teacher,
                    'Price': Price_sale,  # Combine Price_root and Price_sale into a single key
                })
            else:
                Course.append({
                    'Link': 'https://edumall.vn/khoa-hoc/'+url_c,  # Added missing comma
                    'Title': Title,
                    'Introduction': Introduction,
                    'Teacher': Teacher,
                    'Price_root': root,
                    'Price_sale': sale
                })

        result = {
            "Category_URL": response.url,
            "Category": Category,
            "Course": Course,
        }
        with open('output1.json', 'a', encoding='utf-8') as json_file:
            json.dump(result, json_file, ensure_ascii=False)
            json_file.write('\n')
        
        yield result  # Yielding the result after processing all courses
