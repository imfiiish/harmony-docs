---
title: "hdc无法安装包"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-performance-analysis-kit-72
fileName: faqs-performance-analysis-kit-72
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 运维"
updated: "2026-10-27 03:20:03"
---
# hdc无法安装包

**问题现象**

1. hdc list targets只显示一台手机连接，但执行hdc install安装命令还是报错：[Fail]ExecuteCommand need connect-key? please confirm a device by help info。
2. 安装命令报错：code:9568xxx error: ...。

**可能原因**

1. 设备未正常识别。
2. bm命令返回错误信息。

**解决措施**

1. 可参考常见问题设备无法识别解决，hdc list targets可正常识别设备后再进行安装包操作。
2. bm工具侧问题可参考bm工具错误码分析定位。
