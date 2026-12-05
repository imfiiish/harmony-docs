---
title: "元服务与系统联动切换未成年人模式"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-system-atomic-minorsprotection
fileName: account-system-atomic-minorsprotection
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ArkTS开发元服务 > 元服务开发指导 > 经营履约能力开发 > 账号 > 未成年人模式 > 元服务与系统实现未成年人模式联动"
updated: "2026-11-27 07:15:24"
---
# 元服务与系统联动切换未成年人模式

#### 场景介绍

在未成年人模式下，元服务可通过以下两种方式获取系统未成年人模式状态，与系统未成年人模式进行联动：

1. 查询系统的未成年人模式是否开启：元服务启动时，可调用[getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync)接口，主动查询系统的未成年人模式状态；如系统未成年人模式为开启状态，则应自动开启元服务的未成年人模式；如系统未成年人模式为关闭状态，则应自动关闭元服务的未成年人模式。
2. 订阅[系统未成年人模式开启/关闭事件](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-guide-atomic-notification-events#事件说明)感知系统的未成年人模式状态：元服务进程存在时，可订阅系统的未成年人模式公共事件，当订阅到系统未成年人模式开启或关闭时，元服务可自动进行未成年人模式状态切换。

以上两种方式都需要元服务实现，若开发者不实现订阅系统未成年人模式公共事件，则元服务无法实时感知系统未成年人模式的变化。

示例：当元服务处于前台时，若开发者未实现订阅系统未成年人模式公共事件，用户从控制中心开启系统未成年人模式后，当前元服务将无法实时感知系统未成年人模式的变化。

#### 业务流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/L-Geg9TtQx6dfMXlh5ONng/zh-cn_image_0000002796898412.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC1A3FEDA8D0D76826CA6D6A348662320FBB814975435F23CF2B4DCB856B1E6D)

流程说明：

1. 用户打开元服务时，元服务通过订阅[系统未成年人模式开启/关闭事件](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-guide-atomic-notification-events#事件说明)感知系统未成年人模式的状态变化。如果订阅到系统未成年人模式开启事件，则开启元服务的未成年人模式，如果订阅到系统未成年人模式关闭事件，则展示内容不做限制，并关闭元服务的未成年人模式。
2. 调用[getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync)或[getMinorsProtectionInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo)获取系统未成年人模式的开启状态和年龄段信息，如果系统未成年人模式未开启，则展示内容不做限制。如果系统未成年人模式已开启，则需要根据返回的年龄段做内容分级，而且需开启元服务的未成年人模式。

#### 接口说明

以下是元服务与系统联动切换未成年人模式的相关接口说明，更多接口及使用方法请参见[API参考](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection)。

| 接口名 | 描述 |
| --- | --- |
| [getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync)(): [MinorsProtectionInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#minorsprotectioninfo) | 同步接口，获取系统未成年人模式的开启状态，以及年龄段信息。 |
| [getMinorsProtectionInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo)(): Promise<[MinorsProtectionInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#minorsprotectioninfo)> | 异步接口，获取系统未成年人模式的开启状态，以及年龄段信息。 |

1. 在开启系统未成年人模式时如果选择关闭USB调试，导致开发者调试模式被禁用，开发者可以进入设置-系统-开发者选项，点击USB调试开关，会校验健康使用设备密码，校验成功后可解除开发者调试模式限制。
2. 如开发者重新开启USB调试开关后，发现DevEco Studio工具上hilog日志未恢复到断连之前，请执行“hdc shell hilog -G 16M”来扩大hilog日志缓存区，若hilog日志仍无法完全展示，可取出hilog日志本地查看。更多命令请参见[hilog](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hilog)。
3. 如开发者需要频繁使用系统未成年人模式开启状态或者年龄段信息，建议在获取结果后进行缓存，并通过订阅[系统未成年人模式开启/关闭事件](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-guide-atomic-notification-events#事件说明)来刷新系统未成年人模式开启状态或者年龄段信息，避免重复调用接口带来的性能损耗。
4. 当设备处于开机未解锁状态下，开发者调用[getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync)接口时，其返回的minorsProtectionMode字段为false。

#### 开发前提

请先参考“开发准备”的[配置签名和指纹](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-atomic-sign-fingerprints)章节，通过自动签名方式完成签名信息的配置。请注意，该接口无需配置公钥指纹、Client ID，也无需申请账号权限。

#### 开发步骤

1. 导入[minorsProtection](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection)模块及相关公共模块。
  ```
  import { minorsProtection } from '@kit.AccountKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError, commonEventManager } from '@kit.BasicServicesKit';
  ```
2. 创建订阅者，订阅系统未成年人模式开启或关闭事件。推荐在元服务Ability的[onCreate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate)生命周期中调用。示例代码请参考[开发步骤](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-guide-atomic-notification-events#开发步骤)。
3. 选择以下一种方式获取系统未成年人模式的开启状态，以及年龄段信息。当元服务期望立即获取结果，推荐使用同步方式，当元服务期望使用非阻塞的方式调用接口，推荐使用Promise异步回调方式。推荐在自定义组件的[aboutToAppear](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-custom-component-lifecycle#abouttoappear)生命周期或者元服务Ability的[onCreate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate)生命周期中调用，如开发者有频繁使用到系统未成年人模式开启状态或年龄段信息，开发者则需把获取到的系统未成年人模式开启状态或年龄段缓存下来，通过订阅[系统未成年人模式开启/关闭事件](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-guide-atomic-notification-events#事件说明)来刷新系统未成年人模式开启状态或年龄段。
  - 通过同步方式，调用[getMinorsProtectionInfoSync](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfosync)获取系统未成年人模式的开启状态，以及年龄段信息。
    ```
    // 查询当前设备是否支持此系统能力
    if (canIUse('SystemCapability.AuthenticationServices.HuaweiID.MinorsProtection')) {
      try {
        // 查询是否支持系统未成年人模式
        if (minorsProtection.supportMinorsMode()) {
          const minorsProtectionInfo: minorsProtection.MinorsProtectionInfo =
            minorsProtection.getMinorsProtectionInfoSync();
          // 获取系统未成年人模式开启状态
          const minorsProtectionMode: boolean = minorsProtectionInfo.minorsProtectionMode;
          // 如开发者有频繁使用到系统未成年人模式开启状态，这里则需缓存系统未成年人模式开启状态
          hilog.info(0x0000, 'testTag',
            `Succeeded in getting minorsProtectionMode is: ${minorsProtectionMode.valueOf()}`);
          // 系统未成年人模式已开启，获取年龄段信息
          if (minorsProtectionMode) {
            const ageGroup: minorsProtection.AgeGroup | undefined = minorsProtectionInfo.ageGroup;
            if (ageGroup) {
              hilog.info(0x0000, 'testTag', `Succeeded in getting lowerAge is: ${ageGroup.lowerAge}`);
              hilog.info(0x0000, 'testTag', `Succeeded in getting upperAge is: ${ageGroup.upperAge}`);
              // 根据年龄段刷新内容展示。如开发者有频繁使用到年龄段信息，这里则需缓存年龄段信息
            }
          } else {
            // 系统未成年人模式未开启，元服务需跟随系统未成年人模式，展示内容不做限制
          }
        } else {
          hilog.info(0x0000, 'testTag',
            'The current device environment does not support the youth mode, please check the current device environment.');
        }
      } catch (error) {
        hilog.error(0x0000, 'testTag',
          `Failed to invoke supportMinorsMode or getMinorsProtectionInfoSync. errCode: ${error.code}, errMessage: ${error.message}`);
      }
    } else {
      hilog.info(0x0000, 'testTag',
        'The current device does not support the invoking of the getMinorsProtectionInfoSync interface.');
    }
    ```
  - 通过Promise异步回调方式，调用[getMinorsProtectionInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/account-api-minorsprotection#getminorsprotectioninfo)获取系统未成年人模式的开启状态，以及年龄段信息。
    ```
    // 查询当前设备是否支持此系统能力
    if (canIUse('SystemCapability.AuthenticationServices.HuaweiID.MinorsProtection')) {
      try {
        // 查询是否支持系统未成年人模式
        if (minorsProtection.supportMinorsMode()) {
          minorsProtection.getMinorsProtectionInfo()
            .then((minorsProtectionInfo: minorsProtection.MinorsProtectionInfo) => {
              // 获取系统未成年人模式开启状态
              const minorsProtectionMode: boolean = minorsProtectionInfo.minorsProtectionMode;
              // 如开发者有频繁使用到系统未成年人模式开启状态，这里则需缓存系统未成年人模式开启状态
              hilog.info(0x0000, 'testTag',
                `Succeeded in getting minorsProtectionMode is: ${minorsProtectionMode.valueOf()}`);
              // 系统未成年人模式已开启，获取年龄段信息
              if (minorsProtectionMode) {
                const ageGroup: minorsProtection.AgeGroup | undefined = minorsProtectionInfo.ageGroup;
                if (ageGroup) {
                  hilog.info(0x0000, 'testTag', `Succeeded in getting lowerAge is: ${ageGroup.lowerAge}`);
                  hilog.info(0x0000, 'testTag', `Succeeded in getting upperAge is: ${ageGroup.upperAge}`);
                  // 根据年龄段刷新内容展示。如开发者有频繁使用到年龄段信息，这里则需缓存年龄段信息
                }
              } else {
                // 系统未成年人模式未开启，元服务需跟随系统未成年人模式，展示内容不做限制
              }
            })
            .catch((error: BusinessError<Object>) => {
              dealGetMinorsInfoAllError(error);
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
        'The current device does not support the invoking of the getMinorsProtectionInfo interface.');
    }
    ```
    ```
    function dealGetMinorsInfoAllError(error: BusinessError<Object>): void {
      hilog.error(0x0000, 'testTag', `Failed to getMinorsProtectionInfo. Code: ${error.code}, message: ${error.message}`);
    }
    ```
