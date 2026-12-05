---
title: "DeviceMaterial"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-data-devicematerial-0000002236201274
fileName: agc-help-publish-api-data-devicematerial-0000002236201274
lang: cn
section: "上架分发与运营 > Connect API > Connect API > Publishing API参考 > 数据模型"
updated: "2026-11-12 03:28:01"
---
# DeviceMaterial

| 参数名称 | 必选（M）/可选（O） | 类型 | 参数说明 |
| --- | --- | --- | --- |
| deviceType | M | Integer | 设备类型。 取值范围： 4：手机5：平板8：智慧屏12：智能手表14：运动手表19：PC/2in1 |
| appIcon | O | String(300) | 应用图标下载地址。 注意： 作为输入参数是相对地址，作为查询结果是完整地址。 |
| screenShots | O | List<String(300)> | 应用截屏地址。 多个地址以英文逗号隔开，最多不超过10个地址，最少不少于3个地址。 注意： 作为输入参数是相对地址，作为查询结果是完整地址。 |
| banner | O | String(300) | 高清大图地址。 注意： 作为输入参数是相对地址，作为查询结果是完整地址。 |
| showType | O | Integer | 截图展现方式。 取值范围： 0：竖屏1：横屏 |
| introVideos | O | List<String(300)> | 介绍视频。 Json字符串格式，含有**videoUrl**、**frameUrl**两个字段，数组长度最多5个。 示例："introVideos": ["{\"frameUrl\":\"https://**.cn:18445/FileServer/D11.jpeg\",\"videoUrl\":\"https://*.*.cn:18445/82C.mp4\"}" ] |
| rcmdVideos | O | List<String(300)> | 推荐视频。 Json字符串格式，含有**videoUrl**、**frameUrl**两个字段。数组长度最多5个。 示例："rcmdVideos": ["{\"frameUrl\":\"https://*.*.cn:18445/5D7.jpeg\",\"videoUrl\":\"https://*.*.cn:18445/97A.mp4\"}" |
| promoGraphics | O | List<String(300)> | 宣传图片地址。 多个地址以英文逗号隔开，最多不超过10个地址。 注意： 作为输入参数是相对地址，作为查询结果是完整地址。 对于智慧屏设备，该字段返回的是推荐图片信息，即通过更新应用文件信息接口传入的[rcmdPicList](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-publish-api-app-file-info-update-0000002236041430#ZH-CN_TOPIC_0000002793373535__zh-cn_topic_0000002081944234_p1920617394533)。 |
| rcmdPics | O | String(2560) | 推荐图片地址。 多个地址以英文逗号隔开，最多不超过10个地址。 |
| videoShowType | O | Integer | 视频展现方式。 取值范围： 0：竖屏1：横屏 |
