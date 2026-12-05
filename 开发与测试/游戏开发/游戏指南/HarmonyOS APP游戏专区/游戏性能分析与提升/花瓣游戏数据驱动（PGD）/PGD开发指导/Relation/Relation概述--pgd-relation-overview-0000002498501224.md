---
title: "Relation概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/pgd-relation-overview-0000002498501224
fileName: pgd-relation-overview-0000002498501224
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 花瓣游戏数据驱动（PGD） > PGD开发指导 > Relation"
updated: "2026-10-26 08:59:04"
---
# Relation概述

Relation是用于表示实体与目标的关系，在PGD中可通过该模块自定义关系。

方便后续说明，引入A -R-> B（V）为表示一个关系对，说明A与B之间存在某种关系R，关系对中存在值V，其中V可以为空。

关系支持如下特性：

- 一种关系可关联多个目标，例如A -R1-> B（V），A -R1-> C（V），A -R1-> D（V），B，C和D表示三个目标。
- A与B之间可存在多种关系，例如A -R1-> B（V），A -R2-> B（V），A -R3-> B（V），R1，R2和R3表示三种关系。
- 相同关系和相同目标多个添加会被覆盖，例如A -R-> B（V1），A -R-> B（V2），关系中值V1被V2覆盖。

使用关系功能一定程度上对性能存在影响，建议谨慎使用。
