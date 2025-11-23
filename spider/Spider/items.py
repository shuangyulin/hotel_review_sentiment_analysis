# 数据容器文件

import scrapy

class SpiderItem(scrapy.Item):
    pass

class HotelinfoItem(scrapy.Item):
    # 酒店名称
    hotelname = scrapy.Field()
    # 图片
    imgurl = scrapy.Field()
    # 现价
    nowprice = scrapy.Field()
    # 原价
    preprice = scrapy.Field()
    # 评分
    score = scrapy.Field()
    # 评价
    scoredesc = scrapy.Field()
    # 城市
    cityname = scrapy.Field()
    # 地址
    address = scrapy.Field()
    # 点评数
    commentnum = scrapy.Field()
    # 标签信息
    tagname = scrapy.Field()
    # 详情地址
    detailurl = scrapy.Field()

