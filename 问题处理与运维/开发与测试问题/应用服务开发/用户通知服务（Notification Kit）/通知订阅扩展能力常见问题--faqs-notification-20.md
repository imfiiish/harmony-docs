---
title: "通知订阅扩展能力常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-notification-20
fileName: faqs-notification-20
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 用户通知服务（Notification Kit）"
updated: "2026-10-27 03:02:27"
---
# 通知订阅扩展能力常见问题

#### 问题现象

使用通知订阅能力，已使用[openSubscriptionSettings](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-notificationextensionsubscription#notificationextensionsubscriptionopensubscriptionsettings)接口完成通知授权和设备连接订阅，仍然无法在[onReceiveMessage](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-notificationsubscriberextensionability#onreceivemessage)中收到回调，该如何排查问题。

#### 解决方案

**onReceiveMessage未收到回调原因排查：**

- 检查点一、确认用户已通过手机中的穿戴应用程序与穿戴设备配对。可以在设置-星闪和蓝牙-已配对设备中查看穿戴设备配对状态。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/MwqN4SyHT3Cigs_HiuLnlg/zh-cn_image_0000002628554622.png?HW-CC-KV=V1&HW-CC-Date=20261205T121450Z&HW-CC-Expire=31536000000&HW-CC-Sign=C48553A0F05A554430CFF2EBD244FEB60FBF5C54B274BCF9A819B1BBC89113F9)
  手机与穿戴设备配对有两种方式：
  1. 星闪和蓝牙-其他设备列表中选择设备，手动完成配对操作。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/FEgtxdwORqWKLPEm6Gxczg/zh-cn_image_0000002658913945.png?HW-CC-KV=V1&HW-CC-Date=20261205T121450Z&HW-CC-Expire=31536000000&HW-CC-Sign=0EDC81B3F7CA1366178A5D16384B47D6DE552CD6E595CE4646CA4BF0FAA923DF)
  2. 应用内使用connection.pairDevice接口主动发起配对。
    支持[HFP](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/terminology#hfp)连接的设备，需保证HFP连接一直处于连接状态。
- 检查点二、确认已使用openSubscriptionSettings接口完成通知授权。
- 检查点三、确认使用蓝牙模块接口与穿戴设备配对后获取的地址，通过subscribe接口订阅通知。未订阅时NotificationSubscriberExtensionAbility无法收到onReceiveMessage回调。

**onReceiveMessage回调日志排查和断点调试：**

完成上述检查后请确认onReceiveMessage可以收到回调消息，需要注意的是：

1. NotificationSubscriberExtensionAbility是ExtensionAbility运行在独立进程，IDE查看日志不能筛选当前主进程，需要选择“No fliters”。
2. 调试NotificationSubscriberExtensionAbility时，请参考extension调试。

**通知转发到穿戴设备：**

使用onReceiveMessage收到回调后，穿戴设备不会自动显示消息通知，需要应用自行开发相关代码，调用蓝牙等协议转发通知消息给穿戴设备。

可参考官网示例：[传统蓝牙连接示例](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/notification-subscriber-extension-ability-development-steps)。注：示例仅作流程参考。
