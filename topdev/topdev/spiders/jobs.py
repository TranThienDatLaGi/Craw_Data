import scrapy
import json
from topdev.items import jobItems

class JobsSpider(scrapy.Spider):
    name = "jobs"
    allowed_domains = ["topdev.vn"]
    start_urls = ["https://topdev.vn/viec-lam-it?src=topdev.vn&medium=mainmenu"]

    def parse(self, response):
        links = response.xpath('//a[@class="block h-[7.5rem] w-[10rem]"]/@href').getall()
        print(links)
        for link in links:
            yield scrapy.Request(response.urljoin(link), callback=self.parse_detail)

    def parse_detail(self, response):
        item = jobItems()
        item['Link'] = response.url
        item['JobTitle'] = response.xpath('//h1[@class="text-2xl font-bold text-black"]/text()').get()
        item['CompanyName'] = response.xpath('//p[@class="my-1 line-clamp-1 text-base font-bold text-gray-500"]/text()').get()
        item['Address'] = response.xpath('//div[@class="w-11/12"]/text()').get()
        # item['Description'] = response.xpath('//div[@class="line-clamp-1"]/text()').get()
        # item['Requirement'] = response.xpath('//span[@class="date"]/text()').get()
        # item['Benefit'] = response.xpath('//span[@class="date"]/text()').get()
        para = response.xpath('//div[@class="prose max-w-full text-sm text-black lg:text-base"]/ul/li/span/text()').getall()
        item['Description']=response.xpath('//div[@id="JobDescription"]/div[1]/div/ul/li/span/text()').getall()
        item['Requirement']=response.xpath('//div[@id="JobDescription"]/div[2]/div/ul/li/span/text()').getall()
        item['Benefit']=response.xpath('//div[@id="JobDescription"]/div[3]/div/ul/li/text()').getall()
        
        
        
        # div[1] là thẻ div thứ 1
        # div[2] là thẻ div thứ 2
        # div[3] là thẻ div thứ 3, Nội dung trong div[3] nằm trong thẻ li chứ không nằm trong thẻ span
        yield item
        # Mở hoặc tạo file JSON để ghi dữ liệu vào
        with open('output.json', 'a', encoding='utf-8') as json_file:
            # Ghi item vào file JSON
            json.dump(dict(item), json_file, ensure_ascii=False, indent=4)
            json_file.write('\n')

