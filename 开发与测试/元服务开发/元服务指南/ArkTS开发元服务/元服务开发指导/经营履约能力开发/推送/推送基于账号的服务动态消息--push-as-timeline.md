---
title: "推送基于账号的服务动态消息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/push-as-timeline
fileName: push-as-timeline
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ArkTS开发元服务 > 元服务开发指导 > 经营履约能力开发 > 推送"
updated: "2026-11-27 07:15:07"
---
# 推送基于账号的服务动态消息

#### 场景介绍

服务动态消息是提供给开发者的B2C（Business-to-Customer）消息能力，通过服务动态消息，开发者可以基于华为支付订单号或用户前端场景化button获取到的code，向用户推送关键节点的动态消息，及时提醒用户订单进度，帮助用户聚焦正在进行的任务，方便快速查看和即时处理的通知形态。

服务动态消息具有一定特点，具体如下：

**实时活动有明显的起终点**

该事件或服务需要持续一段时间，有明确的开始和结束，而非单点的提醒或信息。

例：打车、外卖等从事件开始到结束需要经历一段时间；单点提醒，则不适用。

**实时活动的时效性**

该内容为正在进行或即时发生的事件或服务的提醒，在特定时间段内，及时提供给用户有价值的信息。

例：打车行程中、外卖配送中等正在进行的用户活动；2天后的机票，在刚买时不提醒，而在出发前提示，具体提醒时间根据业务实际情况确定。

**实时活动的连续性**

服务动态所展示的内容需要根据事件状态变动更新，以确保用户看到最新的状态。

例：打车场景中，会基于司乘状态变化而呈现呼叫车辆中、司机接驾中、司机到达上车点、前往目的地中、待支付、已支付等状态。而优惠券过期提醒，话费充值提醒不具备变化性，不属于服务动态消息。

在展示形态上，服务动态支持在通知中心、锁屏、状态栏、负一屏等位置展示，主要有两种展示形式：胶囊态（在状态栏显示胶囊状态，点击状态栏胶囊后可展开为悬浮卡片）和卡片态。

效果图如下，真实样式请以实际效果为准：

| 通知中心 | 锁屏 | 状态栏 | 负一屏状态机 | 负一屏消息盒子 |
| --- | --- | --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/M-f6bF-qRIayQeuNmw2BAw/zh-cn_image_0000002588964186.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=D07D5A8CB09462E576CD19FDD9B179A49D2798CBD9034751FF46C8E17F8934FF) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/xxWwzgiRQk-DvtnUGwLc6g/zh-cn_image_0000002619403845.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=13F5E80D36754EF82A424373B8F4BD0C5736C040F79E066CE09ED263C628E571) | 胶囊状态： ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/lQcL2eB3S9qwmfG3sYJBHQ/zh-cn_image_0000002589124100.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4B69177B47B57F2405CE6B602D81D5605F36E861AC5407785F954F420503C4D) 悬浮卡片： ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/y11EgCu2QOWtX6WAXXAJIg/zh-cn_image_0000002619523719.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5E91C81ED6603D48CF0ADF7D989464DA82C45B5FE70CE4DF578ADB4A8D1D680) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/ViXR9ijmSY2l_dOsgdoYNA/zh-cn_image_0000002588964188.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=EBE1DE72A29216BA382825A0805B071CDC78EE3E94EC1A72386CDAFA112AB8F4) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/6L8xIht0RyC7lvlQPxT0Bg/zh-cn_image_0000002619403847.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D8C965B9EE906289D8BE79093503E66C688136B38572CADF3D218313E970417) |

#### 服务动态场景准入原则

- 服务动态是用户非常关注，且需要反复查看或快捷操作的场景和活动。
- 活动本身具有明显的开始和结束时间，也代表着该活动的进行是有时限的。
- 用户对接收到该活动的通知有明确的预期，通常为用户主动行为触发，而非一些信息推荐。
- 需要确保展示内容对用户有足够的价值，不可用于营销、广告场景。

#### 服务动态场景模板

场景模板有对应的类目要求，符合类目要求的元服务才可以申请使用相应的场景模板（场景模板 配置参数请见[服务动态参数说明](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-api-service-timeline-param)示例说明）。

以下为部分常用场景模板示例，供开发者参考。如需更多场景支持，可通过邮箱atomicservice@huawei.com 与我们联系。

