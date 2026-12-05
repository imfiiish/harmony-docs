---
title: "录制结束时提示录制失败，无录制文件生成"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-test-12
fileName: faqs-app-test-12
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用测试"
updated: "2026-10-27 03:14:44"
---
# 录制结束时提示录制失败，无录制文件生成

**可能原因**

录制能力依赖的uitest检测能力被其他程序占用。

**解决措施**

重启手机或使用命令以杀死该服务，命令如下：

```
hdc shell killall -9 uitest
```
