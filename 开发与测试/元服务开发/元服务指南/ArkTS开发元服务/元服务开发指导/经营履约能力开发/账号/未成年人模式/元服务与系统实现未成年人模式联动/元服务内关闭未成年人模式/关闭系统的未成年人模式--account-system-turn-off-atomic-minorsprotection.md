---
title: "关闭系统的未成年人模式"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-system-turn-off-atomic-minorsprotection
fileName: account-system-turn-off-atomic-minorsprotection
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ArkTS开发元服务 > 元服务开发指导 > 经营履约能力开发 > 账号 > 未成年人模式 > 元服务与系统实现未成年人模式联动 > 元服务内关闭未成年人模式"
updated: "2026-11-27 07:15:27"
---
# 关闭系统的未成年人模式

#### 场景介绍

系统的未成年人模式已开启。用户打开元服务，在元服务内关闭系统未成年人模式。

元服务可调用系统的未成年人模式关闭接口[leadToTurnOffMinorsMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnoffminorsmode)，验证家长密码后关闭系统的未成年人模式。

用户在元服务内操作时，预期可能是关闭元服务的未成年人模式，而非关闭整个系统的未成年人模式（其他元服务的未成年人模式也会随之关闭）。如果开发者选择这种接入方式，建议在界面上告知用户即将关闭系统的未成年人模式。

#### 业务流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/jgIqznEGSYaOq_jdj8xeiw/zh-cn_image_0000002797058354.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=4DBD79C4E491F584388106449EC525CB427AD8C3F74DA8C40A19A2B5182EEE85)

流程说明：

1. 用户打开元服务时，元服务通过订阅[系统未成年人模式开启/关闭事件](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-guide-atomic-notification-events#事件说明)感知系统未成年人模式的状态变化。可以调用[getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync)或[getMinorsProtectionInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo)获取系统未成年人模式信息。
2. 当系统未成年人模式已开启，且用户需要在元服务内关闭未成年人模式时，元服务可调用[leadToTurnOffMinorsMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnoffminorsmode)引导关闭系统未成年人模式流程，关闭整个系统的未成年人模式。

#### 接口说明

以下是关闭系统的未成年人模式相关接口说明，更多接口及使用方法请参见[API参考](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection)。

| 接口名 | 描述 |
| --- | --- |
| [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync)(): [MinorsProtectionInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#minorsprotectioninfo) | 同步接口，获取系统未成年人模式的开启状态，以及年龄段信息。 |
| [getMinorsProtectionInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo)(): Promise<[MinorsProtectionInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#minorsprotectioninfo)> | 异步接口，获取系统未成年人模式的开启状态，以及年龄段信息。 |
| [leadToTurnOffMinorsMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnoffminorsmode)(context: [common.Context](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-common#context)): Promise<void> | 调用该方法进行关闭系统未成年人模式流程。 |

1. [leadToTurnOffMinorsMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnoffminorsmode)接口需在页面或自定义组件生命周期内调用。
2. 在开启系统未成年人模式时如果选择关闭USB调试，导致开发者调试模式被禁用，开发者可以进入设置-系统-开发者选项，点击USB调试开关，会校验健康使用设备密码，校验成功后可解除开发者调试模式限制。
3. 如开发者重新开启USB调试开关后，发现DevEco Studio工具上hilog日志未恢复到断连之前，请执行“hdc shell hilog -G 16M”来扩大hilog日志缓存区，若hilog日志仍无法完全展示，可取出hilog日志本地查看。更多命令请参见[hilog](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hilog)。
4. 在元服务内调用开启或关闭系统未成年人模式接口，如元服务需弹出toast或弹框告知用户“未成年人模式已开启或关闭”，须在接口执行完成之后，在接口的then方法里面弹出toast或弹框，否则可能出现因系统页面未完全关闭，导致toast无法正常展示的情况。
5. 如开发者需要频繁使用系统未成年人模式开启状态或者年龄段信息，建议在获取结果后进行缓存，并通过订阅[系统未成年人模式开启/关闭事件](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-guide-atomic-notification-events#事件说明)来刷新系统未成年人模式开启状态或者年龄段信息，避免重复调用接口带来的性能损耗。
6. 当设备处于开机未解锁状态下，开发者调用[getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync)接口时，其返回的minorsProtectionMode字段为false。

#### 开发前提

请先参考“开发准备”的[配置签名和指纹](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-atomic-sign-fingerprints)章节，通过自动签名方式完成签名信息的配置。请注意，该接口无需配置公钥指纹、Client ID，也无需申请账号权限。

#### 开发步骤

1. 导入[minorsProtection](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection)模块及相关公共模块。
  ```
  import { minorsProtection } from '@kit.AccountKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. 订阅系统未成年人模式开启或关闭事件、获取系统未成年人模式的开启状态，以及年龄段信息请参考元服务与系统联动切换未成年人模式章节的[开发步骤](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-system-atomic-minorsprotection#开发步骤)。
3. 当系统未成年人模式已开启，且用户主动关闭元服务内未成年人模式时，元服务需要调用[leadToTurnOffMinorsMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnoffminorsmode)引导用户关闭系统的未成年人模式。
  ```
  // 查询当前设备是否支持此系统能力
  if (canIUse('SystemCapability.AuthenticationServices.HuaweiID.MinorsProtection')) {
    try {
      // 查询是否支持系统未成年人模式
      if (minorsProtection.supportMinorsMode()) {
        // 此示例为代码片段，实际需在自定义组件实例中使用，并传入有效的Context上下文对象
        minorsProtection.leadToTurnOffMinorsMode(this.getUIContext().getHostContext())
          .then(() => {
            // 接口调用完成，如需显示弹窗，请在此处处理
          })
          .catch((error: BusinessError<Object>) => {
            dealTurnOffAllError(error);
          });
      } else {
        hilog.info(0x0000, 'testTag',
          'The current device environment does not support the youth mode, please check the current device environment.');
      }
    } catch (error) {
      hilog.error(0x0000, 'testTag',
        `Failed to invoke supportMinorsMode. errCode: ${error.code}, errMessage: ${error.message}`);
    }
  } else {
    hilog.info(0x0000, 'testTag',
      'The current device does not support the invoking of the leadToTurnOffMinorsMode interface.');
  }
  ```
  ```
  function dealTurnOffAllError(error: BusinessError<Object>): void {
    hilog.error(0x0000, 'testTag', `Failed to leadToTurnOffMinorsMode. Code: ${error.code}, message: ${error.message}`);
  }
  ```
