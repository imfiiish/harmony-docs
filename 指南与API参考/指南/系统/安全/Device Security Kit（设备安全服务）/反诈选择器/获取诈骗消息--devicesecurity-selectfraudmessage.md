---
title: "获取诈骗消息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/devicesecurity-selectfraudmessage
fileName: devicesecurity-selectfraudmessage
lang: cn
section: "指南与API参考 > 指南 > 系统 > 安全 > Device Security Kit（设备安全服务） > 反诈选择器"
updated: "2026-11-30 07:14:21"
---
# 获取诈骗消息

#### 场景介绍

应用通过调用Device Security Kit的接口获取诈骗消息信息，用于反诈业务，比如对诈骗消息进行举报。

#### 约束与限制

当前能力仅支持手机、平板设备。仅提供给反诈类应用使用。

#### 业务流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/OUBAwJXnTvOygFCnT6qZMA/zh-cn_image_0000002797992102.png?HW-CC-KV=V1&HW-CC-Date=20261205T121151Z&HW-CC-Expire=31536000000&HW-CC-Sign=36057B2EF84A1877C79982E9E433D7C738E53AD005F65676625A3D9D1FEB94FC)

**流程说明：**

1. 用户在开发者应用上选择举报诈骗消息功能。
2. 开发者应用调用Device Security Kit的接口拉起诈骗消息选择器。
3. 用户在诈骗消息选择器中选择诈骗消息。
4. Device Security Kit调用回调函数通知开发者应用，开发者应用根据诈骗消息进行业务处理。

#### 接口说明

以下是获取诈骗消息相关接口，更多接口及使用方法请参见[API参考](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-antifraudpicker-api)。

| 接口名 | 描述 |
| --- | --- |
| selectFraudMessage(context: common.Context, options?: AntifraudMessageOptions): Promise<AntifraudMessageResult> | 获取诈骗消息信息。 |

#### 开发步骤

- 在开发准备过程中，需要申请权限：ohos.permission.USE_FRAUD_MESSAGES_PICKER。
- 只允许清单内的应用申请该权限，申请方式请参考：[申请使用受限权限](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/declare-permissions-in-acl)
- 开发者需向用户说明数据使用的目的、方式和范围。

1. 导入Device Security Kit模块及相关公共模块。
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import antifraudPicker from '@hms.security.antifraudPicker';
  import hilog from '@ohos.hilog';
  import { common } from '@kit.AbilityKit';
  ```
2. 调用selectFraudMessage接口获取诈骗消息信息。
  ```
  const TAG = "AntifraudPickerJsTest";
  
  // 请求获取诈骗消息信息，并进行业务处理
  let options: antifraudPicker.AntifraudMessageOptions = {
    maxSelectNumber: 5
  };
  try {
    hilog.info(0x0000, TAG, 'SelectFraudMessage begin.');
    let context = this.getUIContext().getHostContext();
    const result: antifraudPicker.AntifraudMessageResult = await antifraudPicker.selectFraudMessage(context, options);
  } catch (err) {
    let e: BusinessError = err as BusinessError;
    hilog.error(0x0000, TAG, 'SelectFraudMessage failed: %{public}d %{public}s', e.code, e.message);
  }
  ```
