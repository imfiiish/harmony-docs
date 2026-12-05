---
title: "http网络连接中的通用知识"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-network-6
fileName: faqs-network-6
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 网络 > 网络（Network）"
updated: "2026-10-27 03:22:19"
---
# http网络连接中的通用知识

http请求需要申请ohos.permission.INTERNET权限，其错误码参考文档：[错误码合集](https://curl.se/libcurl/c/libcurl-errors.html)。

常用的请求方式为GET、POST，请求成功时，返回的业务数据在data.result中，cookie信息则在data.cookies中，更改字符集方法为：在请求头head中添加参数为

```
'Content-Type': "application/json; charset=UTF-8"
```

其请求网页时，如果返回的数据为超长文本内容，console.log无法正确输出。

**参考链接**

[@ohos.net.http (数据请求)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-http)
