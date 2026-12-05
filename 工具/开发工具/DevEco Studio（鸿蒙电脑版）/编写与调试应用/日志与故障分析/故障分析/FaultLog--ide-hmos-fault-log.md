---
title: "FaultLog"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-fault-log
fileName: ide-hmos-fault-log
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 日志与故障分析 > 故障分析"
updated: "2026-11-28 01:35:59"
---
# FaultLog

当应用运行发生错误使应用进程终止时，应用将会抛出错误日志以通知应用崩溃的原因，开发者可通过查看错误日志分析应用崩溃的原因及引起崩溃的代码位置。

FaultLog由系统自动从设备进行收集，包括如下几类故障信息：

- AppFreeze：应用冻屏。
- CPP Crash：C/C++运行时崩溃。
- JS Crash：JS运行时崩溃。
- System Freeze：系统无响应。
- ASan（Address-Sanitizer）：C/C++内存错误检测。
- HWASan（Hardware-Assisted Address Sanitizer）：硬件辅助的C/C++内存错误检测。
- TSan（ThreadSanitizer）：C/C++线程数据竞争检测。
- UBSan（Undefined Behavior Sanitizer）：C/C++未定义行为检测。

调试模式（debug和attach）下，DevEco Studio会屏蔽当前工程的AppFreeze和System Freeze等超时检测，避免调试过程出现超时检测影响开发者调试。

当前支持屏蔽的AppFreeze故障类型：

- THREAD_BLOCK_3S/THREAD_BLOCK_6S：应用主线程卡死检测，卡住3秒/6秒。
- APP_INPUT_BLOCK：输入响应超时。

当前支持屏蔽的System Freeze故障类型：

- LIFECYCLE_TIMEOUT：app、ability生命周期切换超时。

#### 查看FaultLog日志

#### 查看设备历史抛出的FaultLog日志

点击鸿蒙电脑DevEco Studio底部![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/v5dJqfnxQS2Rtgf8C6v3-A/zh-cn_image_0000002820681109.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=11B721067E6B04892A91E32016E321BAE92FC951A5A4EABD8804DEF02C6CC9E9)图标打开日志面板，选择FaultLog，将显示当前选中设备抛出的所有FaultLog日志。

FaultLog故障信息左侧按照**应用/元服务包名 > 故障类型 > 故障时间**结构组成，选中具体的故障日期，则会在右侧展示详细的故障信息，并对部分关键信息进行高亮展示，便于开发者进行故障定位。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/_w_wkXCCR5GSn17gcF7WdA/zh-cn_image_0000002820681105.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0CDB8ACA5733AFF783ACF9B71D919A7488674C61BDC113697C062FBB846EC65)

#### 查看设备实时抛出的FaultLog日志

当设备抛出FaultLog日志时，DevEco Studio将会弹出消息提示框，点击**Jump To Log**即可跳转至FaultLog窗口查看日志信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/8wI1m9J2TxmXomM4kDkLTA/zh-cn_image_0000002820681107.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=A9AB103D4047368C93016E8F35052E2EED1DB6EAD2F062D9B34E516F76CC424E)

#### 自动定位到最新FaultLog日志

在FaultLog窗口点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/c6XRxNZxSMGTp0ybDc6NEA/zh-cn_image_0000002820681113.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6D741BC10E8706D0E90A2C0C0EB6B17C9F1E7CBC2444301758A33510FCDA1E2)按钮，将自动选中当前最新的日志。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/WbiUL98rQbGLC3sBQyrLJA/zh-cn_image_0000002791841178.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA4A32F4667F9FE209A6BE2F00D41E449D648FBBA688C295700626E054AF5DBA)

#### 跳转至引起错误的代码行

若抛出的FaultLog中的堆栈信息中的链接或偏移地址指向的是当前工程中的某行代码，该段信息将会被转换为超链接形式，点击后可跳转至对应代码行。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/As7R90mQRUKHpUDCoRUMbg/zh-cn_image_0000002791841174.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=18CA5D2871E2DCF0A279A45587B37D7E00DB4B6E84D7DBF5C44B05CCE0BB9083)

#### 导出日志

开发者可将当前显示的日志信息保存到本地，以便进一步分析。可根据需要选择保存当前选中节点的日志或保存所有日志。

- 保存当前选中节点的日志：
  - 在当前选中节点右键点击导出故障日志。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/UJWSCdIjQISiEiCpOilhTw/zh-cn_image_0000002820681111.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D02F84F60C23858230D9841D05D888B7439AF6A349B697F2C598B9642D6AF6B)
  - 点击导出按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/s3jlH7VaRcqIxs5CVWH10w/zh-cn_image_0000002791841176.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=612459A7BAC234C59145AFEDB5457D3DCF1F8BDB2292A99D541BA6BA6B715AF8)，弹出子选项后进一步点击导出选中的故障日志。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/fP_-omijRh2cxFz1Tc95dg/zh-cn_image_0000002820681115.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F09621B38FABAE100472FEDAFAD71E03930643CE5461EB96C3E03C5370E4E9D)

- 保存所有日志：点击导出按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/6rQwhnoXQSKbiTLB5lsSCw/zh-cn_image_0000002791841170.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=560DB4614A07E976BCCA2A5FEC0F4A5D41449D480911C800421E356B9C1BF78A)，弹出子选项后进一步点击导出所有故障日志。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/lwD-utR9TNSazjXmhLce3w/zh-cn_image_0000002791841172.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=4FC8CA355694E4CE0807D754181F7A02107EC3178527368A4556BC458E03D074)
