from typing import Iterable
import scrapy
from bs4 import BeautifulSoup
import json
from crawl_vnexpress.items import CrawlVnexpressItem

class GiaoducSpider(scrapy.Spider):
    name = "giaoduc"
    allowed_domains = ["vnexpress.net"]
    
    def start_requests(self):
        for p in range(1, 3):
            url = f"https://vnexpress.net/giao-duc-p{p}"
            yield scrapy.Request(url, callback=self.parse)
    
    def parse(self, response):
        links = response.xpath('//article[@class="item-news item-news-common thumb-left"]/h3[@class="title-news"]/a/@href').getall()
        for link in links:
            yield scrapy.Request(response.urljoin(link), callback=self.parse_detail)
    
    def parse_detail(self, response):
        item = CrawlVnexpressItem()
        item['Link'] = response.url
        item['Title'] = response.xpath('//h1/text()').get()
        item['Description'] = response.xpath('//p[@class="description"]/text()').get()
        item['Content'] = ' '.join(response.xpath('//p[@class="Normal"]/text()').getall())
        
        yield item
        
        # Writing to JSON file (ensure proper handling to avoid writing multiple times)
        with open('output.json', 'a', encoding='utf-8') as json_file:
            json.dump(dict(item), json_file, ensure_ascii=False)
            json_file.write('\n')
