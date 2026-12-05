---
title: "更新玩家自定义状态"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-updatecustomstatus-csharp-0000002395190585
fileName: gameobe-updatecustomstatus-csharp-0000002395190585
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > C# SDK使用指导 > 管理房间"
updated: "2026-10-26 08:59:29"
---
# 更新玩家自定义状态

通过对玩家的自定义状态进行更新，可用于实现房间内玩家准备和取消准备等功能。

#### 前提条件

玩家已进入房间。

#### 开发步骤

1. 调用Player.UpdateCustomStatus方法更新玩家自定义状态。
  - 服务开通时，默认使用Web Socket协议，建议UpdateCustomStatus的第二个参数设置为null，更新结果可以通过步骤2、3获取。
    ```
    Player player = Global.player; // 通过Global类的player属性获取Player对象
    int playerChangeStatus = 0;
    player.UpdateCustomStatus(playerChangeStatus, null);
    ```
  - 如果您当前在使用UDP协议，建议您根据如下示例代码更新玩家自定义状态。
    ```
    Player player = Global.player; // 通过Global类的player属性获取Player对象
    int playerChangeStatus = 0;
    player.UpdateCustomStatus(playerChangeStatus, res =>
    {
    	if (res.RtnCode == 0)
    	{
    		// 接口调用成功
    	}
    	else
    	{
    		// 接口调用失败
    	}
    });
    ```
2. 当更新自定义状态成功时，该玩家可通过实现Player.OnCustomStatusChangeSuccess委托收到更新成功的事件通知。
  ```
  Global.player.OnCustomStatusChangeSuccess = () => {
       // 更新玩家自定义状态成功
  };
  ```
3. 当更新自定义状态失败时，该玩家可通过实现Player.OnCustomStatusChangeFailed委托收到更新失败的事件通知。
  ```
  Global.player.OnCustomStatusChangeFailed = () => {
       // 更新玩家自定义状态失败
  };
  ```
4. 当玩家更新自定义状态成功时，房间内所有玩家可通过实现Room.OnUpdateCustomStatus委托收到事件通知。
  ```
  Global.Room.OnUpdateCustomStatus = (res) => {    // 通过Global类的Room属性获取Room对象，绑定监听事件
      // 更新消息
  };
  ```
