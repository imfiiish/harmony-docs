---
title: "全局对象"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-runtime-global-0000002399796661
fileName: games-api-quickgame-runtime-global-0000002399796661
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 小游戏 > 快游戏"
updated: "2026-10-26 08:59:35"
---
# 全局对象

从1078版本开始，接口前缀由hbs修改为qg，原hbs仍支持。

#### 接口定义

| 接口 | 描述 |
| --- | --- |
| [qg.env](#section1775313329718) | 获取全局环境变量env。 |
| [qg.env.USER_DATA_PATH](#section1839774619714) | 获取用户文件目录，您对这个目录有完全自由的读写权限。 |

#### qg.env

- 描述
  获取全局环境变量。
  | 环境变量名 | 环境变量值 | 说明 |
  | --- | --- | --- |
  | USER_DATA_PATH | proto-file://usr | 访问快游戏玩家目录的前缀。 filePath: `${qg.env.USER_DATA_PATH}/${fileName}` |
- 示例代码
  ```
  {
     "USER_DATA_PATH":"proto-file://usr"
  }
  ```

#### qg.env.USER_DATA_PATH

- 描述
  获取用户文件目录，您对这个目录有完全自由的读写权限。
