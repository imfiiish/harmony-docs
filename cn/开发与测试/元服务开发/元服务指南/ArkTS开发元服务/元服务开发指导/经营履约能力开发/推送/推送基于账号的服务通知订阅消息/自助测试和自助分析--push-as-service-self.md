---
title: "自助测试和自助分析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/push-as-service-self
fileName: push-as-service-self
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ArkTS开发元服务 > 元服务开发指导 > 经营履约能力开发 > 推送 > 推送基于账号的服务通知订阅消息"
updated: "2026-11-27 07:15:15"
---
# 自助测试和自助分析

#### 自助测试

自助测试支持开发者模拟服务器推送基于账号的订阅消息，并且生成请求参数报文用于开发者构造发送请求使用。

每个元服务每日至多可推送1000条测试通知，次日刷新可推送次数；包括元服务未上架前调用接口发送的通知以及在自助测试可视化界面发送成功的测试消息。

1. 登录AGC平台，点击"服务通知"菜单入口，进入“自助测试”页，点击“添加通知测试”按钮。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/x-gjUFnBTouKwfMTTBtdWA/zh-cn_image_0000002507978524.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=EBC1F0FD27D55003C732FD9D964AE3CAED07E41A549376BB086A4D23667BC6BB)
2. 进入通知测试详情页，输入正确的模板ID，即可查询对应模板消息配置区。填写完对应的信息，点击“发送通知”按钮，即可将消息下发至对应接收用户设备上。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/kfvap8kIQK-LFM5fQ0w98Q/zh-cn_image_0000002539818787.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=7839C45956C1E6B9CCB36AE5E57A80921765479312F3CCACF8A75281AD28062C)
3. 点击“生成报文”按钮，弹出报文内容弹窗，点击“复制”按钮，可全文复制。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/clNWYtXuQiuZ__GQ5opOiA/zh-cn_image_0000002539939141.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=7AD37884071DE090C6BD417E8777187908E5FE0AD919A0EA820E426156F374F0)
  1. 基础配置
    - 接收用户openId：接收测试通知消息的用户的openId
    - 模板ID：成功选用模板对应的模板ID
    - 模板标题 ：选用模板对应的模板标题，自动关联模板ID显示
  2. 消息配置
    - 模板副标题：开发者在选用模板时配置的副标题
    - 参数信息：包括参数名，参数类型以及具体值，支持根据格式要求修改不同参数值
4. 点击“查看”按钮跳转至对应详情页，查看通知测试详情及测试结果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/ixzihQGJTUmnCeKo1xoZAg/zh-cn_image_0000002508139484.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=4989CC017E02B00F723065D68C325DB1698A16CCC383495E45A2F0CAF1266836)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/SpF5N-8xSWK8popg-N7_cw/zh-cn_image_0000002402706357.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=45693E34AC572D7BD15D175F7F19C17CDA04B03DD18D7B5FDA0848AFCDA85DBC)
5. 如不需要测试记录，可点击“删除”按钮，删除对应的测试记录。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/MDwlGl5zSAGOdN8d1xj0RA/zh-cn_image_0000002539941867.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C1AF9F7EF73C3B4C645780833D3789468D8ADD00F36E46A6EFBC7A3721F9601)

#### 自助分析

自助分析可帮助开发者追踪某通知消息推送情况以及通知模板的用户订阅情况。

#### 消息追踪

登录AGC平台，点击"服务通知"菜单入口，进入“自助分析”页面。

输入三天内的有效requestId及正确的openId，点击“查询”按钮即可看到查询结果。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/JpDR9nlCSsq8ofwer5C95g/zh-cn_image_0000002539941981.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E6C700B62ED626B3E6872416DF6BBF63D92757063570A672F1CE50C3E09BDBD)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/4JVfYWRPS7Ov4Yok10E3BA/zh-cn_image_0000002402866209.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=73F29896BEDB62C372C4E379CEB255158D5B557595CB0F495BDF1E8E48CE7042)

#### 模板订阅状态轨迹

输入成功选用的模板ID和正确的openId，点击“查询“，即可看到指定模板在对应用户多个设备上的订阅状态。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/q3BDbHOsQj6OghepmLU5tw/zh-cn_image_0000002539822181.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=E7891DA5EA32CCF24A7BDAF079AEA46AF8C9ADAECC446636F2CE2B78DE8CEB96)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/9Jo-G0_FQdSngiAXdGRydA/zh-cn_image_0000002402866221.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=320738A316D92C4803D5B08A99B608E3A670F4D8E38D9E7313CF3435F35FFC39)
