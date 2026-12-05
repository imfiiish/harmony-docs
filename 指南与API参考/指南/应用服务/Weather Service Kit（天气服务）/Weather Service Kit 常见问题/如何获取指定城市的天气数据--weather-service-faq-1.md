---
title: "如何获取指定城市的天气数据"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/weather-service-faq-1
fileName: weather-service-faq-1
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Weather Service Kit（天气服务） > Weather Service Kit 常见问题"
updated: "2026-11-30 07:07:20"
---
# 如何获取指定城市的天气数据

先调用[getAddressesFromLocationName](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagergetaddressesfromlocationname-1)方法获取指定城市的经纬度信息，然后根据返回的经纬度数据调用[getWeather](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/weather-service-weatherservice#weatherservicegetweather)方法获取天气数据。
