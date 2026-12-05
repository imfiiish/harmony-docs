---
title: "更新房间信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-updateroomproperties-csharp-0000002395350489
fileName: gameobe-updateroomproperties-csharp-0000002395350489
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > C# SDK使用指导 > 管理房间"
updated: "2026-10-26 08:59:31"
---
# 更新房间信息

通过本章的指导开发，您可实现对房间的信息（如房间名称、房间ID、房主ID、房间是否私有化、自定义房间属性、房间是否锁定等）进行更新操作。

#### 前提条件

玩家为房主身份。

#### 开发步骤

1. 调用Room.UpdateRoomProperties方法更新房间信息。
  - 服务开通时，默认使用Web Socket协议，建议UpdateRoomProperties的第二个参数设置为null，更新结果可以通过步骤2、3获取。
    ```
    Room room = Global.Room; // 通过Global类的room属性获取Room对象
    
    UpdateRoomPropertiesConfig updateRoomPropertiesConfig = new UpdateRoomPropertiesConfig() {
        CustomRoomProperties = "{CustomRoomProperties}", // 房间自定义属性
        OwnerId = "{OwnerId}",              // 房主ID
        IsPrivate = 0,                // 房间是否私有：0表示公开，1表示私有
        RoomName = "{RoomName}",             // 房间名称
        IsLock = 0,                   // 房间是否锁定：0表示非锁定，1表示锁定
        RoomType = "{RoomType}",            // 房间类型，比如“高手区”、“菜鸟区”
    }; 
    Room.UpdateRoomProperties(updateRoomPropertiesConfig, null);
    ```
  - 如果您当前在使用UDP协议，建议您根据如下示例代码更新玩家自定义属性。
    ```
    Room room = Global.Room; // 通过Global类的room属性获取Room对象
    
    UpdateRoomPropertiesConfig updateRoomPropertiesConfig = new UpdateRoomPropertiesConfig() {
        CustomRoomProperties = "{CustomRoomProperties}", // 房间自定义属性
        OwnerId = "{OwnerId}",              // 房主ID
        IsPrivate = 0,                // 房间私有：0表示公开，1表示私有
        RoomName = "{RoomName}",             // 房间名称
        IsLock = 0,                   // 房间是否锁定：0表示非锁定，1表示锁定
        RoomType = "{RoomType}",            // 房间类型，比如“高手区”、“菜鸟区”
    }; 
    Room.UpdateRoomProperties(updateRoomPropertiesConfig, res =>
    {
    	if (res.RtnCode == 0)
    	{
    		// 更新房间信息成功
    	}
    	else
    	{
    		// 更新房间信息失败
    	}
    });
    ```
2. 当更新房间信息成功时，该玩家（即房主）可通过实现Room.OnRoomPropChangeSuccess委托收到更新成功的事件通知。
  ```
  Global.room.OnRoomPropChangeSuccess = () => {
       // 更新房间信息成功
  };
  ```
3. 当更新房间信息失败时，该玩家（即房主）可通过实现Room.OnRoomPropChangeFailed委托收到更新失败的事件通知。
  ```
  Global.room.OnRoomPropChangeFailed = () => {
       // 更新房间信息失败
  };
  ```
4. 当房主更新房间信息成功后，房间所有玩家可通过实现Room.OnRoomPropertiesChange委托收到通知并同步更新房间信息。
  ```
  Global.Room.OnRoomPropertiesChange = roomInfo => 
  // 通过Global类的Room属性获取Room对象，绑定监听事件
  {
     // 同步更新房间信息;
  };
  ```
