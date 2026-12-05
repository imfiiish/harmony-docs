---
title: "FaultLog"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-fault-log
fileName: ide-fault-log
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 日志与故障分析 > 故障分析"
updated: "2026-11-28 01:33:36"
---
# FaultLog

当应用运行发生错误导致应用进程终止时，应用将会抛出错误日志以通知应用崩溃的原因，开发者可通过查看错误日志分析应用崩溃的原因及引起崩溃的代码位置。

FaultLog由系统自动从设备进行收集，包括如下几类故障信息：

- AppFreeze
- CPP Crash
- JS Crash
- System Freeze
- ASan
- HWASan
- TSan
- UBSan

调试模式（debug和attach）下，DevEco Studio会屏蔽当前工程的App Freeze和System Freeze等超时检测，避免调试过程出现超时检测影响开发者调试。

当前支持屏蔽的App Freeze故障类型：

- THREAD_BLOCK_3S/THREAD_BLOCK_6S：应用主线程卡死检测，卡住3秒/6秒。
- APP_INPUT_BLOCK：输入响应超时。

当前支持屏蔽的System Freeze故障类型：

- LIFECYCLE_TIMEOUT：app、ability生命周期切换超时。

#### 查看FaultLog日志

#### 查看设备历史抛出的FaultLog日志

打开FaultLog窗口，将显示当前选中设备抛出的所有FaultLog日志。

FaultLog故障信息左侧按照**应用/元服务包名 > 故障类型 > 故障时间**结构组成，选中具体的故障日期，则会在右侧展示详细的故障信息，并对部分关键信息进行高亮展示，便于开发者进行故障定位。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/Xm4GvEnSS-qhjUFRtjbZHg/zh-cn_image_0000002792863822.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=2351DB27C6D4A3F91C46E1ECFD1F992AECFB11DB5E15E614409A54418FDE22E7)

#### 查看设备实时抛出的FaultLog日志

当设备抛出FaultLog日志时，DevEco Studio将弹出消息提示框，点击**Jump to Log**即可跳转至FaultLog窗口查看日志信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/ChjnfppXT_CXF105SI4jqQ/zh-cn_image_0000002821743729.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A611637F4CCA61432C2B5700B7588A54F4D0B0EBC9353B14A2B0A598B643A91)

#### 跳转至引起错误的代码行

若抛出的FaultLog中的堆栈信息中的链接或偏移地址指向的是当前工程中的某行代码，该段信息将会被转换为超链接形式，点击后可跳转至对应代码行。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/3xjIUuKJSVy0aec46VAKmg/zh-cn_image_0000002792863824.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=A8CE9BE9B04B3B9B73DB67C7F283D1FC75E8D39D851727CD48CB9334CE6C3190)

#### 导出日志

开发者可将当前显示的日志信息保存到本地，以便进一步分析。可根据需要选择保存当前选中节点的日志或保存所有日志。

- 保存当前选中节点的日志：
  - 在当前选中节点右键点击Export FaultLog。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/YqKS1X_-TDqzPm6-6XAmog/zh-cn_image_0000002821743733.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F2F0E1800F7B0EF2D2E9E05419B0C27C2264D357264E6C6B5E8130BB63BF3BB)
  - 点击Export FaultLog按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/0R5t90zFRw-CFRN6f3wXrg/zh-cn_image_0000002793023786.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=F84D719F0A3E4CAC6A3266FCE8C307282B12B2CCADDDFA6BE53B127C024085E2)，弹出子选项后进一步点击Export Selected FaultLog。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/O5wKGBvmSzaJ6wxUDXocLQ/zh-cn_image_0000002821823735.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=B54C419F7A3845E0627ADCFF8DE73B78A58759D7C1E89659E84FD165974A473F)
- 保存所有日志：点击Export FaultLog按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/l3gA4AWkTHmIV300MH2Ihg/zh-cn_image_0000002821743727.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC71BC48E6C973CF2B136CECF4C9844B6526A74AA51021D20C1EFDFA68376F39)，弹出子选项后进一步点击Export All FaultLog。
