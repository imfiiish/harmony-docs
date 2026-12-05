---
title: "ArkWeb Render进程卡死故障模式说明"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-arkweb-render-freeze
fileName: bpta-arkweb-render-freeze
lang: cn
section: "最佳实践 > 应用质量 > 稳定性 > 稳定性分析 > 稳定性故障模式说明 > 应用冻屏故障模式说明"
updated: "2026-11-30 08:04:32"
---
# ArkWeb Render进程卡死故障模式说明

#### 概述

本文旨在指导HarmonyOS应用开发者如何定位因render卡死导致的应用冻屏（AppFreeze）问题。关于应用冻屏（AppFreeze）问题的检测原理和日志说明可先阅读[AppFreeze（应用冻屏）检测](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/appfreeze-guidelines)。

#### 线程执行繁忙

#### 根因描述

该问题通常由于业务下发任务过多，导致线程执行繁忙，甚至出现应用卡死。

#### 问题分析思路

请参考[栈顶在方舟运行时的应用冻屏问题定位实践](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-app-freeze-ark-runtime)。此类问题通常因业务下发的任务过多，需业务减少下发任务的数量。

#### 关键字

应用执行过慢甚至卡死闪退，生成的AppFreeze日志中，Total size of Immediate/High/Low events部分数值过高，一般来说，这三者的任务数总量相加超过400，应用就有发生freeze的风险。

#### 案例分析

以下构造任务下发过多的示例进行分析。

**问题现象**

应用卡顿甚至卡死，页面无法滑动，点击无响应。

**问题分析**

首先看AppFreeze日志，找到关键字Total size of Immediate/High/Low events，此时发现下发的任务过多。

```
 Total size of Immediate events : 14392
 High priority event queue information:
 Total size of High events : 1
 Low priority event queue information:
 Total size of Low events : 11
 Idle priority event queue information:
 Total size of Idle events : 1
 Total event size : 14470
Main handler dump end time: 2026-02-04 11:29:31.124
```

开启ffrt抓取trace（可参考[hitrace](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hitrace)抓取trace），从trace分析定位，搜索onSubmitUV找到相关的trace点，即可定位业务抛任务的任务名称。业务就可以根据任务名称排查任务过多的位置。

trace分析如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/FAk-GV30Tnu7nBtGTLIw5g/zh-cn_image_0000002666120049.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=B781FAE5D551FCD74A0EEB9623B67485FF75E910E0A0CF53754DC7FDD06C3B98)

在业务代码中搜索任务名称，可确定抛出任务过多的位置，从而减少抛出此类任务的数量。

**排查建议**

查找下发次数过多的任务，需要业务根据实际情况减少这类任务调用次数。

#### 执行耗时JS

#### 根因描述

执行耗时的JS代码，可能会导致render进程卡死，表现为页面冻结，无法响应滑动、点击等操作。

#### 问题分析思路

此类问题首先需要分析JS堆栈，开发者可以通过接入[onRenderProcessNotResponding()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-basic-components-web-events#onrenderprocessnotresponding12)接口来获取完整的JS堆栈查看根因。

#### 案例分析

本案例通过构造一个可以触发耗时JS操作的应用来进行问题说明。案例如下图：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/BRVGa5g8RwuuUuFkhdyTMA/zh-cn_image_0000002635680956.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=ADBDD1E4391FF354696550956451DB504BCD8C87C5C23B538F46C69F8FF56B7E)

**问题现象**

点击执行耗时JS按钮，触发耗时JS业务，此时页面卡死，无法框选示例文字，滑动等操作被阻塞。

**问题分析**

根据onRenderProcessNotResponding的回调函数，可以看到具体的JS堆栈。

```
05-27 16:17:58.866   24005-24005   A03D00/com.tes..._freeze/JSAPP  com.test.js_freeze    I     onRenderProcessNotResponding: [jsStack]= startInfiniteLoop (resource://rawfile/test.html:28:9)
                                                                                               executeHeavyJS (resource://rawfile/test.html:25:9)
                                                                                               <anonymous>:1:1, [process]=24151, [reason]=0、
```

查看对应的JS代码可知耗时代码如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/oFKtbfwoSHCjLp3SfdADAQ/zh-cn_image_0000002635840876.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=B800F3B3E25DC73A838BEDE660C38D35A8F8994714A8EEB54570D2C4201530CC)

**排查建议**

建议应用使用Web组件的[onRenderProcessNotResponding()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-basic-components-web-events#onrenderprocessnotresponding12)接口，再根据JS堆栈定位耗时的JS代码。
