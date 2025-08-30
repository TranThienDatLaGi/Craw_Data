import scrapy
import pandas as pd
import json
class CourseSpiderSpider(scrapy.Spider):
    name = "course_spider"
    allowed_domains = ["coursera.org"]
    start_urls = ["https://coursera.org/courses"]

    def parse(self, response):
        course_max_page = response.xpath('//button[@aria-label="Go to last page"]/span/text()').extract()[0]

        for page in range(1, int(course_max_page) + 1):
            yield scrapy.Request(url=f"https://coursera.org/courses?page={page}", callback=self.crawl)
    def crawl(self, response):
        course_links = response.xpath('//a[@class="cds-119 cds-113 cds-115 cds-CommonCard-titleLink css-si869u cds-142"]/@href').extract()
        for course_link in course_links:
            yield scrapy.Request(url=f"https://coursera.org/"+ course_link, callback=self.crawl_course,meta={'course_link': course_link})
    def crawl_course(self, response):
        course_link = response.meta['course_link']
        course_titles = response.xpath('//div[@id="rendered-content"]/div/main/section[2]/div/div/div[1]/div[1]/section/h1/text()').get()
        course_learned = response.xpath('//li[@class="cds-9 css-0 cds-11 cds-grid-item cds-56 cds-64"]/div/div/div/p/span/span/text()').getall()
        course_links = f"https://coursera.org/"+ course_link
        course_skill_gains = response.xpath('//li[@class="css-0"]/span/a/text()').getall()
        data = {
                "course_title": course_titles,
                "course_learned": course_learned,
                "course_links": course_links,
                "course_skill_gains": course_skill_gains
            }
        with open('output.json', 'a', encoding='utf-8') as json_file:
                json.dump(data, json_file, ensure_ascii=False)
                json_file.write('\n')
        yield data
    