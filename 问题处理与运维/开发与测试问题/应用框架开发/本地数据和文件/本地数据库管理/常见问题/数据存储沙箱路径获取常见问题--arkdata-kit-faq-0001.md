---
title: "数据存储沙箱路径获取常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/arkdata-kit-faq-0001
fileName: arkdata-kit-faq-0001
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 本地数据库管理 > 常见问题"
updated: "2026-10-27 03:21:47"
---
# 数据存储沙箱路径获取常见问题

**Q：如何获知数据存储沙箱路径？**

**A**：

关系型数据库：

"/data/app/el2/100/database/(bundleName)/entry/rdb/"下的.db文件。

键值型数据库：

"/data/app/el2/100/database/(bundleName)/entry/kvdb/<系统默认生成文件名>/single_ver/main/"路径下的.db文件。

首选项：

"data/app/el2/100/base/(bundleName)/haps/entry/preferences"路径下的文件。

应用持久化存储路径：

"/data/app/el2/100/base/(bundleName)/haps/<模块名>/files/persistent_storage"。

通过[获取应用文件路径](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/application-context-stage#获取应用文件路径)获取kvStore、Rdb路径前缀databaseDir和preferences路径前缀preferencesDir，后面自行拼接。
