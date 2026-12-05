---
title: "实现应用图标动态切换"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/appgallery-appinfo-use
fileName: appgallery-appinfo-use
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > AppGallery Kit（应用市场服务） > 图标管理服务"
updated: "2026-11-30 07:07:28"
---
# 实现应用图标动态切换

AppGallery Kit为使用动态图标的应用客户端提供查询动态图标信息、切换动态图标、恢复默认图标功能。

从版本5.0.3(15)开始，支持实现应用图标动态切换。

#### 场景介绍

- 查询动态图标信息
  应用内查询可选的动态图标信息。
- 切换动态图标
  用户点击切换可选的动态图标，系统切换对应的动态图标。
- 恢复默认图标
  用于停止已选择的动态图标，系统切换默认图标。

#### 业务流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/L4qNY_OaRNSffRhM4j1Wqw/zh-cn_image_0000002826512533.png?HW-CC-KV=V1&HW-CC-Date=20261205T121206Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B0CABD1865B5B1E83C54112F11C48C016C71CB1AA4A2E7FF6EAF720898B0704)

#### 查询动态图标信息

1. 用户查询可选的动态图标信息。
2. 调用接口queryDynamicIcons获取动态图标信息。
3. 接口返回动态图标信息给应用。
4. 应用返回结果给用户。

#### 切换动态图标

1. 用户需要切换动态图标。
2. 调用接口selectDynamicIcon切换动态图标。
3. 接口返回选择结果给应用。
4. 应用返回结果给用户。

#### 恢复默认图标

1. 用户需要恢复默认图标。
2. 调用接口disableDynamicIcon禁用动态图标。
3. 接口返回禁用结果给应用。
4. 应用返回结果给用户。

#### 约束与限制

- 图标管理服务不支持模拟器，请使用真机调试。
- 图标管理服务支持Phone、Tablet、PC/2in1设备。从5.1.0(18)版本开始，新增支持Wearable设备；从5.1.1(19)版本开始，新增支持TV设备；并且从API版本26.0.1开始，新增支持Car设备。

#### 接口说明

图标管理服务提供以下接口，具体API说明详见[接口文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/appgallery-appinfomanager)。

| 接口名 | 描述 |
| --- | --- |
| [queryDynamicIcons](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/appgallery-appinfomanager#appinfomanagerquerydynamicicons)(): Promise<[DynamicIconInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/appgallery-appinfomanager#dynamiciconinfo)[]> | 查询动态图标信息接口，用于查询动态图标信息。 |
| [selectDynamicIcon](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/appgallery-appinfomanager#appinfomanagerselectdynamicicon)(iconId: string): Promise<void> | 切换动态图标接口，用于切换动态图标。 |
| [disableDynamicIcon](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/appgallery-appinfomanager#appinfomanagerdisabledynamicicon)(): Promise<void> | 禁用动态图标接口，用于停止动态图标，恢复默认图标。 |

从版本6.0.0(20)开始，切换动态图标接口支持返回1006800013错误码。

#### 开发步骤

#### 查询动态图标信息

1. 导入appInfoManager模块及相关公共模块。
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { appInfoManager } from '@kit.AppGalleryKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. 调用[queryDynamicIcons](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/appgallery-appinfomanager#appinfomanagerquerydynamicicons)方法查询动态图标信息。
  ```
  try {
      appInfoManager.queryDynamicIcons().then((iconInfos: appInfoManager.DynamicIconInfo[]) => {
          hilog.info(0, TAG, `queryDynamicIcons success. iconInfos: ${JSON.stringify(iconInfos)}`);
          // ...
      }).catch((error: BusinessError) => {
          hilog.error(0, TAG,
              `queryDynamicIcons failed, code: ${error.code}, exception message: ${error.message}`);
          // ...
      })
  } catch (error) {
      hilog.error(0, TAG,
          `queryDynamicIcons exception, code: ${error.code}, exception message: ${error.message}`);
      // ...
  }
  ```

#### 切换动态图标

1. 导入appInfoManager模块及相关公共模块。
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { appInfoManager } from '@kit.AppGalleryKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. 调用[selectDynamicIcon](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/appgallery-appinfomanager#appinfomanagerselectdynamicicon)方法切换动态图标。
  ```
  public selectDynamicIcon(iconId: string) {
      try {
          appInfoManager.selectDynamicIcon(iconId).then(() => {
              hilog.info(0, TAG, `selectDynamicIcon success. iconId: ${iconId}`);
              // ...
          }).catch((error: BusinessError) => {
              hilog.error(0, TAG,
                  `selectDynamicIcon failed, code: ${error.code}, exception message: ${error.message}`);
              // ...
          });
      } catch (error) {
          hilog.error(0, TAG,
              `selectDynamicIcon exception, code: ${error.code}, exception message: ${error.message}`);
          // ...
      }
  }
  ```

#### 恢复默认图标

1. 导入appInfoManager模块及相关公共模块。
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { appInfoManager } from '@kit.AppGalleryKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. 调用[disableDynamicIcon](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/appgallery-appinfomanager#appinfomanagerdisabledynamicicon)方法恢复默认图标。
  ```
  try {
      appInfoManager.disableDynamicIcon().then(() => {
          hilog.info(0, TAG, `disableDynamicIcon success.`);
          // ...
      }).catch((error: BusinessError) => {
          hilog.error(0, TAG,
              `disableDynamicIcon failed, code: ${error.code}, exception message: ${error.message}`);
          // ...
      });
  } catch (error) {
      hilog.error(0, TAG,
          `disableDynamicIcon exception, code: ${error.code}, exception message: ${error.message}`);
      // ...
  }
  ```