点击表格中的任一场景，即可下载对应的接口文档：

| **场景标识****sceneId** | **场景名称** | **子场景标识****subSceneId** | **子场景名称** | **适用类目** | **Code获取方式** |
| --- | --- | --- | --- | --- | --- |
| 10001 | 外卖 | 100010001 | [外卖-自取](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20261127151506.21790534232134043310245094006604:50001231000000:2800:6283C18576782A017D69A8243656EB977E737AEE889EF02583AE0BA39686B9F4.xlsx?needInitFileName=true) | 获取外卖与自取订单状态的实时提醒 | 华为支付订单号 |
| 100010002 | [外卖-配送](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20261127151506.81585769221703243899163007628415:50001231000000:2800:296F81DF615CA9995B4D124DC3FEB080A55399390952EB55266AB5BF295FA29D.xlsx?needInitFileName=true) | 华为支付订单号 |  |  |  |
| 100010003 | [外卖-配送（进度可视型）](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20261127151506.21826546435479351224151840461907:50001231000000:2800:1D7DDCCC24893EAC1BA812BD92E4288EACC0DE028B217DBB2353898F1005DD48.xlsx?needInitFileName=true) | 华为支付订单号 |  |  |  |
| 100010004 | [外卖-自取（进度可视型）](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20261127151506.36464952000174434077985217697941:50001231000000:2800:A27315FD75086D08DFF92041D3539732D5C85A9BF5706EEB7B8918AB40C55924.xlsx?needInitFileName=true) | 华为支付订单号 |  |  |  |
| 10002 | 停车 | 100020002 | [停车缴费](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20261127151506.61375160089285763503813998390679:50001231000000:2800:0A48A9BDF8DC6246FEC8ECE95298849330ECAD1DD1A58C18D84EBD67F038507D.xlsx?needInitFileName=true) | 获取停车时间与停车费在线查缴的提醒 | / |
| 10003 | 酒店民宿入住 | 100030001 | [酒店民宿入住](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20261127151506.66443958584628089816235772015112:50001231000000:2800:59F1ACFD2D753D349348EDD264E940BE08B8B4614E93EF201C720F30409753B5.xlsx?needInitFileName=true) | 根据酒店预订信息，提供入住提醒 | 华为支付订单号 |
| 10005 | 取号排队 | 100050001 | [排队取号](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20261127151506.78979016079751892259177435319829:50001231000000:2800:20FD3DA81C590D07434239A4567BA7DEB3213FCFEBA7C27CF0A26A9FB92A3021.xlsx?needInitFileName=true) | 实时呈现排队状态及取号提醒 | 华为支付订单号通过前端场景化button获取 |
| 100050002 | [挂号就诊](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20261127151506.20721364493711830502891103233492:50001231000000:2800:9B9346207401FE09AC8369532FD9676B7F47B805A23559FFEF1C1D9167971896.xlsx?needInitFileName=true) | 华为支付订单号通过前端场景化button获取 |  |  |  |
| 100050003 | [排队就餐](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20261127151506.90929923573701172007948305623308:50001231000000:2800:C5F0B95AA14C89EB538BEE1EC9F58B5813AD9768482A0AA92F146F959FCDAC28.xlsx?needInitFileName=true) | 华为支付订单号通过前端场景化button获取 |  |  |  |
| 10011 | 景区预约 | 100110001 | [景区预约](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20261127151506.16368504111470703244446456931671:50001231000000:2800:73C6288C72B953CF6BA970A003415136B5CB5EE61407B786BD5C105B80195E31.xlsx?needInitFileName=true) | 实时呈现景区动态和游玩提醒 | 华为支付订单号 |
| 10018 | 演出提醒 | 100180001 | [演出提醒](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20261127151506.39840871645371582734107528174020:50001231000000:2800:5441EE18BE5FC5BE226FFC7EB439DD88193661F2DA804DE4592B3FE8E7DE1948.xlsx?needInitFileName=true) | 实时推送演出动态和观演提醒 | 华为支付订单号 |
| 10019 | 景区小交通 | 100190001 | [景区小交通](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20261127151506.23127910952900547838551198693223:50001231000000:2800:B9BCC01F456BAF09F949C9BBB131A70511981C75BC4A78E6183CA8FEC135311E.xlsx?needInitFileName=true) | 实时推送景区小交通相关提醒 | 华为支付订单号 |
| 10021 | 打车出行 | 100210001 | [打车出行](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20261127151506.35195550405937166450410615081283:50001231000000:2800:A4ECD8A8B9A2E1D33720F2771311C9068F7FC47C0D5DA6F15A9B21B132429565.xlsx?needInitFileName=true) | 实时呈现打车、代驾状态提醒 | 华为支付订单号通过前端场景化button获取 |
|  | 代驾出行 | 10021000 | [代驾出行](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20261127151506.71979798085390829651663046691434:50001231000000:2800:428B383E113D7F6E824991B0D4BC07B5893682CF7ACF36E642390F81D1DB8B86.xlsx?needInitFileName=true) | 华为支付订单号通过前端场景化button获取 |  |
| 10022 | 打卡 | 100220001 | [打卡路线](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20261127151506.51174272552599731882255621554537:50001231000000:2800:2B31000FAB98A9568F38296C56726F0260ABE4BC3470EE61C80F6CBB82E969B7.xlsx?needInitFileName=true) | 旅游-旅游/行程助手/旅游攻略/行程记录 | 华为支付订单号 |
| 10023 | 预约参观 | 100230001 | [展馆预约](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20261127151507.41602062210640420810439565379868:50001231000000:2800:9E7CA4AF32C7951C897179CF28DC34E8EB9A6E22DC2775FF275FF02DAD9DBBEB.xlsx?needInitFileName=true) | 获取线上预约和使用状态提醒 | 华为支付订单号通过前端场景化button获取 |
| 10038 | 同城即时闪送 | 100380001 | [同城即时闪送](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20261127151507.57048206527836909572128973344731:50001231000000:2800:C2CCBBAEC857054C34A9D3CBED7EFEF35F99295AE41AC63703380DB854E6248C.xlsx?needInitFileName=true) | 展示同城即时闪送订单的实时配送进度 | l 华为支付订单号 通过前端场景化button获取 |
| 10039 | 赛事实况 | 100390001 | [赛事实况](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20261127151507.96355927875712836721368922236679:50001231000000:2800:0D516665E63AA3921E3E8BE91191868E4F5066B64399AFC46E024D796BC4CC5C.xlsx?needInitFileName=true) | 可查看赛事比赛得分/进展等... | l 华为支付订单号 通过前端场景化button获取 |

