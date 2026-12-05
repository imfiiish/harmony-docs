---
title: "日志打印"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-log-real-time-server-0000002361510728
fileName: gameobe-log-real-time-server-0000002361510728
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > 实时服务器开发指导 > 代码开发"
updated: "2026-10-26 08:59:32"
---
# 日志打印

您可以使用ActionArgs.SDK相关方法实现一些日志管理的业务逻辑，包括打印日志信息等使用场景。

#### 打印日志信息

例如，当获取缓存信息成功或失败时，服务端可通过[ActionArgs.SDK.log](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-actionargs-server-ts-0000002361676148#section331212595574)相关方法打印日志信息。

```
args.SDK.getCache('example').then( value => {
    args.SDK.log.info('getCache success');
}).catch( err => {
    args.SDK.log.error('getCache fail' + err);
});
```
