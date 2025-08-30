import scrapy
import json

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
        link=  response.url
        JobTitle = response.xpath('//h1[@class="text-2xl font-bold text-black"]/text()').get()
        CompanyName = response.xpath('//p[@class="my-1 line-clamp-1 text-base font-bold text-gray-500"]/text()').get()
        Address = response.xpath('//div[@class="w-11/12"]/text()').get()
        # item['Description'] = response.xpath('//div[@class="line-clamp-1"]/text()').get()
        # item['Requirement'] = response.xpath('//span[@class="date"]/text()').get()
        # item['Benefit'] = response.xpath('//span[@class="date"]/text()').get()
        paragraphs = response.xpath('//div[@class="prose max-w-full text-sm text-black lg:text-base"]/ul/li/span')
        hehe=response.xpath('//div[@class="prose max-w-full text-sm text-black lg:text-base"]').getall()
        
        mang=[]
        for x in hehe:
            linkne= x.xpath('/ul/li/span')
            mang.append(linkne);
            
        print('mang =',mang)
        Description = []
        for paragraph in paragraphs:
            paragraph_text = paragraph.xpath('string()').get()
            if paragraph_text:
                Description.append(paragraph_text.strip())
        
 
        # Mở hoặc tạo file JSON để ghi dữ liệu vào
        # with open('output.json', 'a', encoding='utf-8') as json_file:
        #     # Ghi item vào file JSON
        #     json.dump(dict(item), json_file, ensure_ascii=False, indent=4)
        #     json_file.write('\n')

