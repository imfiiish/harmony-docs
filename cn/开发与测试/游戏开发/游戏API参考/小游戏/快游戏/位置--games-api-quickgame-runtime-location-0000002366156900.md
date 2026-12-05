---
title: "位置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-runtime-location-0000002366156900
fileName: games-api-quickgame-runtime-location-0000002366156900
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 小游戏 > 快游戏"
updated: "2026-10-26 08:59:35"
---
# 位置

从1078版本开始，接口前缀由hbs修改为qg，原hbs仍支持。

#### 接口定义

| 接口 | 描述 |
| --- | --- |
| [qg.getLocation(Object object)](#section20484135715113) | 获取当前的地理位置、速度。 |

#### qg.getLocation(Object object)

- 描述
  获取当前的地理位置、速度。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | type | string | O | 默认值为wgs84。 wgs84：返回 gps 坐标gcj02：返回火星坐标。 |
  | altitude | string | O | 默认值为false，传入true将返回高度信息。 |
  | success | function | O | 接口调用成功的回调函数。 |
  | fail | function | O | 接口调用失败的回调函数。 |
  | complete | function | O | 若有函数传入，将在成功、失败后调用该函数。 |
  - success回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | latitude | number | 纬度，范围为 -90 ~ 90，负数表示南纬。 |
    | longitude | number | 经度，范围为 -180 ~ 180，负数表示西经。 |
    | speed | number | 速度，单位 m/s。 |
    | accuracy | number | 位置的精确度。 |
    | altitude | number | 高度，单位 m。 |
    | verticalAccuracy | number | 垂直精度，单位 m（系统无法获取，返回 0）。 |
    | horizontalAccuracy | number | 水平精度，单位 m。 |

- 示例代码
  ```
  qg.getLocation({
          success : function (res) {
                  console.log("getLocation success result = " + JSON.stringify(res));
          },
          fail:function(){
                  console.log("getLocation fail");
          },
          complete:function() {
                  console.log("getLocation complete");
          }
  });
  ```
