---
title: "如何解决Windows系统使用DevEco Studio时SDK卸载失败，报“Unable to rename the file. Cause:Unable to delete D:\xxx\default”错误"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-project-management-15
fileName: faqs-project-management-15
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 工程管理"
updated: "2026-10-27 03:14:44"
---
# 如何解决Windows系统使用DevEco Studio时SDK卸载失败，报“Unable to rename the file. Cause:Unable to delete D:\xxx\default”错误

**问题描述**

Windows系统使用DevEco Studio时，SDK卸载失败，提示错误信息。

Unable to rename the file. Cause: Unable to delete D:\\xxx\\default.

**解决方案**

1、启动任务管理器。

2、切换到“性能”选项卡。

3、点击下方“打开资源监视器”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/UxYDZZ1BSVaOogGQG7nHew/zh-cn_image_0000002624638340.png?HW-CC-KV=V1&HW-CC-Date=20261205T121400Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D0285F7013BD9903C7F24C66E7D410C059A409191A9D26AEB55E57A9CEF52E8)

4、将路径 D:\xxx\default 粘贴到关联句柄窗口右侧的搜索栏中，按回车键搜索占用的进程，然后结束该进程。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/VvN4o-pBTOO4X2cbS4Iceg/zh-cn_image_0000002654837745.png?HW-CC-KV=V1&HW-CC-Date=20261205T121400Z&HW-CC-Expire=31536000000&HW-CC-Sign=7EC72E689BBF6A102AC7F7595D90096D9CA1C0C812DBF177DE02314E64612D9C)
