---
title: "制作标签"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-by-harmonyoslabel-touch-scan-makelabel-0000002444072097
fileName: agc-help-by-harmonyoslabel-touch-scan-makelabel-0000002444072097
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 近场服务 > 标签场景 > 碰扫合一"
updated: "2026-10-09 13:46:32"
---
# 制作标签

“碰扫合一”标签制作分为[NFC标签烧录](#section2362204119448)和[HarmonyOS标签数据下载及设计](#section2359405496)。

#### NFC标签烧录

获取“NFC标签烧录”，并将数据烧录进碰一碰物料。

#### 获取NFC标签数据

1. 在标签服务的“HarmonyOS标签”列表中，对已生效的碰扫合一标签点击 “查看”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/XWgAKZysTlOSSMVl4g9P0w/zh-cn_image_0000002748609173.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E7DCE4E3CCDC40CEFFF9213D240982DBDF510675B85A37E15009697CA7CC0AA)
2. 进入“标签详情”页面，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/1qx3-J4SQVS5rPMmf2WLQg/zh-cn_image_0000002748529093.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=621B4CC564EBF67F618C0D786D1A604913344FD48ED0A64B233F15B1A9E826B3)，获取NFC标签数据。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/WE-Y3mqIR7q2_QI8faaq-A/zh-cn_image_0000002719089194.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACEE146E3552BCB0F27BC9AAFEE012F345E9EB1A490311B98EE9CA4491000863)

#### 烧录NFC标签

为确保烧录质量，建议NFC芯片存储≥500字节，如NTAG215、NTAG216标签。

1. 申请获取标签烧录工具。
  发送申请邮件至agconnect@huawei.com获取。
  - 邮件主题：【碰一碰标签烧录工具申请】
  - 邮件内容：
    - Developer ID：
    - APP ID：
    - 开发者名称：
    - 应用/元服务名称：
    - 使用场景简述：
    Developer ID和APP ID的获取方法请参见[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)。
2. 安装烧录工具。
  准备一台Android手机，安装烧录工具。
3. 烧录NFC标签数据。
  1. 打开烧录工具，在对应位置填入内容。
    - 标签内容：填入NFC标签数据。
    - 自定义Uri、额外包名：若需兼容其他自定义软件包，可配置自定义Uri及额外包名。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/bHNgYNjMT6qE3oKANKZDww/zh-cn_image_0000002719089192.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=6BD4098827A9F7DFBAF7C5EA9BB5A3A7AE21AB4BD691386135EF2B5A65D1703D)
  2. 将标签物料贴近手机NFC感应区域，点击“写入标签”，等待提示“已成功写入标签”即可使用HarmonyOS 5设备验证碰一碰体验。

#### HarmonyOS标签数据下载及设计

下载“HarmonyOS标签”，并结合使用场景将HarmonyOS标签图案与碰一碰物料进行结合设计。

1. 在标签服务的“HarmonyOS标签”列表中，对已生效的碰扫合一标签点击“查看”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/u3SQiHmWQtmZybDEORoukw/zh-cn_image_0000002748529095.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=0763738356F2E7140C872938D52B6E5DE2238F1AD8517CA117B89DF2A27A8246)
2. 进入“标签详情”页面，点击“下载”按钮，可获取HarmonyOS标签的高清图案，并将HarmonyOS标签图案与碰一碰物料进行结合设计。
  请确保图案直径不小于37mm，以获得良好的扫一扫体验。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/364iYWaCSHikmIjJ5nMPFQ/zh-cn_image_0000002718929272.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=FBD62C40A56875AEC2C8B8AD395675ED697993FC8434D945DCBDBDFD40A2FB50)
