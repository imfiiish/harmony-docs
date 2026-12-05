---
title: "Obtaining Memory Information of a Process"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-retrieve-process-memory-info
fileName: bpta-retrieve-process-memory-info
lang: en
section: "Best practices > Application Quality > Performance  > Performance Analysis > Analyzing Memory Usage Issues"
updated: "2026-11-23 13:53:00"
---
# Obtaining Memory Information of a Process

#### Using HiDumper to View Memory Information

To obtain memory information of the current application, perform the following steps:

1. Open a sample application and run **hdc shell "hidumper -s WindowManagerService -a '-a'"** to obtain its PID.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/sbHmnntyQ5OFSUYF96j9Ww/en-us_image_0000002795564976.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB8102A0D73159613D06AB99516C81212893C8E40D0FDCD3024236D3F7F6AD5E)
2. Input **hdc shell "hidumper --mem *[Pid]*"** and replace *[Pid]* with the PID of the application to obtain memory information of the application.

Generally, you only need to note the data in the **Pss Total** column, that is, the physical memory actually used by the application. As shown in the following figure, the application occupies a total of 26,279 KB memory, including 4,712 KB of the ArkTS heap (ArkTS heap memory) and 13,164 KB of the native heap.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/et_hFuVFR6GL7lGWidTtyw/en-us_image_0000002824005011.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=323AF1E67E6D94755A1A17B746F1FBE72769362A83BDBF36726D7A4C17C83C50)

#### Using Code to Obtain Memory Information of an Application

You can use the [@ohos.hidebug (HiDebug)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hidebug) API to obtain memory information of an application process. For details, see [Obtaining Memory Information](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hidebug-guidelines#获取内存信息).

#### Using onMemoryLevel() to Listen for Memory Changes

HarmonyOS provides the **onMemoryLevel()** API for you to listen for the system memory changes and adjust the application memory usage accordingly. The **onMemoryLevel()** API has three modes: [AbilityStage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitystage#abilitystage), [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-ability#abilityonmemorylevel), and [EnvironmentCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-environmentcallback).

- AbilityStage: When the code in HAP is loaded to the process for the first time, the system creates an AbilityStage instance. When the system determines to adjust the memory, the onMemoryLevel() method of the AbilityStage instance is called back.

- UIAbility: Ability is the base class of UIAbility, which provides the callback method for system memory changes.
- EnvironmentCallback: This module provides the ApplicationContext API for the application context to listen for system environment changes.

**MemoryLevel** can be set to **MEMORY_LEVEL_MODERATE**, **MEMORY_LEVEL_LOW**, or **MEMORY_LEVEL_CRITICAL**. **MEMORY_LEVEL_MODERATE** indicates that the current memory capacity is moderate, and the application can run properly with performance not compromised. **MEMORY_LEVEL_LOW** indicates that the current memory capacity is low, and the application should release unnecessary memory resources to avoid system freezing. **MEMORY_LEVEL_CRITICAL** indicates that the remaining memory capacity is insufficient, and applications should release resources as much as possible to ensure system stability and performance. You should take measures based on different memory levels, such as releasing resources and optimizing memory usage, to ensure that applications can run properly in different memory states. The following table defines **MemoryLevel**.

| Level | Value | Description |
| --- | --- | --- |
| MEMORY_LEVEL_MODERATE | 0 | The system memory capacity is moderate. The system may start to kill the process based on the LRU cache rule. |
| MEMORY_LEVEL_LOW | 1 | The system memory capacity is low. You need to release some unnecessary resources to improve the system performance. |
| MEMORY_LEVEL_CRITICAL | 2 | The system memory capacity is insufficient. You need to release unnecessary resources if possible because the system may kill all processes in the cache and start to kill the processes that should be running, such as the services running in the background. |

If an application has been frozen in the background, **onMemoryLevel** of **AbilityStage**, **UIAbility**, and **EnvironmentCallback** cannot be called back.
