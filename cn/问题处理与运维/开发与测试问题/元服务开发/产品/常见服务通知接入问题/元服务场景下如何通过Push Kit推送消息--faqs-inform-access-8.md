---
title: "元服务场景下如何通过Push Kit推送消息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-inform-access-8
fileName: faqs-inform-access-8
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 元服务开发 > 产品 > 常见服务通知接入问题"
updated: "2026-10-27 03:14:31"
---
# 元服务场景下如何通过Push Kit推送消息

#### 问题现象

元服务场景下应该如何集成Push Kit，实现消息推送？

#### 背景知识

[Push Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/push-as-intro)：华为提供的消息推送平台，建立了从云端到终端的消息推送通道。所有HarmonyOS元服务可通过集成Push Kit，实现向元服务实时推送消息，使消息易见，构筑良好的用户关系，提升用户的感知度和活跃度。

元服务场景下，Push Kit支持推送以下消息类型：

- 基于账号的订阅消息：当登录华为账号的用户同意订阅消息后，元服务可基于服务通知模板向用户发送订阅消息。当前仅支持一次性订阅模板。适用场景：适用于外卖取餐、物流订单、活动提醒等各类服务通知场景，实际支持场景以服务通知提供的模板类型为准。
- 基于账号的服务动态消息：通过服务动态消息，开发者可以基于订单向用户推送关键节点的动态消息，及时提醒用户订单进度。适用场景：外卖自取、外卖配送。

#### 解决方案

元服务场景下，通过Push Kit向元服务推送消息的方法如下：

- 推送基于账号的订阅消息：
  - 参考开通服务通知并选用订阅模板指南，确保元服务开通推送服务并选用消息订阅模板。
  - 元服务选用服务通知模板后，调用serviceNotification.requestSubscribeNotification()方法发起消息订阅向登录华为账号的用户发起订阅请求，Push Kit将向用户弹出授权弹窗。当用户同意订阅（ResultCode的值为0），元服务可基于账号推送消息。详情见发起基于账号的订阅请求开发指导。
  - 当用户授权同意订阅消息模板后，元服务的服务端主动调用服务通知REST API接口，向登录了账号的设备发送订阅消息。详情见推送基于账号的订阅消息。
- 推送基于账号的服务动态消息：详情见推送基于账号的服务动态消息。
- 示例代码：本示例基于HarmonyOS实现元服务发起基于账号的订阅请求。
  1. 将app.json5文件中的包名替换为您自己的元服务包名。
    ```
    // Start solution1
    {
      "app": {
        "bundleName": "xxx.xxx.xxx.xxx",
        "bundleType": "atomicService",
        "vendor": "example",
        "versionCode": 1000000,
        "versionName": "1.0.0",
        "icon": "$media:app_icon",
        "label": "$string:app_name"
      }
    }
    // End solution1
    ```
  2. 开通推送服务，详情请参考开通推送服务。
  3. 开通服务通知并选用订阅模板，详情请参考开通服务通知并选用订阅模板指南。
  4. 将entry中module.json5的client_id配置为您自己的元服务的Client ID。
    ```
    {
      "module": {
        "name": "entry",
        "type": "entry",
        "description": "$string:module_desc",
        "mainElement": "EntryAbility",
        "deviceTypes": [
          "phone",
          "tablet"
        ],
        "deliveryWithInstall": true,
        "installationFree": true,
        "pages": "$profile:main_pages",
        "abilities": [
          {
            "name": "EntryAbility",
            "srcEntry": "./ets/abilities/EntryAbility.ets",
            "description": "$string:EntryAbility_desc",
            "icon": "$media:icon",
            "label": "$string:EntryAbility_label",
            "startWindowIcon": "$media:icon",
            "startWindowBackground": "$color:start_window_background",
            "exported": true,
            "skills": [
              {
                "entities": [
                  "entity.system.home"
                ],
                "actions": [
                  "action.system.home"
                ]
              }
            ]
          },
          {
            "name": "ClickActionAbility",
            "srcEntry": "./ets/abilities/ClickActionAbility.ets",
            "description": "$string:click_action_page",
            "icon": "$media:icon",
            "label": "$string:click_action_page",
            "startWindowIcon": "$media:icon",
            "startWindowBackground": "$color:start_window_background",
            "exported": true,
            "skills": [
              {
                "actions": ["com.pushtest.action"]
              },
              {
                "actions": [""],
                "uris": [
                  {
                    "scheme": "https",
                    "host": "www.xxx.com",
                    "port": "8080",
                    "path": "push/test"
                  }
                ]
              }
            ]
          }
        ],
        "metadata": [
          {
            "name": "client_id",
            "value": "********"
          }
        ]
      }
    }
    ```
  5. 将如下SubscribePage.ets文件中的templateIds替换为在HarmonyOS 开发者中心上生效的模板ID。
    ```
    // TODO: please replace them with your template IDs on the AppGallery Connect page, the maximum number of IDs is 3
      private templateIds: string[] = ['****', '****', '****'];
    ```
  6. 调用serviceNotification.requestSubscribeNotification()方法发起消息订阅，返回订阅结果。
    ```
    let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
          const rsp:serviceNotification.RequestResult = await serviceNotification.requestSubscribeNotification(
            context,
            this.templateIds,
            serviceNotification.SubscribeNotificationType.SUBSCRIBE_WITH_HUAWEI_ID
          );
    ```

