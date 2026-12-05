---
title: "设置数据处理位置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/liveview-data-process
fileName: liveview-data-process
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Live View Kit（实况窗服务） > 开发准备"
updated: "2026-11-30 07:08:09"
---
# 设置数据处理位置

若开发者要[通过Push Kit更新实况窗](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/liveview-update-by-push)，需要设置默认数据处理位置为“中国”，否则可能导致推送消息无法正常下发，从而影响通过Push Kit更新实况窗的功能。

在“项目设置 > 数据处理位置”页面设置数据处理位置，设置步骤如下：

1. 登录[AppGallery Connect](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html)，选择“开发与服务”。
2. 在项目列表中点击需要设置数据处理位置的项目。
3. 进入“项目设置 > 数据处理位置”页面，点击“管理”。
4. 在“是否已启用”栏勾选“中国”，并在“是否设为默认”栏将中国设置为默认数据处理位置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/VxCSqygeSvaJaUR6VjSgug/zh-cn_image_0000002797992794.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=2292AC895512DB247CAC173A0C037A6C96EA9544E9EEFC4DDB09C555913FF321)
5. 设置完成后，点击“保存”。

如果设置的数据处理位置与开发者的服务器位置不一致，或者设置的数据处理位置与应用所服务的用户所在地不一致，都会导致推送消息无法下发。