#### 接入指导

#### 开通推送服务

1. 查看登录[AppGallery Connect](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html)网站，选择“我的项目”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/NpX_D5zPTwa_DOkRgsd-0A/zh-cn_image_0000002769899621.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C3CB7A6E70D3B5E08569023F377250AD53B360E87D3F5FB0002616AAC298A89)

2. 在项目列表中找到您的项目，在项目下的应用列表中选择需要配置推送服务参数的应用。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/spbeFO_2T2imsGQBjO873g/zh-cn_image_0000002770019531.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B2B193BCCE3F6B5621908BFFDD48EE6174EC1A19151DAF653E27A9D7B16F569)

3. 在左侧导航栏选择“增长 > 推送服务”，点击“立即开通”，在弹出的提示框中点击“确定”。至此，您已开通推送服务。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/0BeEssTJQFKMZge5f6EmxQ/zh-cn_image_0000002740500210.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F19D6B414E0B8A4CCFCEC43A044C6BC05633CA6AB1D64F2C83F0EF0A4BB0F8B)

**推送消息长度与数量限制**

消息体最大不能超过4096Bytes。

消息发送量，单个元服务每天最多推送3000条消息到单个设备上。

推送服务权益为项目级，若您已有开通过推送服务的项目，当您在项目中添加新的元服务时，无需再次开通推送服务。

#### 明确服务场景

