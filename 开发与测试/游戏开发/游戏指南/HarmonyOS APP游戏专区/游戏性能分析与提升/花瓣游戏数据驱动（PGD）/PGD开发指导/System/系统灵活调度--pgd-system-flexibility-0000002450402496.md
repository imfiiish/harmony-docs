---
title: "系统灵活调度"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/pgd-system-flexibility-0000002450402496
fileName: pgd-system-flexibility-0000002450402496
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 花瓣游戏数据驱动（PGD） > PGD开发指导 > System"
updated: "2026-10-26 08:59:21"
---
# 系统灵活调度

#### 灵活调度模式

PGD通过给系统添加内置定时器，支持灵活控制系统的调度时机。System灵活调度功能支持两种模式：

#### 设置System更新频率

单位：帧/次。

例如SetTickRate(2)表示系统每2帧更新一次。该模式仅跟帧数有关，跟帧时间长短无关，因此更新间隔不是固定时长。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/zWI60Ub2S2qf3WJV2Fx7Ww/zh-cn_image_0000002450562524.png?HW-CC-KV=V1&HW-CC-Date=20261205T121337Z&HW-CC-Expire=31536000000&HW-CC-Sign=5FA7EBD9E43B4AFC6D19757DBEE13339ED2DA712A311EC072F4ED119EA50BD15)

#### 设置System更新间隔

单位：秒/次。

例如，SetTickInterval(0.033)表示系统每0.033s更新一次，即33ms更新一次。该模式是固定时长更新，从而达到FixedUpdate效果。对于设置更新间隔，PgdTimer内部有几个关键参数：fixedInterval记录设置的更新间隔；TimeElapsed记录累计时间，当累计时间超过fixedInterval，PgdTimer激活状态置为*true*，后处理时将TimeElapsed按照fixedInterval取余；lastTime记录前一帧的时间，用于更新TimeElapsed。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/vsfkJC9SRJaQikdpd7dqnw/zh-cn_image_0000002483642153.png?HW-CC-KV=V1&HW-CC-Date=20261205T121337Z&HW-CC-Expire=31536000000&HW-CC-Sign=31446D773EA8621A8E8566264535B29A4BB39502C6C72E0588AEB459BD50FD20)

| 帧数 | 说明 |
| --- | --- |
| 第1帧 | 初始状态，所有值为0。 |
| 第2帧 | currentTime = 0.033sTimeElapsed = TimeElapsed + currentTime - lastTime = 0 + 0.033 - 0 = 0.033lastTime = currentTime = 0.033TimeElapsed超过了设置的间隔，PgdTimer激活，系统执行更新逻辑后处理将PgdTimer去激活，并对TimeElapsed取余，因此最后TimeElapsed = 0 |
| 第3帧 | currentTime = 0.083sTimeElapsed = TimeElapsed + currentTime - lastTime = 0 + 0.083 - 0.033 = 0.050lastTime = currentTime = 0.083TimeElapsed超过了设置的间隔，PgdTimer激活，系统执行更新逻辑后处理将PgdTimer去激活，并对TimeElapsed取余，因此最后TimeElapsed = 0.017 |
| 第4帧 | currentTime = 0.183sTimeElapsed = TimeElapsed + currentTime - lastTime = 0.017 + 0.183 - 0.083 = 0.117lastTime = currentTime = 0.183TimeElapsed超过了设置的间隔，PgdTimer激活，系统执行更新逻辑后处理将PgdTimer去激活，并对TimeElapsed取余，因此最后TimeElapsed = 0.018 |
| 第5帧 | currentTime = 0.194sTimeElapsed = TimeElapsed + currentTime - lastTime = 0.018 + 0.194 - 0.183 = 0.029lastTime = currentTime = 0.194TimeElapsed未超过设置的间隔，系统不执行更新逻辑后处理对TimeElapsed取余，因此最后TimeElapsed = 0.029 |
| 第6帧 | currentTime = 0.21sTimeElapsed = TimeElapsed + currentTime - lastTime = 0.029 + 0.21 - 0.194 = 0.045lastTime = currentTime = 0.21TimeElapsed超过了设置的间隔，PgdTimer激活，系统执行更新逻辑后处理将PgdTimer去激活，并对TimeElapsed取余，因此最后TimeElapsed = 0.012 |

#### 设置系统定时器

```
// 设置更新频率，单位为帧/次
var moveSystem = new MoveSystem().SetTickRate(2); // MoveSystem每2帧更新1次
var systemEnableSystemCollection1 = new PgdSystemCollection().SetTickRate(2); // 系统集合每2帧更新1次

// 设置更新间隔，单位为秒/次
var detectSystem = new DetectSystem().SetTickInterval(0.033); // DetectSystem每0.033s(33ms)更新1次
var systemEnableSystemCollection2 = new PgdSystemCollection().SetTickInterval(0.033); // 系统集合每0.033s(33ms)更新1次

// 通过PgdTimer设置系统定时器
PgdTimer timer = new PgdTimer(2); // 创建更新频率2帧/次的定时器
var turnSystem = new TurnSystem().SetTimer(timer); // TurnSystem每2帧更新1次
var systemEnableSystemCollection3 = new PgdSystemCollection().SetTimer(timer); // 系统集合每2帧更新1次
```

#### 暂停定时器

```
var moveSystem = new MoveSystem().SetTickRate(2);
var systemEnableSystemCollection1 = new PgdSystemCollection().SetTickRate(2);

// 暂停更新定时器
moveSystem.PauseTimer();
systemEnableSystemCollection1.PauseTimer();

// 恢复更新定时器
moveSystem.PasueTimer(false);
systemEnableSystemCollection1.PauseTimer(false);
```

#### 清除定时器

```
var moveSystem = new MoveSystem().SetTickRate(2);
var systemEnableSystemCollection1 = new PgdSystemCollection().SetTickRate(2);

// 清除定时器状态，系统恢复每帧更新
moveSystem.Timer.Clear();
systemEnableSystemCollection1.Timer.Clear();
```
