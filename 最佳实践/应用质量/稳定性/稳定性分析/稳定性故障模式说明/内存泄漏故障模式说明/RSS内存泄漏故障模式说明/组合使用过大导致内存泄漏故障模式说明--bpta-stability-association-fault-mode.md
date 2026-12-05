---
title: "组合使用过大导致内存泄漏故障模式说明"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-association-fault-mode
fileName: bpta-stability-association-fault-mode
lang: cn
section: "最佳实践 > 应用质量 > 稳定性 > 稳定性分析 > 稳定性故障模式说明 > 内存泄漏故障模式说明 > RSS内存泄漏故障模式说明"
updated: "2026-11-30 08:04:56"
---
# 组合使用过大导致内存泄漏故障模式说明

#### 概述

NativeHeap过大、匿名映射过大、文件映射过大等单类问题各自未必触发RSS泄漏管控。这些单类问题叠加累积后极易突破系统阈值，同样会引发RSS内存泄漏。本文聚焦于此类组合内存过大场景，为开发者提供分析方法与优化建议。

#### 问题分析思路

#### 运维态问题分析思路

开发者可以参考[基础日志分析方法](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section112542151112)分析轻量化Smaps维测日志，将所有内存按照内存类别（Category）聚类并按照总内存占用排序，选取TOP3占用的内存类型作为本次问题分析的重点。结合[内存栈日志获取方法](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section18531162841113)获取到的内存栈日志后，还可以按照[内存栈日志分析方法](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section94641340515)对调用栈进行分析并找到优化点。

如果怀疑的内存类型为NativeHeap堆内存，还可以参考[运维态问题分析方法](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section174994597510)中提供的思路进行分析。

#### 开发态问题分析思路