开发者首先需要明确自己的服务场景，根据对应的服务动态场景进行申请和接入。可参考[服务动态场景模板](#section442012142311)查询平台开放的场景。

#### 申请权益

开发者按照[申请权益](#section592010820304)，向平台申请服务动态权益，平台运营审核通过后才可以进行接入。

#### 明确code获取方式

该code在本次服务进程中唯一，后续开发者更新用户的服务状态均通过此code进行。

- 将华为支付订单号作为code。
  当用户在元服务内调用华为支付收银台进行支付，开发者可获得华为支付订单号[sysTransOrderNo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/payment-sys-query-order)，可直接作为code。
  - 仅支持当前元服务的华为支付订单号，请勿使用其他元服务、APP支付等来源的订单号。
  - 待支付状态下，开发者可通过商户订单号mercOrderNo查询某笔订单的支付状态。
- 从HarmonyOS 6.0开始，支持通过前端场景化button获取code，只有符合场景要求的场景，才可以使用服务动态授权码Button获取code。
  开发者需要在前端将触发服务的button组件的 openType 的值设置为functionalButtonComponentManager.OpenType.REQUEST_SUBSCRIBE_MESSAGE。当用户点击 button 后，获取平台提供的授权码code。
  平台会对相关button组件进行规范性使用的检测，包括是否存在诱导用户点击、通过与卡片无关的按钮获取code等行为，请合理使用组件。

#### 激活卡片

针对将华为支付订单号作为code，开发者需在支付完成后调用服务端接口[send](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-api-service-timeline-send) 传入初始化卡片状态与状态相关字段（参考[推送服务动态消息的消息体](#section193181855934)），用以首次激活code，后续才可以继续通过[send](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-api-service-timeline-send)更新服务的动态。

针对通过前端场景化button获取code，开发者需要在获取后24小时内调用服务端接口[send](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-api-service-timeline-send)传入初始化卡片状态与状态相关字段，用以首次激活code，后续才可以继续通过[send](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-api-service-timeline-send)更新服务的动态。

超过24小时未激活，后续不允许使用该code创建服务动态。

#### 更新卡片状态

code激活后，开发者可调用服务端接口[send](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-api-service-timeline-send)传入需更新的卡片状态与状态相关字段（参考[推送服务动态消息的消息体](#section193181855934)）。卡片更新需在子场景的事件有效期内完成，超过子场景的事件有效期，或状态无可变更的下一状态时（如状态更新到“订单已完成”），不再允许开发者更新。

服务动态在通知中心、锁屏、状态栏位置的卡片展示规格，需同时遵循实况窗生命周期管控规格，不符合设计规范的方案将不被予以开通服务动态正式权限。为了确保用户看到内容的时效性，请您确保对实况窗内容进行及时更新。

- 单个实况窗的生命周期最长不超过8小时，超过8小时后，系统会认为实况窗结束。即单个事件所有的卡片状态更新需在8小时内完成。
- 在实况窗超过2小时未更新时，系统将隐藏实况窗在状态栏胶囊和锁屏的展示，保留通知中心展示；超过4小时未更新，系统会认为实况窗结束，并从各个展示入口清除该实况窗。

#### 推送服务动态消息的消息体

以外卖场景外卖自取子场景为例，示例如下。更多详情请见[服务动态推送API接口](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-api-service-timeline-send)。

```
// Request URL
POST https://push-api.cloud.huawei.com/v1/[projectId]/service_timeline/send
 
// Request Header
Authorization: Bearer eyJr*****OiIx---****.eyJh*****iJodHR--***.QRod*****4Gp---****      
 
// Request Body
{
    "appId": "5**********7",
    "toOpenId": "A**********O",
    "sceneId": "10001",
    "subSceneId": "100010001",
    "code": "3**********7",
    "content": {
        "status": 3,
        "expireTime": 60,
        "orderTime": 1716191520,
        "amount": "¥ 18.00",
        "productCount": 1,
        "productName": "霸气芒果",
        "productImg": "image_test_1",
        "merchantName": "威**********店",
        "pickupNumber": "1668",
        "pickupTime": "16:08",
        "remainOrders": "5单/共5杯",
        "waitTime": "10-20分钟",
        "button": {
            "type": 0,
            "text": "取餐码",
            "data": {
             "testKey":"testValue"  
            }    
        },
        "clickAction": {
            "type": 0,
            "data": {
             "testKey":"testValue"  
            }    
        },
        "appendButtons": [
            "type": 0,
            "text": "取餐码",
            "data": {
             "testKey":"testValue"  
            }   
        ]
    }
}
```

- [projectId]：项目ID，登录AppGallery Connect网站，选择“开发与服务”，在项目列表中选择对应的项目，左侧导航栏选择“项目设置”，在该页面获取。
- Authorization：JWT格式字符串，可参见Authorization获取。
- appId：元服务的APP ID，元服务的APP ID，登录AppGallery Connect网站，选择“APP与元服务”，左侧导航栏选择“应用信息 > 基本信息”，在该页面获取。
- toOpenId：接收者（用户）账号登录的openID。使用从端侧上报的openID，或请求华为账号服务器获取用户信息。可参考元服务账号使用规范进行华为账号登录的设计和接入。

- sceneId：场景标识。详情请见服务动态发送场景说明。
- subSceneId：子场景标识。详情请见服务动态发送场景说明。
- code：授权码，用于服务动态消息推送和更新。详见明确code获取方式。
- content：服务动态指定状态参数。服务动态消息推送必须以状态节点类型为“起始节点”状态开始推送，以“结束节点”状态结束服务动态消息。详情请见请求体结构说明。定义Button、clickAction、appendButtons点击模板卡片后的跳转页面，仅限跳转当前元服务内页面。
- clickAction：卡片点击事件，可通过携带data字段在点击后将数据传递给元服务。详情请参考点击消息动作。
- button：卡片按钮点击事件，可通过携带data字段在点击后将数据传递给元服务。详情请参考点击消息动作。

业务响应码报错问题请参考[业务响应码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-api-service-timeline-send#业务响应码)。

#### 点击消息动作

点击消息进入元服务首页或指定页并传递数据

消息示例如下，更多详情请见[服务动态推送API接口](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-api-service-timeline-send)。

1. 发送消息时，在clickAction中携带data字段并设置type字段为0：
  ```
  // Request URL
  POST https://push-api.cloud.huawei.com/v1/[projectId]/service_timeline/send
   
  // Request Header
  Authorization: Bearer eyJr*****OiIx---****.eyJh*****iJodHR--***.QRod*****4Gp---****      
   
  // Request Body
  {
      "appId": "5**********7",
      "toOpenId": "A**********O",
      "sceneId": "10001",
      "subSceneId": "100010001",
      "code": "3**********7",
      "content": {
          "status": 3,
          "expireTime": 60,
          "orderTime": 1716191520,
          "amount": "¥ 18.00",
          "productCount": 1,
          "productName": "霸气芒果",
          "productImg": "image_test_1",
          "merchantName": "威**********店",
          "pickupNumber": "1668",
          "pickupTime": "16:08",
          "remainOrders": "5单/共5杯",
          "waitTime": "10-20分钟",
          "button": {
              "type": 0,
              "text": "取餐码",
              "data": {
               "testKey":"testValue"  
              }    
          },
          "clickAction": {
              "type": 0,
              "data": {
               "testKey":"testValue"  
              }    
          },
          "appendButtons": [
              "type": 0,
              "text": "取餐码",
              "data": {
               "testKey":"testValue"  
              }   
          ]
      }
  }
  ```
  1. type：点击消息的动作，0表示点击消息后默认进入首页。
    支持通过指定 data 参数跳转至该元服务内指定页面，详情请见**[调用方UIAbility指定启动页面](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/uiability-intra-device-interaction#调用方uiability指定启动页面)**。
  2. data：点击消息时携带的JSON格式的数据，必须是key-value格式，最大长度1024字节。示例：{"key1": "value1", "key2": "value2"}
2. data数据获取：点击消息首次进入元服务页面时，需在onCreate()方法中获取消息data数据；当元服务进程存在时，需在onNewWant()方法中获取消息data数据。
  在元服务首页中（通常为项目模块级别下的**src/main/module.json5**中**mainElement**的值）的[onCreate()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate)方法中覆写如下代码：
  ```
  import { UIAbility, Want } from '@kit.AbilityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  export default class MainAbility extends UIAbility {
    onCreate(want: Want): void {
      // 获取消息中传递的data数据
      const data = want.parameters;
      hilog.info(0x0000, 'testTag', 'Succeeded in getting message data');
      // 根据实际业务场景对data进行处理
    }
  }
  ```
  [onNewWant()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-uiability#onnewwant)方法中覆写如下代码：
  ```
  import { UIAbility, Want } from '@kit.AbilityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  export default class MainAbility extends UIAbility {
    onNewWant(want: Want): void {
      // 获取消息中传递的data数据
      const data = want.parameters;
      hilog.info(0x0000, 'testTag', 'Succeeded in getting message data');
      // 根据实际业务场景对data进行处理
    }
  }
  ```
  onNewWant()方法仅在单例（[singleton](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/uiability-launch-type#singleton启动模式)）模式下可用。
3. 对于ascf框架开发的元服务，可通过clickAction中的data传入启动参数，内容需为{ ascfPara: [key: string]: Object }结构，详情请见want参数解析。
  示例如下：
  ```
  {
    "clickAction": {
    "actionType": 0,
    "data": {
  "ascfPara": {
    "path" : "pages/index?key1=value1&key2=value2" // 指定携带数据{'key1'：'value1', 'key2'：'value2'}跳转到pages/index页面
  }      
    }
  }
  }
  ```
  元服务获取启动参数：
  可以在ASCF元服务的App的onLaunch、onShow或Page的onLoad生命周期中获取传递的启动参数信息。
  ```
  App({
    onLaunch(options) {      
      let path = options.path;       // 例如：pages/index
      let data = options.query;      // 例如：{'key1'：'value1', 'key2'：'value2'}
      console.info('data = ', data);
      console.info('path = ', path);
    }
    
    onShow(options) {      
      let path = options.path;       // 例如：pages/index
      let data = options.query;      // 例如：{'key1'：'value1', 'key2'：'value2'}
      console.info('data = ', data);
      console.info('path = ', path);
    }
  });
   
  Page({
             onLoad(query)
  {      
        console.info('query = ', query);  // 例如：{'key1'：'value1', 'key2'：'value2'}
  }
  });
  ```

#### 申请权益

1. 提交申请
  登录[AppGallery Connect](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html)网站，选择“开发与服务”。
  在项目列表中，选择目标项目及应用。
  进入“项目设置 > 开放能力管理”页面，找到“服务动态”，点击“申请”。
  如需推送带图片的服务动态消息，请同时申请“图片资源托管”子能力（用于消息卡片右侧展示的图片资源托管）。状态效果图参见 **[状态效果图](#table35371427573)**。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/KengW5YJSMWy1ErVPcvASQ/zh-cn_image_0000002663673131.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=C703A0D46449B005D0ABB202604C629E90368AC85C90A3558E8C0D8C646211D4)
2. 填写申请信息
  参考“申请原因”模板，提供以下必需信息：
  - 申请场景：本次申请涉及的服务动态场景
  - 使用场景：业务场景描述（说明服务用途、用户使用路径）
  - 基础信息：AGC项目ID、应用ID、应用名称、应用ClientID、应用包名
  - 联系方式：对接人邮箱、手机号码（用于后续业务对接）
  提交后，请等待运营经理审核。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/pfc8sIWcTQOh9WWQQCZffA/zh-cn_image_0000002633394034.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=10EE733799DFE63C37CA9E4B3D3A58BD59593EA676211B55CE887BD54663556D)
3. 申请审核
  返回“开放能力管理”页面，状态会变为“申请中”。
  运营经理将在 **1~3****个工作日内** 完成审核。
  审核结果将通过互动中心发送通知。若审核不通过，请根据反馈意见修改后重新提交。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/Lv9LOXKaR0uMP2qDH4358w/zh-cn_image_0000002661807049.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=B75E2018A96F8D1B51E186707D28A8F998386CC5A8D5276C0C8FD87C77AAD202)
4. 审核通过 ≠ 配置完成
  **审核通过仅表示您的资质通过审核，能力尚未正式开通。**
  审核通过后，我们的运营经理将按您提交的联系方式与您取得联系，开展后续对接工作，包括：
  - 确认您的业务场景、状态节点与消息模板规格；
  - 确认服务动态推送的字段映射关系；
  - 确认卡片跳转逻辑、素材规范等；
  - 双方确认无误后，运营经理将在业务平台为您配置权益。

**权益配置完成后，您才可正式调用服务动态能力。**

- ProjectID: 项目ID，登录AppGallery Connect网站，选择“开发与服务”，在项目列表中选择对应的项目，左侧导航栏选择“项目设置”，在该页面获取。
- AppID：元服务的APPID，登录AppGallery Connect网站，选择“APP与元服务”，左侧导航栏选择“应用信息 > 基本信息”，在该页面获取。
- ClientID：元服务ClientID，登录AppGallery Connect网站，选择“开发与服务”，在项目列表中选择对应的项目，左侧导航栏选择“项目设置 > 常规 > 应用 > OAuth 2.0客户端ID（凭据）”找到应用的Client ID。
- 如您在申请过程中有任何疑问，可通过邮箱atomicservice@huawei.com联系我们。

#### 常见问题

如有疑问，请参阅[服务动态接入FAQ](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-dynamic-access)以获取更多帮助。