#### 常见FAQ

Q：通知订阅失败，返回错误码：“1000900022通知开关状态为关闭”。

A：在“设置>通知和状态栏”中打开对应应用通知开关。

Q：消息推送失败，返回错误码：“1000900018请求频次超限”。

A：短时间内请求接口次数过多，调整接口调用频次。

Q：Push通道消息下发到端侧，应用内页Ability的skill配置错误，导致查询应用内页失败后，不显示消息。

A：应用根据消息的requestId查询失败消息归属配置，参考[点击消息动作](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/push-send-alert#点击消息动作)进行正确的配置。

Q：Push Kit是否可以拉起未启动的应用之后通过Call Service Kit上报来电？

A：Push Kit可以在应用未启动的情况下可以拉起应用。

Q：动态转账场景如何设置消息自分类权益category取值？

A：category设置为FINANCE；category不同场景设置详见[请求体参数Notification](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-scenariozed-api-request-param#notification)。

Q：元服务[请求订阅通知授权接口](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-servicenotification)报错：[1000900025](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-error-code#section1000900025-没有使用该模板id的权益)没有使用该模板ID的权益，已经[开通服务通知](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/push-as-service-noti#section798882510516)，如何解决？

A：接口SubscribeNotificationType参数默认值为：SUBSCRIBE_WITH_TOKEN，元服务需要设置为SUBSCRIBE_WITH_HUAWEI_ID才可以调用成功。

Q：元服务如何实现通过服务通知的消息跳转对应页面？

A：元服务Push Kit可以参考文档[点击消息进入元服务指定页并传递数据](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/push-as-send-sub-noti#section561410563213)。

Q：HarmonyOS推送通知是否支持强提醒？

A：1.参考指南[发送通知扩展消息](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/push-send-extend-noti)，使用扩展消息发送通知。

2.设置[AlertPayload通知消息](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-scenariozed-api-request-param#alertpayload-通知消息)的参数[Notification](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-scenariozed-api-request-param#notification)下的参数category的类型为WORK：工作事项提醒。

3.扩展消息收到后，可以自定义sound、soundDuration参数，进行音频播放提醒。（注意：使用自定义消息通知铃声需要[申请自定义铃声权益](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/push-apply-right#申请自定义铃声权益)。）

Q：Push Kit中下发的title信息，是否可以和实际通知栏中显示的不一致？比如下发的title是“aaa”，HarmonyOS上面能否显示为“aab”？

A：不可以，以下发的title配置为准，title传什么就显示什么。

Q：Push Kit云端推送消息接口的域名对应的IP是否固定，对三方应用开放吗？

A：IP不固定，且不对三方应用开放。

Q：UniApp如何发起消息订阅？

A：uni项目可使用ascf框架[has.requestSubscribeMessage](https://developer.huawei.com/consumer/cn/doc/atomic-ascf/apis-message-subscription#hasrequestsubscribemessage)发起订阅。

Q：推送服务动态消息的订单号是否可以使用微信或支付宝支付的订单号？

A：暂不支持使用其他APP支付等来源的订单号。若只是推送普通的服务通知订阅消息，则无此要求。详情参考[推送基于账号的服务动态消息](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/push-as-timeline)与[推送基于账号的订阅消息](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/push-as-subscription)。
