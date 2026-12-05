---
title: "DeviceMaterial"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-test-api-data-devicematerial-0000002237336492
fileName: agc-help-test-api-data-devicematerial-0000002237336492
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Testing API参考 > 数据模型"
updated: "2026-10-09 13:46:52"
---
# DeviceMaterial

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| deviceType | M | Integer | 设备类型。 取值范围： 4：手机5：平板12：智能手表14：运动手表 |
| appIcon | O | String(300) | 应用图标下载地址。 不少于1个字符，否则应用信息不完整。 注意： 作为输入参数是相对地址，作为查询结果是完整地址。 |
| screenShots | O | List<String(300)> | 应用截屏地址。 不少于1个字符，否则应用信息不完整。 多个地址以英文逗号隔开，最多不超过10个地址，最少不少于3个地址。 注意： 作为输入参数是相对地址，作为查询结果是完整地址。 |
| showType | O | Integer | 截图展现方式。 取值范围： 0：竖屏1：横屏 |
| promoGraphics | O | List<String(300)> | 宣传图片地址。 多个地址以英文逗号隔开，最多不超过10个地址。 注意： 作为输入参数是相对地址，作为查询结果是完整地址。 |
