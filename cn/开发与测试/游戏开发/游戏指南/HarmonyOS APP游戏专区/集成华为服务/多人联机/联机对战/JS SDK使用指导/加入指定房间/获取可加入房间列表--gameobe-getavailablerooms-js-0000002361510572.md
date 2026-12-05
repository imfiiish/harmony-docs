---
title: "获取可加入房间列表"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-getavailablerooms-js-0000002361510572
fileName: gameobe-getavailablerooms-js-0000002361510572
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > JS SDK使用指导 > 加入指定房间"
updated: "2026-10-26 08:59:31"
---
# 获取可加入房间列表

除通过房间ID加入房间外，玩家还可以通过获取当前可加入的房间列表，选择加入某一个房间。

#### 前提条件

您已[初始化联机对战SDK](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-initializing-js-0000002395350377)。

#### 开发步骤

调用

Client.getAvailableRooms

方法获取可加入的房间列表。

当不传入roomType和roomTypeList这两个参数时，方法返回结果为当前应用下的所有可加入对战房间。不建议同时传入这两个参数，若同时传入，将返回两者合集中所有可加入对战房间。入参sync可用于查询帧同步中的房间和未开启帧同步的房间，默认为true。

```
let roomInfos = [];
let getAvailableRoomsConfig = {
   roomType: '蓝队',              // 房间类型
   offset: '0',                  // 偏移量
   limit: 30,                    // 单次请求获取的房间数量
   sync: true,                   // 是否返回帧同步中的房间
   roomTypeList: ['蓝队','红队'], // 房间类型列表
};
global.client.getAvailableRooms(getAvailableRoomsConfig).then((infos) => {
  // 查询房间列表成功
  roomInfos = infos.rooms;
  // 记录下次查询房间的偏移量
  getAvailableRoomsConfig.offset = infos.offset;
}).catch((e) => {
  // 查询房间列表失败
  roomInfos = [];
});
```
