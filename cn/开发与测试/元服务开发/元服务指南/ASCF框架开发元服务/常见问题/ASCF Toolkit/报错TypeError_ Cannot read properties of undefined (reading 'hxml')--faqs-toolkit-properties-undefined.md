---
title: "报错TypeError: Cannot read properties of undefined (reading 'hxml')"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/faqs-toolkit-properties-undefined
fileName: faqs-toolkit-properties-undefined
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ASCF框架开发元服务 > 常见问题 > ASCF Toolkit"
updated: "2026-11-27 07:14:55"
---
# 报错TypeError: Cannot read properties of undefined (reading 'hxml')

**问题现象：**

使用命令行转换工具时报错：“TypeError: Cannot read properties of undefined (reading 'hxml')”

**解决措施：**

检查小程序类型是否正确，检查小程序app.json中pages属性的第一个页面是否包含正确的文件格式，如index.wxml/index.axml。
