---
title: "加入房间"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-joinroom-csharp-0000002361510616
fileName: gameobe-joinroom-csharp-0000002361510616
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > C# SDK使用指导 > 加入指定房间"
updated: "2026-10-26 08:59:30"
---
# 加入房间

当房主创建好房间后，其他玩家通过获取并传入房间ID或房间短码，即可加入到该房间中。此种方式主要适用于棋牌、格斗等游戏的好友约战游戏玩法。

#### 前提条件

- 您已初始化联机对战SDK。
- 玩家已获取房间ID或房间短码。

#### 开发步骤

1. 调用Client.JoinRoom方法并传入房间身份标识（房间ID或者房间短码），可加入到已创建的房间中。当加入房间失败时，该玩家可通过实现Client.OnJoinRoomFailed委托收到失败事件通知。
  房主[创建房间](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-createjoinroom-csharp-0000002395350425)成功后，会生成一个房间ID和一个房间短码，其他玩家可凭借此房间ID或房间短码加入房间。
  - 根据房间ID加入房间。
    ```
    JoinRoomConfig joinRoomReq = new JoinRoomConfig()
    {
    	RoomId = "{RoomId}"// 通过房间ID加入房间
    };
    PlayerConfig playerInfo = new PlayerConfig()
    {
    	CustomPlayerStatus = 0,
    	CustomPlayerProperties = "{CustomPlayerProperties}"
    };
    // 当加入房间失败时，该玩家可通过实现如下委托收到失败事件通知
    Global.client.OnJoinRoomFailed = (res) => {
      // 加入房间失败通知
    };
    Global.client.JoinRoom(joinRoomReq, playerInfo, JoinRoomCallback); 
    public void JoinRoomCallback(JoinRoomBaseResponse res)
    {
            // 加入房间中
            if (res.RtnCode == (int)ErrorCode.COMMON_OK)
            {
                 // 将JoinRoom返回的房间对象加入Global类的Room属性中
                 Global.Room = res.Room;
            } else {
                // 加入房间失败
            }
    }
    ```
  - 根据房间短码加入房间。
    ```
    JoinRoomConfig joinRoomReq = new JoinRoomConfig()
    {
            RoomCode = "{RoomCode}" // 通过房间短码加入房间
    };
    PlayerConfig playerInfo = new PlayerConfig()
    {
    	CustomPlayerStatus = 0,
    	CustomPlayerProperties = "{CustomPlayerProperties}"
    };
    // 当加入房间失败时，该玩家可通过实现如下委托收到失败事件通知
    Global.client.OnJoinRoomFailed = (res) => {
      // 加入房间失败通知
    };
    Global.client.JoinRoom(joinRoomReq, playerInfo, JoinRoomCallback);
    public void JoinRoomCallback(JoinRoomBaseResponse res)
    {
            // 加入房间中
            if (res.RtnCode == (int)ErrorCode.COMMON_OK)
            {
                 // 将JoinRoom返回的房间对象加入Global类的Room属性中
                 Global.Room = res.Room;
            } else {
                // 加入房间失败
            }
    }
    ```
2. 当新玩家加入房间时，可通过实现Room.OnJoin委托收到事件通知。
  ```
  Global.Room.OnJoin = playerInfo => { // 通过Global类中的Room属性获取Room对象，绑定监听事件
    // 有玩家加入房间，做相关游戏逻辑处理
    if(playerInfo.playerId === Global.Room.playerId) {
      // 加入房间成功，做相关游戏逻辑处理
    }
  };
  ```
