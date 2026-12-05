---
title: "如何处理UIViewer获取页面时，无论如何操作切换设备界面，UIViewer展示的都是同一个界面"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-utilities-uiviewer-1
fileName: faqs-utilities-uiviewer-1
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Testing > 实用工具 > UIViewer"
updated: "2026-10-27 03:15:29"
---
# 如何处理UIViewer获取页面时，无论如何操作切换设备界面，UIViewer展示的都是同一个界面

打开cmd窗口，在设备上执行hdc指令删除该文件：

```
hdc shell rm -r /data/local/tmp/latestScreen.jpeg
```

重试设备投屏。如果获取页面仍然显示同一界面，请重启设备后再次尝试。
