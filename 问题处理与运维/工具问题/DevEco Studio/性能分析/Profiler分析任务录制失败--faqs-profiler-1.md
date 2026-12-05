---
title: "Profiler分析任务录制失败"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-profiler-1
fileName: faqs-profiler-1
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 性能分析"
updated: "2026-10-27 03:14:35"
---
# Profiler分析任务录制失败

**问题现象**

单击Profiler深度分析任务的启动录制按钮后，录制失败。

- DevEco Studio提示任务启动或录制失败。

- Session列表中任务显示异常图标。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/vFU7L0ciQzqDZhR3Snb7hg/zh-cn_image_0000002624638714.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF4DAB57D3FD7077C9C00FB6EA601EBBDE0E155558BD9A16502046EAAF138172)

**解决措施**

启动深度分析任务录制后，将经历初始化、录制和停止录制后分析及组装数据三个阶段。每个阶段都可能遇到任务录制失败的问题，具体原因包括连接断开、插件错误和设备状态异常。

请参考以下步骤进行操作。

1. 确保设备亮屏运行。

1. 尝试重新推送包到设备，或者重启应用和服务。
2. 重启设备。
3. 重启DevEco Studio。
