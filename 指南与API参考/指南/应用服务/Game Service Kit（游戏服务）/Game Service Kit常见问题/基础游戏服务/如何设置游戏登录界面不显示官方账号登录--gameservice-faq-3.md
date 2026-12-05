---
title: "如何设置游戏登录界面不显示官方账号登录"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/gameservice-faq-3
fileName: gameservice-faq-3
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Game Service Kit（游戏服务） > Game Service Kit常见问题 > 基础游戏服务"
updated: "2026-11-30 07:09:18"
---
# 如何设置游戏登录界面不显示官方账号登录

在游戏调用[unionLogin()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/gameservice-gameplayer#gameplayerunionlogin)接口时，将thirdAccountInfos参数传空数组，即可实现玩家登录游戏时不展示联合登录面板，默认使用华为账号登录。
