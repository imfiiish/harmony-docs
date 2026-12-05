---
title: "CreateGroupConfig"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-creategroupconfig-js-0000002395196005
fileName: gameobe-creategroupconfig-js-0000002395196005
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > JS SDK > 对象定义 > 客户端对象 > 队伍配置"
updated: "2026-10-26 08:59:41"
---
# CreateGroupConfig

| Interface Info |
| --- |
| export interface CreateGroupConfig 创建队伍方法参数。 |

#### Property Summary

| Name | Type | Mandatory/Optional | Description |
| --- | --- | --- | --- |
| maxPlayers | number | Mandatory | 队伍最大支持人数，取值范围为[1, 100]。 |
| groupName | string | Optional | 队伍名称。 |
| customGroupProperties | string | Optional | 自定义队伍属性，最大支持2048个字符。 |
| isLock | number | Optional | 队伍是否禁止加入。 0：不禁止1：禁止 默认值为0。 |
| isPersistent | number | Optional | 是否持久化。 0：不持久化1：持久化 默认值为0。 |
