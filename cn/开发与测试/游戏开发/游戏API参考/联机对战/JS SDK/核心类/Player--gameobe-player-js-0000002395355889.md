---
title: "Player"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-player-js-0000002395355889
fileName: gameobe-player-js-0000002395355889
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 联机对战 > JS SDK > 核心类"
updated: "2026-10-26 08:59:38"
---
# Player

| Class Info |
| --- |
| export class Player 联机对战玩家构造类。 |

#### Constructors

| Constructor Name |
| --- |
| [constructor](#section931693334716)(customStatus: number, customProperties: string) 构造Player类的新实例。 |

#### Property Summary

| Name | Type | Description |
| --- | --- | --- |
| appId | string | 应用ID。 |
| roomId | string | 房间ID。 |
| groupId | string | 队伍ID。 |
| openId | string | 玩家ID，长度取值范围为[1, 128]。 说明： 可以是您的游戏在第三方平台生成的玩家ID，或者是您的自建账号体系生成的玩家ID。 |
| playerId | string | 玩家联机对战账号ID。 说明： 联机对战服务在初始化后，根据玩家ID为玩家生成的联机对战账号ID。 |
| customStatus | number | 自定义玩家状态。 |
| customProperties | string | 自定义玩家属性，长度最大不超过2048个字符。 |
| [onCustomStatusChangeSuccess](#section11321164309) | function | 修改玩家状态成功监听。 |
| [onCustomStatusChangeFailed](#section82771544514) | function | 修改玩家状态失败监听。 |
| [onCustomPropertiesChangeSuccess](#section0422125712917) | function | 修改玩家属性成功监听。 |
| [onCustomPropertiesChangeFailed](#section124234571292) | function | 修改玩家属性失败监听。 |

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| void | [updateCustomStatus](#section138221670168)(status: number) 更新玩家自定义状态。 |
| void | [updateCustomProperties](#section154168844210)(customProperties: string) 更新玩家自定义属性。 |

#### Constructors

#### constructor

| Constructor |
| --- |
| constructor(customStatus: number, customProperties: string) 构造Player类的新实例。 |

**Parameters**

| Name | Description |
| --- | --- |
| customStatus | 选填，自定义玩家状态。 |
| customProperties | 选填，自定义玩家属性，长度最大不超过2048个字符。 |

#### Properties

#### onCustomStatusChangeSuccess

| Property |
| --- |
| onCustomStatusChangeSuccess(callBack: onCustomStatusChangeSuccessCallBack) 修改玩家状态成功监听。 |

Sample Code

```
player.onCustomStatusChangeSuccess(() => {
  // 修改玩家状态成功后，做相关游戏逻辑处理
});
```

#### onCustomStatusChangeFailed

| Property |
| --- |
| onCustomStatusChangeFailed(callBack: onCustomStatusChangeFailedCallBack) 修改玩家状态失败监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| error | [GOBEError](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-gobeerror-js-0000002395195989) | 回调参数。 |

Sample Code

```
player.onCustomStatusChangeFailed((error) => {
  // 修改玩家状态失败后，做相关游戏逻辑处理
});
```

#### onCustomPropertiesChangeSuccess

| Property |
| --- |
| onCustomStatusChangeSuccess(callBack: onCustomPropertiesChangeSuccessCallBack) 修改玩家属性成功监听。 |

Sample Code

```
player.onCustomPropertiesChangeSuccess(() => {
  // 修改玩家属性成功后，做相关游戏逻辑处理
});
```

#### onCustomPropertiesChangeFailed

| Property |
| --- |
| onCustomPropertiesChangeFailed(callBack: onCustomPropertiesChangeFailedCallBack) 修改玩家属性失败监听。 |

**CallBack Parameters**

| Name | Type | Description |
| --- | --- | --- |
| error | [GOBEError](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-gobeerror-js-0000002395195989) | 回调参数。 |

Sample Code

```
player.onCustomPropertiesChangeFailed((error) => {
  // 修改玩家属性失败后，做相关游戏逻辑处理
});
```

#### Methods

#### updateCustomStatus

| Method |
| --- |
| updateCustomStatus(status: number) 更新玩家自定义状态。 |

**Parameters**

| Name | Description |
| --- | --- |
| status | 新的自定义玩家状态。 |

Sample Code

```
let newStatus = xxx;
player.updateCustomStatus(newStatus);
```

#### updateCustomProperties

| Method |
| --- |
| updateCustomProperties(customProperties: string) 更新玩家自定义属性。 |

**Parameters**

| Name | Description |
| --- | --- |
| customProperties | 玩家自定义属性。 |

Sample Code

```
let newProperty = 'xxx';
player.updateCustomProperties(newProperty);
```
