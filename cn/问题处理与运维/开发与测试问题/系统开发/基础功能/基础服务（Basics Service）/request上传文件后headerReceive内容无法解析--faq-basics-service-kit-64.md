---
title: "request上传文件后headerReceive内容无法解析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faq-basics-service-kit-64
fileName: faq-basics-service-kit-64
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 基础功能 > 基础服务（Basics Service）"
updated: "2026-10-27 03:22:28"
---
# request上传文件后headerReceive内容无法解析

#### 问题现象

[request](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-request)上传文件后通过[on('headerReceive')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-request#onheaderreceive7)获取headerReceive内容：

```
{ "headers": {},"body": "{"code ":0,"msg ":"操作成功","data ":{"name ":"file.png ","url ":"","path ":""}}"}
```

使用JSON序列化解析，报错Error message:Unexpected Object in JSON：

```
let headerObject: RequestUploadHeaderInterface = JSON.parse(headersStr)
```

#### 解决方案

通过JSON校验工具可以看出，需要序列化的内容不是正规的JSON字符串，若在已知响应内容的情况下，通过属性名的字符串形式获取body对象的属性，再用JSON序列化，如：JSON.parse(headersStr["body"])。
