---
title: "ProcessRunningInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-processrunninginfo
fileName: js-apis-inner-application-processrunninginfo
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Ability Kit（程序框架服务） > ArkTS API > 接口依赖的元素及定义 > application"
updated: "2026-11-30 07:24:14"
---
# ProcessRunningInfo

运行进程信息，可以通过appManager中[getProcessRunningInfos](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-application-appmanager#appmanagergetprocessrunninginfosdeprecated)方法来获取运行进程信息。

- 本模块接口从API version 9 开始废弃，建议使用ProcessInformation9+替代。
- 本模块首批接口从API version 8 开始支持。

#### 导入模块

```
import appManager from '@ohos.application.appManager';
```

#### 属性

**系统能力**：SystemCapability.Ability.AbilityRuntime.Mission

| 名称 | 类型 | 只读 | 可选 | 说明 |
| --- | --- | --- | --- | --- |
| pid | number | 否 | 否 | 进程ID。 |
| uid | number | 否 | 否 | 应用程序的UID。 |
| processName | string | 否 | 否 | 进程名称。 |
| bundleNames | Array<string> | 否 | 否 | 进程中所有运行的Bundle名称。 |

**示例：**

```
import appManager from '@ohos.application.appManager';
import { BusinessError } from '@ohos.base';

appManager.getProcessRunningInfos().then((data) => {
    console.info(`success: ${JSON.stringify(data)}`);
}).catch((error: BusinessError) => {
    console.error(`failed: ${JSON.stringify(error)}`);
});
```
