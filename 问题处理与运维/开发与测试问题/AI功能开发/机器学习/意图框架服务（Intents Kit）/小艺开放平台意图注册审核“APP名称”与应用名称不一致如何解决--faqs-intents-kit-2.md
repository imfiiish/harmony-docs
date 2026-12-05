---
title: "小艺开放平台意图注册审核“APP名称”与应用名称不一致如何解决"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-intents-kit-2
fileName: faqs-intents-kit-2
lang: cn
section: "问题处理与运维 > 开发与测试问题 > AI功能开发 > 机器学习 > 意图框架服务（Intents Kit）"
updated: "2026-10-27 03:14:33"
---
# 小艺开放平台意图注册审核“APP名称”与应用名称不一致如何解决

#### 问题现象

开发者在小艺开放平台进行意图注册配置并提交审核，被告知意图注册审核后台识别的“APP名称”与该应用的实际名称不一致，如何修改？

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/9aXsq-XZTLmtbiwGcUCvRg/zh-cn_image_0000002658914055.png?HW-CC-KV=V1&HW-CC-Date=20261205T121450Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA2408C45F156AD202C7D65D1E521A5DEBEE190B946705C1443C14448C6255D2)

#### 背景知识

- Intents Kit（意图框架服务）是HarmonyOS级的意图标准体系，意图连接了应用/元服务内的业务功能。
- 开发者完成开发者测试后需在小艺开放平台进行意图注册配置并提交审核，审核通过后完成意图的正式上线。意图注册配置之前，APP需要先在HarmonyOS 开发者中心完成应用上架。

#### 问题定位

1. 检查代码工程：
  检查代码工程“AppScope/app.json5”文件中“app”内“label”字段对应的值（默认引用的为“AppScope/Resources/base/element/string.json”中name为“app_name”的value值），是否与应用名称一致，见下图字段。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/gZFggMsBSeStQDPvzXJ_DA/zh-cn_image_0000002658794103.png?HW-CC-KV=V1&HW-CC-Date=20261205T121450Z&HW-CC-Expire=31536000000&HW-CC-Sign=C029BD634D4B19AF4197B7136152CB104E1CC14BD6C3D73CD9309C58A10B50E4)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/cXz2LrF-Rbu5apNYtlN69g/zh-cn_image_0000002628394840.png?HW-CC-KV=V1&HW-CC-Date=20261205T121450Z&HW-CC-Expire=31536000000&HW-CC-Sign=723A4C16D5B883A9A688AAF2314BCCD7216C0F3977BD9812411972324B66F115)
  若不一致，则参考修改建议的步骤一和步骤二进行修改；若一致，执行下一步检查。
2. 检查意图注册提交时间：
  在小艺开放平台查看意图注册的提交时间，在应用市场查看包含正确“app_name”应用的上架完成时间。
  若意图注册提交时间早于应用上架时间，参考修改建议的步骤二进行修改。

#### 分析结论

在小艺开放平台提交意图注册后，会从已上架的应用中获取“APP名称”信息，审核时会核对该字段与应用名称是否一致，若不一致则需要提交人修改。

#### 修改建议

1. 修改“AppScope/app.json5”文件中“app”内“label”字段对应的值（默认引用的为“AppScope/Resources/base/element/string.json”中name为“app_name”的value值）为应用名称，重新打包应用上架。
2. 应用上架完成后，在小艺开放平台编辑已提交过的意图注册，参见意图框架上架配置指导，编辑保存后重新提交意图注册审核。
  必须是应用重新上架完成后，再重新提交意图注册审核。
