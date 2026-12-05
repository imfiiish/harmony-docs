---
title: "在macOS上使用Profiler录制数据时，必现trace相关泳道显示“No Data”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-profiler-13
fileName: faqs-profiler-13
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 性能分析"
updated: "2026-10-27 03:14:45"
---
# 在macOS上使用Profiler录制数据时，必现trace相关泳道显示“No Data”

**问题现象**

在macOS上使用Profiler录制数据时，可能必现trace相关泳道显示“No Data”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/5CkfPO7GR46LxzjS-CQFfw/zh-cn_image_0000002624478814.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=C930F6D2A35A4E276F2B3940A97114ED5881991F4E279B60C60F2F61ADD45374)

**问题原因**

当前macOS型号的芯片不支持trace_streamer解析，导致在录制数据时，trace相关泳道显示“No Data”。

**根因验证**

可以通过以下步骤验证：

1. 在macOS的DevEco Studio安装目录下，找到trace_streamer.exe所在的目录。
2. 使用命令行工具，运行trace_streamer.exe 1.htrace -e 1.db命令来解析一个trace文件。
3. 如果命令执行结果为zsh: bad CPU type in executable，说明当前macOS芯片不支持trace_streamer解析。

**解决措施**

由于提供的trace_streamer.exe二进制文件是针对x86架构的，如果macOS使用的是ARM架构，则无法支持。可以通过安装Rosetta转义层来解决此问题。
