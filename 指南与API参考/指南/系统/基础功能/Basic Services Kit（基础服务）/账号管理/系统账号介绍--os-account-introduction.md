---
title: "系统账号介绍"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/os-account-introduction
fileName: os-account-introduction
lang: cn
section: "指南与API参考 > 指南 > 系统 > 基础功能 > Basic Services Kit（基础服务） > 账号管理"
updated: "2026-11-30 07:14:24"
---
# 系统账号介绍

#### 系统账号ID体系

在HarmonyOS中，每个系统账号在创建时都会被分配一个唯一的整型标识，称为**系统账号ID**，对应[OsAccountInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-osaccount#osaccountinfo)中的localId字段。系统账号ID按用途可划分为以下类别：

| 范围 | 类别 | 用途 |
| --- | --- | --- |
| ID=0 | 系统级公共服务账号 | 系统级服务与应用安装并运行在此账号下。 |
| ID=1 | 企业级公共服务账号 | 企业级服务与应用安装并运行在此账号下。 |
| ID=2~99 | 预留的系统账号 | 系统预留，暂未定义。 |
| ID=100+ | 自然人用户账号 | 由自然人使用的账号，ID从100开始。 |

各类系统账号下应用的安装规格，请参考[应用安装说明文档](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/bm-tool#userid)。

#### 相关文档

- OsAccountInfo
