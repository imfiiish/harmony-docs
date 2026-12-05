---
title: "设备投屏时，投屏画面持续加载中如何处理"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-utilities-cast-1
fileName: faqs-utilities-cast-1
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Testing > 实用工具 > 设备投屏"
updated: "2026-10-27 03:15:29"
---
# 设备投屏时，投屏画面持续加载中如何处理

打开cmd窗口，在设备上执行hdc指令删除该文件：

```
hdc shell rm -r /data/local/tmp/latestScreen.jpeg
```

重试设备投屏，如果获取页面仍失败，请重启设备后再次尝试。