如果应用发生了RSS内存泄漏，参考[开发态问题分析方法](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section1663214591559)找到占比TOP3的内存类型。然后根据[内存栈日志分析方法](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview#section94641340515)分析录制后的内存调用栈，确定可疑内存泄漏点。

#### 案例分析

为直观展示组合过大导致内存泄漏的问题定位方法，下文结合NativeHeap与匿名映射组合过大导致内存泄漏的负向案例介绍了开发态与运维态下的问题分析过程。

#### 案例：NativeHeap与匿名映射组合过大导致内存泄漏

此负向案例为应用NativeHeap内存过大与匿名映射组合过大，系统检测到应用发生RSS内存泄漏后在前台管控此应用，最终造成应用闪退故障。

**运维态分析思路**

- 通过订阅资源泄漏事件，在沙箱中接收到故障日志/data/storage/el2/log/resourcelimit/RESOURCE_OVERLIMIT_XXXX_XXXX.log。
- 在故障日志中找到关键字LOGGER_MEMCHECK_SAMPLIFY_SMAPS_INFO，并读取数据如下：
  ```
  LOGGER_MEMCHECK_SAMPLIFY_SMAPS_INFO
      Size         Rss        Swap                Category      Counts    Name
       512           0          52       arkts-static heap           2    [anon:ArkTs Static Object Space]
       512           0         288       arkts-static heap           2    [anon:ArkTs Static Non Movable Space]
   4150716     2253640       18176          AnonPage other          61    [anon]
   1778944         120         804             ark ts heap          19    [anon:ArkTS Heap]
      3328         232        2380             ark ts heap           4    [anon:ArkTS Heapnon movable space]
       512           8           8             ark ts heap           2    [anon:ArkTS Heapread only space]
       256           4          44             ark ts heap           1    [anon:ArkTS Heapshared non movable space]
       256          28          20             ark ts heap           1    [anon:ArkTS Heapshared read only space]
     40960           0       40480             ark ts heap           1    [anon:ArkTS Heapshared huge object space]
      6144         292        5740             ark ts heap           1    [anon:ArkTS Heapappspawn space]
      1792         236        1196             ark ts heap           6    [anon:ArkTS Heapsemi space]
      2560         188        1540             ark ts heap           8    [anon:ArkTS Heapshared appspawn space]
       256         104         120             ark ts heap           1    [anon:ArkTS Heapshared old space]
  33554432           0         120          arkweb-pa heap           5    [anon:partition_alloc]
       148         144           4          FilePage other           4    /system/bin/appspawn
        36          20          16             native heap           1    [anon:native_heap:meta]
      2180        1852          20                     .so           4    /system/lib/ld-musl-aarch64.so.1
      2992          60          20          AnonPage other           1    [anon:ld-musl-aarch64.so.1.bss]
        28           8          12                     .so           4    /system/lib64/chipset-sdk-sp/libclang_rt.ubsan_minimal.so
         4           0           4          AnonPage other           1    [anon:ArkTS Code:/etc/abc/framework/arkCommon.abc]
     34844         980        1020             native heap          21    [anon:native_heap:jemalloc meta]
   7391744     3783808      989812             native heap          16    [anon:native_heap:jemalloc]
       284         256           8                     .so           4    /system/lib64/chipset-sdk-sp/libunwinder.z.so
         8           8           0          AnonPage other           1    [anon:libunwinder.z.so.bss]
        84          80           0                     .so           4    /system/lib64/chipset-sdk-sp/libhitrace_meter.so
         4           4           0          AnonPage other           1    [anon:libhitrace_meter.so.bss]
  ......
  ```
- 分析Smaps维测日志，并按照Category列进行聚类，对每种类型的Rss列、Swap列求和，得到每种内存类型的申请总量，经过排序发现占比最大的为NativeHeap堆内存（占用约4.5GB）和匿名映射内存（占用约2.1GB）：
  ```
     Size         Rss        Swap                Category      Counts    Name
   4150716     2253640       18176          AnonPage other          61    [anon]
  ......
     34844         980        1020             native heap          21    [anon:native_heap:jemalloc meta]
   7391744     3783808      989812             native heap          16    [anon:native_heap:jemalloc]
  ......
  ```
- 优先分析占用最高的NativeHeap堆内存，参考内存栈日志获取方法获取轻量化NMD维测日志以及内存调用栈后，按照运维态问题分析思路进行下一步分析：
  - 分析以下NMD维测日志得出：402653184字节的内存共申请了4831838208字节，导致应用NativeHeap堆内存过大。
    ```
    ******************************
    LOGGER_MEMCHECK_SAMPLE_NMD_INFO
                size       allocated         nmalloc         ndalloc
                   8          380464          335069          287511
                  16          595840          234006          196766
                  32         4292576          288151          154008
                  48         7271040          310762          159282
                  64         7685056          567100          447021
                  80         4250640          106810           53677
                  96         1257792           32049           18947
                 112         1301552           14495            2874
                 128         2095232           27505           11136
                 160          770080            9013            4200
       ......
              393216          393216               3               2
              458752          458752               1               0
              524288         1048576               3               1
              655360          655360               6               5
              917504          917504               2               1
             1048576         2097152               3               1
             1835008         1835008               2               1
             8388608         8388608               2               1
           402653184      4831838208              12               0
    ************ endl ************
    ```
  - 参考内存栈日志分析方法选中Native Heap泳道并找到内存申请异常的内存及其调用栈如下图所示。从图中可以看出这份内存栈共申请了12次402653184字节大小的内存块，总共申请了4.5GB内存，恰好与分析NMD维测日志得到的结果一致，进一步证实此调用栈为泄漏的内存栈。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/WI5I6_OeT7ilCgL1ZmAjiw/zh-cn_image_0000002729611093.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=E110DCD1D8EC12F0B4C2CBF030871F9433B9ABE4A0A1F450E7163F2A27CFCF63)
  - 分析内存调用栈指向的代码段，发现应用正在循环申请超大内存但是未释放，最终导致NativeHeap内存占用过大。内存调用栈指向的代码段如下图所示：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/OT-AKfoPQhSsgzFxbkmGBA/zh-cn_image_0000002699891766.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=77573343CB79B3E3D79CC2DC57D5FB54674CDA203402E243365A540F4DBA1C86)
