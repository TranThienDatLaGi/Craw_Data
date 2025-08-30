import scrapy

class jobItems(scrapy.Item):
    Link= scrapy.Field()
    JobTitle= scrapy.Field()
    Address= scrapy.Field()
    Description= scrapy.Field()
    Requirement= scrapy.Field()
    Benefit= scrapy.Field()
    
    CompanyName= scrapy.Field()



