---
title: "MDM设置网络白名单功能异常"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-mdm-3
fileName: faqs-mdm-3
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 基础功能 > 企业设备管理（MDM）"
updated: "2026-10-27 03:22:18"
---
# MDM设置网络白名单功能异常

#### 问题现象

通过[addAllowedWifiList()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-enterprise-wifimanager#wifimanageraddallowedwifilist19)设置Wi-Fi白名单不生效。

#### 背景知识

MDM应用可以通过[addAllowedWifiList](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-enterprise-wifimanager#wifimanageraddallowedwifilist19)添加Wi-Fi白名单，Wi-Fi的ssid+BSSID作为参数传递，添加成功后当前设备仅允许连接该名单下的Wi-Fi。

以下情况下，调用本接口会报策略冲突：

- 已经通过setDisallowedPolicy接口禁用了设备Wi-Fi能力。通过setDisallowedPolicy解除Wi-Fi禁用后，可解除冲突。
- 已经通过addDisallowedWifiList接口添加了Wi-Fi禁用名单。通过removeDisallowedWifiList移除Wi-Fi禁用名单后，可解除冲突。

#### 问题定位

有问题的操作步骤如下：

1. 确保restrictions中启用Wi-Fi，wifiManager确保没有Disallowed和Allowed的Wi-Fi。
2. 使用addAllowedWifiList添加一个Wi-Fi白名单，其参数类似[{"ssid":"mate60","BSSID":"92:EF:1C:F1:21:81"}]，BSSID值在此处获取：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/tX94dZQ7RaO8EOu5uhGBMg/zh-cn_image_0000002633616294.png?HW-CC-KV=V1&HW-CC-Date=20261205T121441Z&HW-CC-Expire=31536000000&HW-CC-Sign=587EAAFCB163029CBB824F29BBD7CFE34D05E7EF4352C44FF755517921AFF478)
3. 设置后，Wi-Fi白名单未生效。

分析以上操作步骤，发现Wi-Fi白名单未生效的原因是**未正确传递BSSID值**。

BSSID的正确获取方法：

1. 打开“开发者选项”-->"开启wlan详细日志记录"：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/1dh7oqgXRIOAIXs1mPaxLQ/zh-cn_image_0000002633456400.png?HW-CC-KV=V1&HW-CC-Date=20261205T121441Z&HW-CC-Expire=31536000000&HW-CC-Sign=2DDCEA445EA7078C3F19835BB4BB2893F63D282291E1BB1806C8F8168124369E)
2. 查看BSSID：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/AueEJllfR--MI08v470jXA/zh-cn_image_0000002663855485.png?HW-CC-KV=V1&HW-CC-Date=20261205T121441Z&HW-CC-Expire=31536000000&HW-CC-Sign=77386E7BB369ED80C3C9DB004565E1873FA574ABA3E04436E3AE58182B3D8C5D)

#### 分析结论

1. BSSID比较隐晦，需要专门的指引，用户才能正确获取BSSID。
2. MAC和BSSID的格式类似，容易误用，导致功能不正常。

#### 修改建议

1. 正确获取BSSID。
2. addAllowedWifiList接口中，传递BSSID。
