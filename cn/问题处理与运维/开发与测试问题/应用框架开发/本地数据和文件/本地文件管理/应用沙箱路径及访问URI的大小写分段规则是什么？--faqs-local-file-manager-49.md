---
title: "应用沙箱路径及访问URI的大小写分段规则是什么？"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-local-file-manager-49
fileName: faqs-local-file-manager-49
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 本地文件管理"
updated: "2026-10-27 10:01:20"
---
# 应用沙箱路径及访问URI的大小写分段规则是什么？

**问题描述**

应用沙箱路径及访问URI的大小写分段规则是什么？

**解决措施**

在应用沙箱路径和URI中，常用目录名和文件名的大小写敏感规则如下表：

一、大小写不敏感目录

| path | URI | 当前目录及子目录是否不敏感 |
| --- | --- | --- |
| /storage/Users/currentUser/Download | file://docs/storage/Users/currentUser/Download | 是 |
| /storage/Users/currentUser/Documents | file://docs/storage/Users/currentUser/Documents | 是 |
| /storage/Users/currentUser/Desktop | file://docs/storage/Users/currentUser/Desktop | 是 |
| /data/storage/el2/distributedfiles/<bundleName> | file://<bundleName>/data/storage/el2/distributedfiles/<bundleName> | 是 |
| /data/storage/el2/cloud/<bundleName> | file://<bundleName>/data/storage/el2/distributedfiles/<bundleName> | 是 |

二、大小写敏感目录

| path | URI | 当前目录及子目录是否敏感 |
| --- | --- | --- |
| /storage/Users/currentUser | file://docs//storage/Users/currentUser | 是 |
| /data/storage/el1/base | file://<bundleName>/data/storage/el1/base | 是 |
| /data/storage/el1/database | file://<bundleName>/data/storage/el1/database | 是 |
| /data/storage/el2/base | file://<bundleName>/data/storage/el2/base | 是 |
| /data/storage/el2/cloud | file://<bundleName>/data/storage/el2/cloud | 否 |
| /data/storage/el2/database | file://<bundleName>/data/storage/el2/database | 是 |

**例1**：/storage/Users/currentUser/Download/AAA/BBB目录大小写分段规则如下。

| 目录层级 | 是否大小写敏感 |
| --- | --- |
| storage | 敏感 |
| Users | 敏感 |
| currentUser | 敏感 |
| Download | 不敏感 |
| AAA | 不敏感 |
| BBB | 不敏感 |
