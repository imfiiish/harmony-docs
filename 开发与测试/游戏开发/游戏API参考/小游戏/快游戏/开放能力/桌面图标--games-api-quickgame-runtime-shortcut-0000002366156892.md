---
title: "桌面图标"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-runtime-shortcut-0000002366156892
fileName: games-api-quickgame-runtime-shortcut-0000002366156892
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 小游戏 > 快游戏 > 开放能力"
updated: "2026-10-26 08:59:40"
---
# 桌面图标

从1078版本开始，接口前缀由hbs修改为qg，原hbs仍支持。

#### 接口定义

| 接口 | 描述 |
| --- | --- |
| [qg.hasShortcutInstalled(Object object)](#section111516252313) | 获取桌面图标是否创建。 |
| [qg.installShortcut(Object object)](#section19206171192917) | 创建桌面图标。 |

#### qg.hasShortcutInstalled(Object object)（1075+）

- 描述
  获取桌面图标是否创建。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | success | function | O | 成功回调。 true：已创建。false：未创建。 |
  | fail | function | O | 接口调用失败的回调函数。 |
  | complete | function | O | 若有函数传入，将在成功、失败后调用该函数。 |

- 示例代码
  ```
  qg.hasShortcutInstalled({
      success : function (res) {
          console.log("hasInstalledsuccess： " + res);
          if (res) {
              // 桌面图标已创建    
          } else {
              // 桌面图标未创建
          }
      },
      fail:function(data){
          console.log("hasInstalled fail: " + data);
      },
      complete:function() {
          console.log("hasInstalled complete");
      }
  });
  ```

#### qg.installShortcut(Object object)(1075+)

- 描述
  创建桌面图标。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | message | string | O | 提示语。 |
  | success | function | O | 接口调用成功的回调函数。 |
  | fail | function | O | 接口调用失败的回调函数。 |
  | complete | function | O | 若有函数传入，将在成功、失败后调用该函数。 |
  - fail返回错误码
    | 错误码 | 说明 |
    | --- | --- |
    | 201 | 用户拒绝，获取创建桌面图标权限失败。 |
    | 220 | 不支持创建桌面图标。 |

- 示例代码
  ```
  qg.installShortcut({
      message: 'Adds the shortcut to the desktop for convenient use next time.',
      success: function (ret) {
          console.log('handling install success');
      },
      fail: function (errMsg, errCode) {
          console.log('handling install fail: ' + errMsg + ", errCode: " + errCode);
      },
      complete:function() {
          console.log("handling install complete");
      }
  });
  ```
