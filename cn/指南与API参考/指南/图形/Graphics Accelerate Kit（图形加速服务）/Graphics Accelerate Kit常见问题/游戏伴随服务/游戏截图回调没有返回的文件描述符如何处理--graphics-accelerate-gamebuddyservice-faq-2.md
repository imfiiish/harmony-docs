---
title: "游戏截图回调没有返回的文件描述符如何处理"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/graphics-accelerate-gamebuddyservice-faq-2
fileName: graphics-accelerate-gamebuddyservice-faq-2
lang: cn
section: "指南与API参考 > 指南 > 图形 > Graphics Accelerate Kit（图形加速服务） > Graphics Accelerate Kit常见问题 > 游戏伴随服务"
updated: "2026-11-30 07:05:02"
---
# 游戏截图回调没有返回的文件描述符如何处理

可能原因及处理方式：

1. **游戏处于后台**：游戏截图功能在游戏处于后台时[onGameSnapshot](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/graphics-accelerate-gamebuddyservice#ongamesnapshot)不会触发回调。请确保游戏在前台时再获取截图。
2. **服务未就绪**：游戏伴随服务可能尚未完成初始化，请等待1秒后再尝试获取截图。
