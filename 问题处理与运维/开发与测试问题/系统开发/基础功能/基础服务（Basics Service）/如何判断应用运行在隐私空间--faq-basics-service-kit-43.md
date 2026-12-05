---
title: "如何判断应用运行在隐私空间"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faq-basics-service-kit-43
fileName: faq-basics-service-kit-43
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 基础功能 > 基础服务（Basics Service）"
updated: "2026-10-27 03:22:26"
---
# 如何判断应用运行在隐私空间

#### 问题现象

需要判断出当前的运行环境是否在隐私空间中，在官网文档中没有找到对应API可以判断。

隐私空间：设置->隐私和安全->隐私空间。

#### 解决方案

可以通过[getOsAccountType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-osaccount#getosaccounttype9)来判断。回调中的OsAccountType表示当前进程所属的系统账号的账号类型。

| 名称 | 值 | 说明 |
| --- | --- | --- |
| ADMIN | 0 | 管理员账号。 |
| NORMAL | 1 | 普通账号。 |
| GUEST | 2 | 访客账号。 |
| MAINTENANCE | 512 | 维修账号。 |
| PRIVATE | 1024 | 隐私账号。 |
| END | 1025 | OsAccountType的上限值。 |

当返回1024时表示在隐私空间中运行。