- 再分析占用第二大的匿名页内存，并找到匿名映射过大的原因，具体步骤如下：
  - 参考内存栈日志分析方法选中VM:others泳道并按Bytes列从大到小排序，找到内存申请异常的内存及其调用栈如下图所示：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/6KXlK1uwTmuhPHPBnSJT-g/zh-cn_image_0000002699731880.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=FDD8619B60C9F5070B70982420D8C3FBC2F13CEAC07668C2FBFC3FB584799116)
  - 分析内存调用栈指向的代码段，发现应用通过Native层MmapMemoryLeak()函数申请一次超大匿名页内存且未释放。累计申请过多导致匿名页内存过大。内存调用栈指向的代码段如下图所示：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/LnZwA6UXT1CDrFH060ARIA/zh-cn_image_0000002729491135.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=B027D9B9C5D6022767741E12251BFD5F4067E4209F32917105EF9A296666DA17)

**开发态分析思路**

对于开发态存在的问题，开发者大致能够推断出当前出现RSS内存泄漏的测试场景。尝试复现此场景并使用DevEco Studio中Profiler工具的Allocation功能抓取内存异常增长点。具体分析步骤如下：

- 完成录制后，单击下图1处Memory的options按钮展开观察内存类型，并在下图2处选择除了GL、Graph外的所有内存复选框。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/XgeX9h-9RzWBXZfOgdhsRw/zh-cn_image_0000002729611095.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=52F14918C32EEC228EDF97C774FD79E64008C509301FDD1282F4CF0F3B191CA9)
- 展开Memory泳道，观察每个时刻各子类型内存占比与增长趋势如下图：Native Heap和AnonPage Other两个泳道存在明显增长趋势，应该优先排查这两处内存是否存在泄漏。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/FvUceLkEQ3-feg2zu8rong/zh-cn_image_0000002699891768.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=08327128AB373CD3D6BC32DE7F0FF6458FE9766A008C6AC264BE71BBB8D7B3FE)

- 选中Native Heap泳道并找到内存申请异常的内存及其调用栈如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/psIrQpqyR3y1hqrMCyUDrA/zh-cn_image_0000002699731882.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=504B6767FC866E2D2DE1790BDA10F5C791C4707EC4E445C11CD66ABB4EF85DB8)
- 分析内存调用栈指向的代码段，发现应用正在循环申请超大内存但是未释放，最终导致NativeHeap内存占用过大。内存调用栈指向的代码段如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/xVK9lcsURBiezczlqMxeNA/zh-cn_image_0000002729491137.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=B38656905D56D6C805B4C11E011FC0C69436561B63616A09573B2D893F352F9B)
- 选中VM:others泳道并按Sizes列从大到小排序，找到内存申请异常的内存及其调用栈如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/zW5aVZxjQF2KlURMGxtUAQ/zh-cn_image_0000002729611097.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=5874EF20C76ADCE9FD9E3F9A4E6E70A359CD27918A7B0B9F5E631FE8C71618A8)
- 分析内存调用栈指向的代码段，发现应用通过Native层MmapMemoryLeak()函数申请一次超大匿名页内存且未释放。累计申请过多导致匿名页内存过大。内存调用栈指向的代码段如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/MkfZ8pGNSSWu9UwBu3P5UA/zh-cn_image_0000002699891770.png?HW-CC-KV=V1&HW-CC-Date=20261205T121457Z&HW-CC-Expire=31536000000&HW-CC-Sign=50A737904B20D801C57D3199D4D361B1FC8BFCCBEE7E2B7E8B499359A64E61A4)

**修复建议**

对于NativeHeap堆内存过大：分配与释放必须严格成对匹配，确保每次malloc()或new操作都有对应的free()或delete操作，重置指针前先释放旧内存。同时应借助RAII机制管理异常分支中的资源释放，并减少函数内多处return路径带来的重复释放代码，从源头规避遗漏风险。

对于匿名映射过大：需全面梳理代码执行流，涵盖异常跳转、循环迭代与异步信号上下文，严格保证mmap()与munmap()成对出现，避免内存泄漏。

组合过大导致RSS内存泄漏问题，优先分析内存占用最大的子内存类型，可以参考[RSS内存泄漏故障模式概述](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-rssleak-fault-mode-overreview)定界至具体二级根因，再根据不同的二级根因跳转至对应的故障模式说明查找问题分析方法。
