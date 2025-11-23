# # -*- coding: utf-8 -*-

# 数据爬取文件

import scrapy
import pymysql
import pymssql
from ..items import HotelinfoItem
import time
from datetime import datetime,timedelta
import datetime as formattime
import re
import random
import platform
import json
import os
import urllib
from urllib.parse import urlparse
import requests
import emoji
import numpy as np
from DrissionPage import Chromium
import pandas as pd
from sqlalchemy import create_engine
from selenium.webdriver import ChromeOptions, ActionChains
from scrapy.http import TextResponse
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import pandas as pd
from sqlalchemy import create_engine
from selenium.webdriver import ChromeOptions, ActionChains
from scrapy.http import TextResponse
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
# 酒店信息
class HotelinfoSpider(scrapy.Spider):
    name = 'hotelinfoSpider'
    spiderUrl = 'https://m.ctrip.com/restapi/soa2/21881/json/HotelSearch?testab=8ea139a51b2d6353315dae701b0098563a99872d5e8b221c4e64d5fcda0ce4a7'
    start_urls = spiderUrl.split(";")
    protocol = ''
    hostname = ''
    realtime = False


    def __init__(self,realtime=False,*args, **kwargs):
        super().__init__(*args, **kwargs)
        self.realtime = realtime=='true'

    def start_requests(self):

        plat = platform.system().lower()
        if not self.realtime and (plat == 'linux' or plat == 'windows'):
            connect = self.db_connect()
            cursor = connect.cursor()
            if self.table_exists(cursor, '9h5d5lh2_hotelinfo') == 1:
                cursor.close()
                connect.close()
                self.temp_data()
                return
        pageNum = 1 + 1

        for url in self.start_urls:
            if '{}' in url:
                for page in range(1, pageNum):

                    next_link = url.format(page)
                    yield scrapy.Request(
                        url=next_link,
                        callback=self.parse
                    )
            else:
                yield scrapy.Request(
                    url=url,
                    callback=self.parse
                )

    # 列表解析
    def parse(self, response):
        _url = urlparse(self.spiderUrl)
        self.protocol = _url.scheme
        self.hostname = _url.netloc
        plat = platform.system().lower()
        if not self.realtime and (plat == 'linux' or plat == 'windows'):
            connect = self.db_connect()
            cursor = connect.cursor()
            if self.table_exists(cursor, '9h5d5lh2_hotelinfo') == 1:
                cursor.close()
                connect.close()
                self.temp_data()
                return
        data = json.loads(response.body)
        try:
            list = data["Response"]["hotelList"]["list"]
        except:
            pass
        for item in list:
            fields = HotelinfoItem()


            try:
                fields["hotelname"] = emoji.demojize(self.remove_html(str( item["base"]["hotelName"] )))

            except:
                pass
            try:
                fields["imgurl"] = emoji.demojize(self.remove_html(str('https:'+ item["picture"]["list"][0] )))

            except:
                pass
            try:
                fields["nowprice"] = float( item["money"]["price"])
            except:
                pass
            try:
                fields["preprice"] = float( item["money"]["priceDelete"])
            except:
                pass
            try:
                fields["score"] = float( item["score"]["number"])
            except:
                pass
            try:
                fields["scoredesc"] = emoji.demojize(self.remove_html(str( item["score"]["desc"] )))

            except:
                pass
            try:
                fields["cityname"] = emoji.demojize(self.remove_html(str( item["position"]["cityName"] )))

            except:
                pass
            try:
                fields["address"] = emoji.demojize(self.remove_html(str( item["position"]["address"] )))

            except:
                pass
            try:
                fields["commentnum"] = int( item["comment"]["content"].replace(',','').replace('条点评',''))
            except:
                pass
            try:
                fields["tagname"] = emoji.demojize(self.remove_html(str( item["base"]["tags"][0] )))

            except:
                pass
            try:
                fields["detailurl"] = emoji.demojize(self.remove_html(str('https://hotels.ctrip.com/hotels/detail/?hotelId='+str( item["base"]["hotelId"]) )))

            except:
                pass
            yield fields

    # 详情解析
    def detail_parse(self, response):
        fields = response.meta['fields']
        return fields

    # 数据清洗
    def pandas_filter(self):
        engine = create_engine('mysql+pymysql://root:123456@localhost/spider9h5d5lh2?charset=UTF8MB4')
        df = pd.read_sql('select * from hotelinfo limit 50', con = engine)

        # 重复数据过滤
        df.duplicated()
        df.drop_duplicates()

        #空数据过滤
        df.isnull()
        df.dropna()

        # 填充空数据
        df.fillna(value = '暂无')

        # 异常值过滤

        # 滤出 大于800 和 小于 100 的
        a = np.random.randint(0, 1000, size = 200)
        cond = (a<=800) & (a>=100)
        a[cond]

        # 过滤正态分布的异常值
        b = np.random.randn(100000)
        # 3σ过滤异常值，σ即是标准差
        cond = np.abs(b) > 3 * 1
        b[cond]

        # 正态分布数据
        df2 = pd.DataFrame(data = np.random.randn(10000,3))
        # 3σ过滤异常值，σ即是标准差
        cond = (df2 > 3*df2.std()).any(axis = 1)
        # 不满⾜条件的⾏索引
        index = df2[cond].index
        # 根据⾏索引，进⾏数据删除
        df2.drop(labels=index,axis = 0)

    # 去除多余html标签
    def remove_html(self, html):
        if html == None:
            return ''
        pattern = re.compile(r'<[^>]+>', re.S)
        return pattern.sub('', html).strip()

    # 数据库连接
    def db_connect(self):
        type = self.settings.get('TYPE', 'mysql')
        host = self.settings.get('HOST', 'localhost')
        port = int(self.settings.get('PORT', 3306))
        user = self.settings.get('USER', 'root')
        password = self.settings.get('PASSWORD', '123456')

        try:
            database = self.databaseName
        except:
            database = self.settings.get('DATABASE', '')

        if type == 'mysql':
            connect = pymysql.connect(host=host, port=port, db=database, user=user, passwd=password, charset='utf8')
        else:
            connect = pymssql.connect(host=host, user=user, password=password, database=database)
        return connect

    # 断表是否存在
    def table_exists(self, cursor, table_name):
        cursor.execute("show tables;")
        tables = [cursor.fetchall()]
        table_list = re.findall('(\'.*?\')',str(tables))
        table_list = [re.sub("'",'',each) for each in table_list]

        if table_name in table_list:
            return 1
        else:
            return 0

    # 数据缓存源
    def temp_data(self):

        connect = self.db_connect()
        cursor = connect.cursor()
        sql = '''
            insert into `hotelinfo`(
                id
                ,hotelname
                ,imgurl
                ,nowprice
                ,preprice
                ,score
                ,scoredesc
                ,cityname
                ,address
                ,commentnum
                ,tagname
                ,detailurl
            )
            select
                id
                ,hotelname
                ,imgurl
                ,nowprice
                ,preprice
                ,score
                ,scoredesc
                ,cityname
                ,address
                ,commentnum
                ,tagname
                ,detailurl
            from `9h5d5lh2_hotelinfo`
            where(not exists (select
                id
                ,hotelname
                ,imgurl
                ,nowprice
                ,preprice
                ,score
                ,scoredesc
                ,cityname
                ,address
                ,commentnum
                ,tagname
                ,detailurl
            from `hotelinfo` where
                `hotelinfo`.id=`9h5d5lh2_hotelinfo`.id
            ))
            order by rand()
            limit 50;
        '''

        cursor.execute(sql)
        connect.commit()
        connect.close()
