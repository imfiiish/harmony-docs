---
title: "元服务内开启未成年人模式"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-atomic-turn-on-minorsprotection
fileName: account-atomic-turn-on-minorsprotection
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ArkTS开发元服务 > 元服务开发指导 > 经营履约能力开发 > 账号 > 未成年人模式 > 元服务与系统实现未成年人模式联动"
updated: "2026-11-27 07:15:25"
---
# 元服务内开启未成年人模式

#### 场景介绍

在元服务内增加引导开启系统未成年人模式的入口，当系统的未成年人模式未开启，可在元服务内开启系统未成年人模式。

元服务可调用系统的未成年人模式开启接口[leadToTurnOnMinorsMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnonminorsmode)引导用户设置家长身份验证密码，开启系统的未成年人模式。

#### 业务流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/V2c9e6MDSXaWDjYGSA_2dA/zh-cn_image_0000002825418371.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6EDF38163777A9FC04690612EB93FC41C6E71A0AA82F9E09BC5B22AC02CF82D)

流程说明：

1. 用户打开元服务时，元服务通过订阅[系统未成年人模式开启/关闭事件](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-guide-atomic-notification-events#事件说明)感知系统未成年人模式的状态变化。
2. 调用[getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync)或[getMinorsProtectionInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo)获取系统未成年人模式的开启状态，如果系统未成年人模式未开启，则调用[leadToTurnOnMinorsMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnonminorsmode)引导用户开启系统未成年人模式，当元服务订阅到系统未成年人模式已开启事件，元服务则需开启自身的未成年人模式。如果系统未成年人模式已开启，元服务则需开启自身的未成年人模式。

#### 接口说明

以下是元服务内开启系统未成年人模式的相关接口说明，更多接口及使用方法请参见[API参考](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection)。

| 接口名 | 描述 |
| --- | --- |
| [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync)(): [MinorsProtectionInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#minorsprotectioninfo) | 同步接口，获取系统未成年人模式的开启状态，以及年龄段信息。 |
| [getMinorsProtectionInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo)(): Promise<[MinorsProtectionInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#minorsprotectioninfo)> | 异步接口，获取系统未成年人模式的开启状态，以及年龄段信息。 |
| [leadToTurnOnMinorsMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnonminorsmode)(context: [common.Context](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-common#context)): Promise<void> | 调用该方法进行开启系统未成年人模式流程。 |

1. [leadToTurnOnMinorsMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnonminorsmode)接口不支持海外账号开启系统未成年人模式，在开启过程中登录海外账号会返回错误码[1009900007](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-account-kit#section1009900007-不支持的账号)。
2. [leadToTurnOnMinorsMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnonminorsmode)接口需在页面或自定义组件生命周期内调用。
3. 在开启系统未成年人模式时如果选择关闭USB调试，导致开发者调试模式被禁用，开发者可以进入设置-系统-开发者选项，点击USB调试开关，会校验健康使用设备密码，校验成功后可解除开发者调试模式限制。
4. 如开发者重新开启USB调试开关后，发现DevEco Studio工具上hilog日志未恢复到断连之前，请执行“hdc shell hilog -G 16M”来扩大hilog日志缓存区，若hilog日志仍无法完全展示，可取出hilog日志本地查看。更多命令请参见[hilog](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hilog)。
5. 在元服务内调用开启或关闭系统未成年人模式接口，如元服务需弹出toast或弹框告知用户“未成年人模式已开启或关闭”，须在接口执行完成之后，在接口的then方法里面弹出toast或弹框，否则可能出现因系统页面未完全关闭，导致toast无法正常展示的情况。
6. 如开发者需要频繁使用系统未成年人模式开启状态或者年龄段信息，建议在获取结果后进行缓存，并通过订阅[系统未成年人模式开启/关闭事件](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-guide-atomic-notification-events#事件说明)来刷新系统未成年人模式开启状态或者年龄段信息，避免重复调用接口带来的性能损耗。
7. 当设备处于开机未解锁状态下，开发者调用[getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync)接口时，其返回的minorsProtectionMode字段为false。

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
3. 当系统未成年人模式未开启，且用户主动开启元服务内未成年人模式时，元服务需要调用[leadToTurnOnMinorsMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#leadtoturnonminorsmode)引导用户开启系统未成年人模式。开启系统未成年人模式后，元服务会订阅到未成年人模式开启事件，开发者可调用[getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync)或[getMinorsProtectionInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo)获取系统未成年人模式年龄段信息，根据年龄段信息进行内容分级，详细的订阅步骤可参考开发步骤第2步。
  ```
  // 查询当前设备是否支持此系统能力
  if (canIUse('SystemCapability.AuthenticationServices.HuaweiID.MinorsProtection')) {
    try {
      // 查询是否支持系统未成年人模式
      if (minorsProtection.supportMinorsMode()) {
        // 此示例为代码片段，实际需在自定义组件实例中使用，并传入有效的Context上下文对象
        minorsProtection.leadToTurnOnMinorsMode(this.getUIContext().getHostContext())
          .then(() => {
            // 接口调用完成，如需显示弹窗，请在此处处理
          })
          .catch((error: BusinessError<Object>) => {
            dealTurnOnAllError(error);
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
      'The current device does not support the invoking of the leadToTurnOnMinorsMode interface.');
  }
  ```
  ```
  function dealTurnOnAllError(error: BusinessError<Object>): void {
    hilog.error(0x0000, 'testTag', `Failed to leadToTurnOnMinorsMode. Code: ${error.code}, message: ${error.message}`);
  }
  ```
