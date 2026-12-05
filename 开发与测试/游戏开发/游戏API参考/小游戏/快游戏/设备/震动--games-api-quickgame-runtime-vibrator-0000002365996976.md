---
title: "震动"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-runtime-vibrator-0000002365996976
fileName: games-api-quickgame-runtime-vibrator-0000002365996976
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 小游戏 > 快游戏 > 设备"
updated: "2026-10-26 08:59:40"
---
# 震动

从1078版本开始，接口前缀由hbs修改为qg，原hbs仍支持。

#### 接口定义

| 接口 | 描述 |
| --- | --- |
| [qg.vibrateShort(Object object)](#section19173334114015) | 使手机发生较短时间的振动（15ms）。 |
| [qg.vibrateLong(Object object)](#section7538932164116) | 使手机发生较长时间的振动（400ms）。 |

#### qg.vibrateShort(Object object)

- 描述
  使手机发生较短时间的振动（15 ms）。
- 参数object
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | success | function | O | 接口调用成功的回调函数。 |
  | fail | function | O | 接口调用失败的回调函数。 |
  | complete | function | O | 若有函数传入，将在成功、失败后调用该函数。 |
- 示例代码
  ```
  qg.vibrateShort({
          success : function () {
                  console.log("vibrateShort success");
          },
          fail:function(){
                  console.log("vibrateShort fail");
          },
          complete:function() {
                  console.log("vibrateShort complete");
          }
  });
  ```

#### qg.vibrateLong(Object object)

- 描述
  使手机发生较长时间的振动（400 ms）。
- 参数object
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | success | function | O | 接口调用成功的回调函数。 |
  | fail | function | O | 接口调用失败的回调函数。 |
  | complete | function | O | 若有函数传入，将在成功、失败后调用该函数。 |
- 示例代码
  ```
  qg.vibrateLong({
          success : function () {
                  console.log("vibrateLong success" );
          },
          fail:function(){
                  console.log("vibrateLong fail");
          },
          complete:function() {
                  console.log("vibrateLong complete");
          }
  });
  ```
