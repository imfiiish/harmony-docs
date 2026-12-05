---
title: "DevEco Testing设备投屏时切换流畅模式提示暂不支持如何解决"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-utilities-cast-3
fileName: faqs-utilities-cast-3
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Testing > 实用工具 > 设备投屏"
updated: "2026-10-27 03:15:29"
---
# DevEco Testing设备投屏时切换流畅模式提示暂不支持如何解决

#### 问题现象

使用DevEco Testing的流畅模式进行设备投屏时提示“当前版本不支持流畅模式，请切换标准模式”。

#### 背景知识

DevEco Testing的[实用工具](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/tool)支持将设备界面实时投放到PC上，并支持在PC上对设备进行操作，如按键操作、查看设备/应用信息，文件管理、自定义指令等常用操作。

#### 问题定位

1. 连接设备，执行“hdc shell param set persist.ace.testmode.enabled 1”命令是否success。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/wCiNBpx6SL-MqNN5nxhfFg/zh-cn_image_0000002658803453.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB65BBAC0FE08B797E8AB39B6C2E5106B23543C828A8C7465F745D2642C9338E)
2. 执行“hdc shell pidof uitest”命令，查看是否存在被占用的线程。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/wvfSpwOSTqqZPqPazBz_fg/zh-cn_image_0000002628404190.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=F78DAF8FA68B158C009059E4D62026A9567BEC492A2DC2F8B57B87292C6EED7F)
3. 执行“hdc shell uitest start-daemon singleness”命令，检查是否有信息打印。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/oEwGTrZ5R_29BvoKT2z2gQ/zh-cn_image_0000002628564092.png?HW-CC-KV=V1&HW-CC-Date=20261205T121406Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E0736BDA51BA1F8F3FD4C93D68BE803944F40869AE9A6099CD772C6606FF1F6)

#### 分析结论

投屏通道被占用，需要清理被占用的通道。

#### 修改建议

1. 执行“hdc shell kill -9 41894”清理被占用的通道，其中41984是被占用的线程号。
2. 重启DevEco Testing客户端，选择流畅模式重新进行投屏。
