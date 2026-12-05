---
title: "使用断点"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-arkts-breakpoint
fileName: ide-debug-arkts-breakpoint
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 应用调试 > 代码调试 > ArkTS代码调试"
updated: "2026-11-28 01:34:20"
---
# 使用断点

DevEco Studio ArkTS代码调试支持行断点、日志断点等多种类型的断点，这些断点可以触发不同的操作。

#### 行断点

行断点是最常见的类型，用于在指定的代码行暂停应用的执行，在暂停时，可以检查变量，对表达式求值，然后逐行执行，以确定运行时错误的原因。

如需添加行断点，请按以下步骤操作：

1. 找到需要暂停执行的代码行。
2. 点击该代码行的左侧边线，或将光标置于该行上并按**Ctrl + F8**（macOS为**Command+F8**）。
  当设置断点时，相应的代码行旁边会出现一个红点，如图。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/cFOMKn3HTAqQSQ1-Gx22ZQ/zh-cn_image_0000002793023456.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=B93A30A24EF5240B47EBBBC94CF5834862149CC1C99358ADD85D83DFA36F8426)
  在设置的断点红点处，单击鼠标右键，在Condition中可以设置条件断点，此类断点仅在满足特定条件时暂停应用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/cyXHyvuHSsqzDHk8xhQ4eA/zh-cn_image_0000002793023462.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=F658526396E53E7ACBF4A685C811E061EE87C2655179600D5406572018E94B34)
3. 点击Debug图标![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/UWdy_7E4SPaNWI54g9DGpw/zh-cn_image_0000002821823399.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=33684CCF715428BF54B0F8B2EDA051A4C536563EC70A33CBAA670A7CFBF4B5D6)，开始调试。如果您的应用已经在运行，请点击Attach Debugger to Process图标![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/jU9mXKMMRG2171-_0-9hpQ/zh-cn_image_0000002793023452.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=08993227FE33C0E1FD46EF2BF1C8733925995A6C1C97F6439060F8513FA7B83F)。
  当应用运行到断点处，会在断点处停住，并高亮显示。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/jC-DCU1WR4m3uw-S3CbM2A/zh-cn_image_0000002793023458.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=A759A58C3C04D894051BDA36A1005CF607D49AB4F9F431594A7A9FE0CB9C0E43)

#### 日志断点

在[BreakPoints](#section168791742202819)某个断点的配置中，勾选以下类型的Log，可以使进程运行到断点时在Console窗口打印相应日志。

- 勾选"Breakpoint hit"message，程序运行到断点时，打印“Breakpoint reached”。
- 勾选Stack trace，程序运行到断点时，打印当前线程的堆栈。
- 勾选Evaluate and log，并添加表达式，程序运行到断点时，打印表达式的值。

未勾选Enable的断点不会打印日志，未勾选Suspend execution的断点会打印日志，不满足所设置的Condition的断点不会打印日志。

#### 临时断点

在[BreakPoints](#section168791742202819)某个断点的配置中，勾选**Remove once hit**，该断点只生效一次，生效后该断点会被删除。

#### 函数断点

从DevEco Studio 6.0.0 Beta2版本开始，支持在ArkTS代码中设置函数断点。

函数断点也叫方法断点或符号断点，使用函数名设置断点，当程序运行到对应函数时，中断进程。

在[BreakPoints](#section168791742202819)中，点击**+ > ArkTS Symbolic Breakpoints**，在弹出窗口中填写函数名，添加函数断点。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/eg5-SbIOTQCwdq81QywfhQ/zh-cn_image_0000002821743387.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0817FB79338EC70CE08CA4966D240738D7F9D0487D7D37BA54877D66984BA5E) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/taPFCSZxShSzWerI9HchTA/zh-cn_image_0000002821743383.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=87D3900BD9F1760E14FF05D937AD120C11283FAE81E9A26D94C1DC07EC4C0FFF)

DevEco Studio 6.0.1 Release及以下版本，调试过程中如果命中在C++断点，则无法添加和移除ArkTS函数断点，6.0.2 Beta1及以上版本，支持添加和移除。

#### 异常断点

异常断点会在应用执行时发生异常的地方暂停应用。

在[BreakPoints](#section168791742202819)中，勾选**ArkTS/JS Exception Breakpoints**，开启异常断点。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/CXpZbc2tQpmPzDkgKdTpYw/zh-cn_image_0000002821823395.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=91C6889C42BCAF6AF80A4AC569CB687DA458AC60F9CAD6A6B7679F0025FCF31D)

当调试应用程序中出现异常时，会在异常处高亮，并且代码左侧有![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/-N3Sd_kMQya2b9o4cyp8sw/zh-cn_image_0000002821823407.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A6EB2DD1125EFBE4281B3719C86A513D46732E87A5224602AD27B1529330376)标志，并展示当前Frames和Variable，以及错误信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/mTSMBAMdRF-ZrX3if-rBuQ/zh-cn_image_0000002821823389.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F4D90A1858EAF8917378875A8ADC35C2249778565BD18DCB3661DDE9B9C2DB3)

#### 断点管理

在设置的程序断点红点处，单击鼠标右键。然后单击**More**或按快捷键**Ctrl+Shift+F8**（macOS为**Shift+Command+F8**），可以管理断点。

或者在“Debug”窗口中点击**View Breakpoints** 图标![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/_UmhdgGWRTenyIUD676nrg/zh-cn_image_0000002793023444.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=120B3CCC129E7BBE3B339F38228F2AECEF2F96D619A9EFA59E22E2746DE763F4)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/jWauG2eXSfi8Hamqi7VXcw/zh-cn_image_0000002821743399.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC9FB0687CC15ACCAED8333BAE0DA105CCD809D6C3EDA66066E5FCA7BDF5DCB0)
