---
title: "关联应用"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/related-applications-0000002735939528
fileName: related-applications-0000002735939528
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 云A2A模式Agent > 能力介绍"
updated: "2026-11-02 09:09:26"
---
# 关联应用

#### 功能介绍及效果示例

关联应用是指Agent与应用关联，支持在应用中一键呼出Agent。

前提条件：

1. 开发者已在HarmonyOS开发者中心创建了HarmonyOS应用。

2. 已为HarmonyOS应用配置签名：使用真机设备调试前需要对HAP进行签名，否则无法调试。

3. 开发者在小艺开放平台已创建Agent，并关联应用。

4. 应用APP端已集成Agent Framework Kit能力。

效果示例：

#### 开发步骤

**1. 注册HarmonyOS应用：**

HarmonyOS开发者中心创建HarmonyOS应用请参考：[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)、[创建HarmonyOS应用指导](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506)。

**2. 配置签名**

使用手动签名方式对HAP进行签名，详情请参考：[配置签名](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview#section42841246144813)；如果未签名无法真机调试。

**3. 创建Agent并关联应用****：**

在Agent编排页点击关联应用右侧【添加】按钮，将应用列表中目标应用的“是否关联应用”开关打开（仅支持选择此账号在HarmonyOS开发者中心中已创建的应用）；此处配置限制了当前Agent允许在哪些应用APP中被拉起。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/a7iYrce3Rpu0wTCJE634Eg/zh-cn_image_0000002735939658.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=72F018E05F1592E0DC742515807DDC8F3C24866456D3928D2AFBCCACAF876C5B)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/vRRua0u3TqKT1getwLmWHw/zh-cn_image_0000002735779786.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=27C492A9EF81BEEA31FAB72C4E6EF5C2F797A33197FD9DCB85E40C0ECEBC9FB2)

**4. 应用APP集成Agent Framework Kit能力****：**

Agent Framework Kit能力实现请参考：[通过Function组件拉起智能体指南](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/harmony-agent-framework-kit-guide)、[通过Function组件拉起智能体API参考](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/harmony-agent-framework-api)。

#### 调试及发布

开发工作完成后，开发者可将Agent发布真机测试进行能力调试。发布真机测试请参考[真机测试](https://developer.huawei.com/consumer/cn/doc/doccenter-celia/debug-and-preview-0000002762838261#section2389456174816)章节。调试完成后即可发布Agent。

**调试步骤：**

1. 调试设备（手机）已登录华为账号，并且处于联网状态。

2. Agent已发布真机测试，调试设备已加入测试白名单。

3. 打开应用APP，点击“组件图标”，即可呼出半屏态Agent进行使用。

调试效果：

#### FAQ

**问题1：应用中点击“组件图标”时，显示“Agent未授权给该应用”？**

答：可能原因：1）小艺开放平台未配置目标Agent与目标应用的关联关系，请在平台配置后重新发布Agent调试。2）Agent关联应用中配置的应用名称、应用包名、appid与目标应用实际值不一致，请修改后重试。3）对HAP进行签名时使用了自动签名方式，在此方式下，应用运行时的appid是随机生成的，跟Agent关联应用中配置的appid不一致，导致授权异常；请修改为手动签名方式后重试。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/7qdyDyy4R8eRrXJTVcmWCQ/zh-cn_image_0000002776834521.png?HW-CC-KV=V1&HW-CC-Date=20261205T121324Z&HW-CC-Expire=31536000000&HW-CC-Sign=3CC54686FA8469CB5333F0732CC78ED6D15F06991F0802E2C1A9B28B643984D9)

**问题2：Agent已发真机测试到调试手机或Agent已上架，但目标应用中无“组件图标”？**

答：可能原因：1）应用APP未集成Agent Framework Kit能力，请集成后重新调试；2）手机的ROM版本或者API SDK版本低；ROM版本需6.0.0及以上（可通过手机设置-关于本机-软件版本查看），对应API SDK 需20及以上（可通过手机设置-关于本机-API版本查看）。

**问题3：目标Agent上架发布后，应用中仍呼出“开发中”（真机测试）Agent？**

答：Agent已发布，但对于真机白名单中的设备，会优先拉起“开发中”（真机测试）Agent；可通过删除真机白名单配置或取消真机发布解决。

**问题4：目标Agent发布真机测试后，小艺APP里有“开发中”（真机测试）Agent，但应用中点击“组件图标”呼不出来“开发中”（真机测试）Agent？**

答：小艺APP版本号低，需11.3.8.300及以上版本（通过小艺-头像-设置-关于 查看小艺版本号）。
