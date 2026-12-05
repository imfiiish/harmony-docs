---
title: "关闭元服务的未成年人模式（推荐）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-atomicself-turn-off-minorsprotection
fileName: account-atomicself-turn-off-minorsprotection
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ArkTS开发元服务 > 元服务开发指导 > 经营履约能力开发 > 账号 > 未成年人模式 > 元服务与系统实现未成年人模式联动 > 元服务内关闭未成年人模式"
updated: "2026-11-27 07:15:27"
---
# 关闭元服务的未成年人模式（推荐）

#### 场景介绍

系统的未成年人模式已开启，用户打开元服务，希望单独关闭元服务的未成年人模式，系统的未成年人模式仍保持开启。

当用户需要关闭元服务的未成年人模式时，元服务可调用系统家长身份验证接口[verifyMinorsProtectionCredential](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#verifyminorsprotectioncredential)，验证通过后可关闭元服务的未成年人模式。

当前场景为关闭未成年人模式的推荐方案，相较于关闭系统的未成年人模式，单独关闭元服务的未成年人模式更为灵活，且较符合用户体验预期。当前场景需要开发者在元服务侧记录单独关闭状态（示例：userTurnOffFlag，记录用户是否主动关闭了元服务的未成年人模式），便于后续与系统重新联动。如元服务重新启动时：

1. 当元服务查询到userTurnOffFlag为True，元服务需保持元服务的未成年人模式为关闭状态。
2. 当元服务查询到userTurnOffFlag为False，元服务需与系统进行联动。

建议开发者在选择这种接入方式的时候，在界面上告知用户，当前仅关闭元服务的未成年人模式，但系统的未成年人模式仍保持开启，避免用户误解。

#### 业务流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/Hg17RHuATO2SOPyiV6lyOA/zh-cn_image_0000002825338349.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=C199F3DFD482B306B40843E9ACE83EE446D252FFA3E6D38DEE8584B2A58C6E2D)

流程说明：

1. 用户打开元服务时，元服务通过订阅[系统未成年人模式开启/关闭事件](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-guide-atomic-notification-events#事件说明)感知系统未成年人模式的状态变化。可以调用[getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync)或[getMinorsProtectionInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo)获取系统未成年人模式信息。当查询到系统未成年人模式未开启，需要记录单独关闭的标记为false。
2. 当系统未成年人模式已开启，且用户需要在元服务内关闭未成年人模式时，元服务可调用[verifyMinorsProtectionCredential](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#verifyminorsprotectioncredential)验证未成年人模式密码，当校验通过后，才可关闭当前元服务的未成年人模式，同时记录单独关闭的标记为true。

#### 接口说明

以下是关闭元服务的未成年人模式相关接口说明，更多接口及使用方法请参见[API参考](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection)。

| 接口名 | 描述 |
| --- | --- |
| [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync)(): [MinorsProtectionInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#minorsprotectioninfo) | 同步接口，获取系统未成年人模式的开启状态，以及年龄段信息。 |
| [getMinorsProtectionInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo)(): Promise<[MinorsProtectionInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#minorsprotectioninfo)> | 异步接口，获取系统未成年人模式的开启状态，以及年龄段信息。 |
| [verifyMinorsProtectionCredential](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#verifyminorsprotectioncredential)(context: [common.Context](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-common#context)): Promise<boolean> | 调用该方法拉起验证系统未成年人模式密码页面。 |

1. [verifyMinorsProtectionCredential](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#verifyminorsprotectioncredential)接口需在页面或自定义组件生命周期内调用，否则会返回错误码[401](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal#section401-参数检查失败)。接口调用前提是系统未成年人模式已开启，如果在未开启系统未成年人模式下调用此接口会返回错误码[1009900002](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-account-kit#section1009900002-未成年人模式未开启)。
2. 在开启系统未成年人模式时如果选择关闭USB调试，导致开发者调试模式被禁用，开发者可以进入设置-系统-开发者选项，点击USB调试开关，会校验健康使用设备密码，校验成功后可解除开发者调试模式限制。
3. 如开发者重新开启USB调试开关后，发现DevEco Studio工具上hilog日志未恢复到断连之前，请执行“hdc shell hilog -G 16M”来扩大hilog日志缓存区，若hilog日志仍无法完全展示，可取出hilog日志本地查看。更多命令请参见[hilog](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hilog)。
4. 如开发者需要频繁使用系统未成年人模式开启状态或者年龄段信息，建议在获取结果后进行缓存，并通过订阅[系统未成年人模式开启/关闭事件](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-guide-atomic-notification-events#事件说明)来刷新系统未成年人模式开启状态或者年龄段信息，避免重复调用接口带来的性能损耗。
5. 当设备处于开机未解锁状态下，开发者调用[getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync)接口时，其返回的minorsProtectionMode字段为false。

#### 开发前提

请先参考“开发准备”的[配置签名和指纹](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-atomic-sign-fingerprints)章节，通过自动签名方式完成签名信息的配置。请注意，该接口无需配置公钥指纹、Client ID，也无需申请账号权限。

#### 开发步骤

1. 导入[minorsProtection](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection)模块及相关公共模块。
  ```
  import { minorsProtection } from '@kit.AccountKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. 订阅系统未成年人模式开启或关闭事件、获取系统未成年人模式的开启状态，以及年龄段信息请参考元服务与系统联动切换未成年人模式章节的[开发步骤](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-system-atomic-minorsprotection#开发步骤)。当查询到系统未成年人模式已关闭或订阅系统未成年人模式关闭事件，需要记录单独关闭的标记为false。
3. 当系统未成年人模式已开启，用户需要关闭元服务的未成年人模式时调用[verifyMinorsProtectionCredential](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#verifyminorsprotectioncredential)方法拉起验证系统未成年人模式密码页面。验证成功后才可关闭，同时记录单独关闭的标记为true。
  ```
  // 查询当前设备是否支持此系统能力
  if (canIUse('SystemCapability.AuthenticationServices.HuaweiID.MinorsProtection')) {
    try {
      // 查询是否支持系统未成年人模式
      if (minorsProtection.supportMinorsMode()) {
        // 此示例为代码片段，实际需在自定义组件实例中使用，并传入有效的Context上下文对象
        minorsProtection.verifyMinorsProtectionCredential(this.getUIContext().getHostContext())
          .then((result: boolean) => {
            hilog.info(0x0000, 'testTag', `Succeeded in getting verify result is: ${result.valueOf()}`);
            // 使用结果判断验密是否通过，执行后续流程，验证成功后，关闭元服务的未成年人模式，同时记录单独关闭的标记为true，需要缓存该标记
          })
          .catch((error: BusinessError<Object>) => {
            dealVerifyAllError(error);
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
      'The current device does not support the invoking of the verifyMinorsProtectionCredential interface.');
  }
  ```
  ```
  function dealVerifyAllError(error: BusinessError<Object>): void {
    hilog.error(0x0000, 'testTag', `Failed to verify. Code: ${error.code}, message: ${error.message}`);
  }
  ```
