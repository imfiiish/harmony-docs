---
title: "SystemChangedEvent"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/event-systemchangedevent-0000002477302565
fileName: event-systemchangedevent-0000002477302565
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 花瓣游戏数据驱动（PGD） > C# > Event"
updated: "2026-10-26 08:59:39"
---
# SystemChangedEvent

| Class/Struct Info |
| --- |
| public readonly struct SystemChangedEvent : IEvent 系统变化事件结构体，当系统状态发生变化时触发。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| ChangeType | SystemChangeType | 变化类型。 |
| System | PgdSystemBase | 系统引用。 |
| Field | string | 变化字段名。 |
| Value | object | 变化值。 |
