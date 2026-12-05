---
title: "FAQ"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-location-sense-faq-0000002349181496
fileName: agc-help-location-sense-faq-0000002349181496
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 近场服务"
updated: "2026-10-09 13:46:05"
---
# FAQ

#### 创建近场服务时提示无意图可选，如何解决

当您创建近场服务选择意图名称时，如果提示您暂无意图可选，请检查工程配置文件（#PROJECT_HOME/entry/src/main/resources/base/profile/insight_intent.json）中是否注册需要使用的意图。如果未配置意图，请参考[意图开发说明](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-insight-config-poi-0000002349175932)正确配置和调用意图。

#### 创建近场服务时提示意图特性需申请发布，如何解决

当您创建近场服务选择首次使用的意图时，若意图下未能正常展示支持的特性，您可发送邮件反馈给华为运营人员，申请发布该特性，华为方收到邮件后，将在15个工作日进行处理，并邮件告知您处理结果。

反馈邮件格式要求如下：

| 邮箱地址 | 邮件标题 | 邮件内容 |
| --- | --- | --- |
| [agconnect@huawei.com](mailto:agconnect@huawei.com) | 位置推特性未发布问题 | 需包含以下信息： **应用名称** **APP ID**：获取方法请参见[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。 **意图名称** **页面问题截图**。示例如下： ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/nkNfLArIQ7CT7445BWaMYw/zh-cn_image_0000002719090144.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E4C3B305870B0F680DF31AF8B77846CA5C4B77D4A23EA6F642C6EADCAB25EA9) |
