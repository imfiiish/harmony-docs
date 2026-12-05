---
title: "Publishing API更新应用软件包信息返回204144693如何解决"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-appgallery-74
fileName: faqs-appgallery-74
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 应用市场服务（AppGallery Kit）"
updated: "2026-10-27 03:02:35"
---
# Publishing API更新应用软件包信息返回204144693如何解决

#### 问题现象

- 问题1：调用Publishing API的更新应用软件包信息接口将上传的软件包绑定至应用时，返回报错：
  ```
  [204144693]:[AMIS] add app package failed, additional msg is [0x0c3c0063:pkg type not match with objectId suffix]
  ```
- 问题2：调用Publishing API的提交发布接口将上传的软件包绑定至应用时，返回报错：
  ```
  [204144660]:[cds]submit failed, additional msg is [registeredIdType and registeredIdNumber can not be null.]"}]
  ```

#### 解决方案

- 问题1：该报错表示调用更新应用软件包信息接口时的请求参数Body里面的fileName的文件后缀名填写有误，需要检查请求参数的fileName是否是以.app为后缀，如果不是需要修改为实际上传的.app为后缀的应用软件包名。
- 问题2：该报错表示调用更新应用基本信息时，请求参数Body中未上传“registeredIdType”和“registeredIdNumber”即备案的“主办单位类型”和“主办单位证件号”，需要在完成备案后提交这两个参数。
