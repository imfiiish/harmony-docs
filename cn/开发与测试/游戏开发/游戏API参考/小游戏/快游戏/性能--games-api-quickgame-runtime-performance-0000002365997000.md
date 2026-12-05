---
title: "性能"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-runtime-performance-0000002365997000
fileName: games-api-quickgame-runtime-performance-0000002365997000
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 小游戏 > 快游戏"
updated: "2026-10-26 08:59:35"
---
# 性能

从1078版本开始，接口前缀由hbs修改为qg，原hbs仍支持。

#### 接口定义

| 接口 | 描述 |
| --- | --- |
| [qg.getPerformance()](#section2095073765014) | 获取性能管理器对象Performance。 |
| [number Performance.now()](#section724755905012) | 可以获取当前时间的时间戳，时间戳精度为毫秒。 |
| [qg.triggerGC()](#section23841615526) | 加快触发JS GC，但不保证一定能立即触发JS GC。 |

#### qg.getPerformance()

- 描述
  获取性能管理器对象Performance。Performance对象仅支持一个now()方法，Performance.now() 获取当前时间以毫秒为单位的时间戳。

#### number Performance.now()

- 描述
  可以获取当前时间的时间戳，时间戳精度为毫秒。

- 返回值
  | 类型 | 说明 |
  | --- | --- |
  | number | 时间戳。 |

- 示例代码
  ```
  var p = qg.getPerformance();
  var t = p.now();
  ```

#### qg.triggerGC()

- 描述
  加快触发JS GC，但不保证一定能立即触发JS GC。
