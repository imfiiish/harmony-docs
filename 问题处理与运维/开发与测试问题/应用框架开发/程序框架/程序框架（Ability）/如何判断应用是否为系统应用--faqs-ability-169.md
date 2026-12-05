---
title: "如何判断应用是否为系统应用"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ability-169
fileName: faqs-ability-169
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序框架 > 程序框架（Ability）"
updated: "2026-10-27 03:20:49"
---
# 如何判断应用是否为系统应用

#### 问题现象

需要对当前应用打开其他应用行为做限制时，希望不限制打开系统应用行为。如何根据包名判断应用是否为系统应用呢？

#### 解决方案

- 通过getBundleInfo()接口查询应用信息：（需要ohos.permission.GET_BUNDLE_INFO_PRIVILEGED权限）
  该接口的bundleFlags参数传入GET_BUNDLE_INFO_WITH_APPLICATION可以获取返回的[BundleInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-bundlemanager-bundleinfo#bundleinfo-1)中的[ApplicationInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-bundlemanager-applicationinfo#applicationinfo-1)，其中systemApp字段标识应用是否为系统应用，取值为true表示系统应用，取值为false表示非系统应用。
  **注意**：调用该接口需要[ohos.permission.GET_BUNDLE_INFO_PRIVILEGED](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/permissions-for-enterprise-apps#ohospermissionget_bundle_info_privileged)权限，该权限为系统级别权限，API 7-13该权限仅向系统应用开放；从API 14开始，开放范围从系统应用变更为企业普通应用。
  关键代码如下：
  ```
  import { bundleManager } from '@kit.AbilityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  @Entry
  @Component
  struct IsSystemApp {
    build() {
      Column({ space: 10 }) {
        Button('华为钱包是系统应用吗')
          .onClick(() => {
            let bundleName = 'com.huawei.hmos.wallet'; // 应用包名
            let bundleFlags = bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_APPLICATION; // 用于获取包含appInfo的bundleInfo
            let userId = 100;
            try {
              bundleManager.getBundleInfo(bundleName, bundleFlags, userId, (err, data) => {
                if (err) {
                  console.error(`getBundleInfo failed: ${err.message}`);
                } else {
                  console.info(`getBundleInfo successfully, isSystemApp: ${data.appInfo.systemApp}`);
                }
              });
            } catch (err) {
              let message = (err as BusinessError).message;
              console.error(`getBundleInfo failed: ${message}`);
            }
          });
      }
      .alignItems(HorizontalAlign.Center)
      .justifyContent(FlexAlign.Center)
      .height('100%')
      .width('100%');
    }
  }
  ```
- 通过hdc shell bm dump -n bundleName命令查询指定Bundle名称的详细信息：
  根据此命令返回的applicationInfo中的isSystemApp字段判断是否为系统应用，isSystemApp为true，则为系统应用。
