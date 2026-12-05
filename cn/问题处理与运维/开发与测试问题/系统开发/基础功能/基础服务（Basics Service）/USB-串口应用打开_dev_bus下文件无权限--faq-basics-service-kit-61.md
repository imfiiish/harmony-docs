---
title: "USB-串口应用打开/dev/bus下文件无权限"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faq-basics-service-kit-61
fileName: faq-basics-service-kit-61
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 基础功能 > 基础服务（Basics Service）"
updated: "2026-10-27 03:22:28"
---
# USB-串口应用打开/dev/bus下文件无权限

#### 问题现象

NAPI开发USB-串口应用（CH340转换），打开/dev/bus下文件提示Error: Permission denied。

#### 解决方案

/dev下文件的读写权限不对外开放，如果需要对设备操作，可以用[usbManager.getFileDescriptor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-usbmanager#usbmanagergetfiledescriptor)接口。
