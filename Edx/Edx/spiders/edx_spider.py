import scrapy
from selenium import webdriver
from selenium.webdriver.common.by import By
import json
import time

class EdxSpiderSpider(scrapy.Spider):
    name = "edx_spider"
    allowed_domains = ["www.edx.org"]

    def start_requests(self):
        for page in range(1, 10):  # Changed range to include at least one page (1, 2) instead of (1, 1)
            yield scrapy.Request(url=f"https://www.edx.org/search?tab=course&page={page}", callback=self.parse)

    @staticmethod
    def get_substring_after_colon(input_string):
        parts = input_string.split(":")
        if len(parts) > 1:
            return ":".join(parts[1:]).strip()
        else:
            return None

    @staticmethod
    def get_substring_before_colon(input_string):
        parts = input_string.split(':')
        return parts[0].strip()

    def parse(self, response):
        driver = webdriver.Chrome()
        driver.get(response.url)
        elements = driver.find_elements(By.XPATH, '//a[@class="base-card-link"]')
        hrefs = [element.get_attribute("href") for element in elements]

        for href in hrefs:
            yield scrapy.Request(url=response.urljoin(href), callback=self.parse_courses)
        driver.quit()

    def parse_courses(self, response):
        link = response.url
        title = self.get_substring_after_colon(response.xpath("//h1/text()").get())  # Added "self."
        school = self.get_substring_before_colon(response.xpath("//h1/text()").get())  # Added "self."
        about = response.xpath('//div[@class="mt-2 lead-sm html-data"]/p/text()').getall()
        will_learn = response.xpath('//div[@class="mt-2 html-data"]/ul/li/text()').getall()
        price = response.xpath('//p[@class="comparison-item"]/text()').get()
        teacher = []
        driver = webdriver.Chrome()
        driver.get(response.url)
        time.sleep(5)
        instructor_cards = driver.find_elements(By.CSS_SELECTOR, "a.w-100.w-sm-auto")
        for card in instructor_cards:
            instructor_name = card.find_element(By.TAG_NAME, "h3").text
            teacher = instructor_name
        driver.quit()

        result = {
            "link": link,
            "title": title,
            "school": school,
            "about": about,
            "will_learn": will_learn,
            "teacher": teacher,
            "price": price,
        }
        with open('output.json', 'a', encoding='utf-8') as json_file:
            json.dump(result, json_file, ensure_ascii=False)
            json_file.write('\n')

        yield result
