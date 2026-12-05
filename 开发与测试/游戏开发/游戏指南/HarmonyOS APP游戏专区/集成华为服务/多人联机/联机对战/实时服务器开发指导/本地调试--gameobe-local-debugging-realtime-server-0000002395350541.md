---
title: "本地调试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-local-debugging-realtime-server-0000002395350541
fileName: gameobe-local-debugging-realtime-server-0000002395350541
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > 实时服务器开发指导"
updated: "2026-10-26 08:59:19"
---
# 本地调试

实时服务器支持本地调试模式，建议您先在本地完成代码调试，再部署到现网生产环境。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/XB78SLBNQim9sM_ikhlhJg/zh-cn_image_0000002395190961.png?HW-CC-KV=V1&HW-CC-Date=20261205T121335Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C26D5FCD4984A73ACBB424C0106CF9DF95B04D13785499345679DB61F7E3726)

#### 前提条件

您已[添加测试账号](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-preparations-realtime-server-0000002395190633#section76912053712)。

#### 环境准备

下载并安装Node.js（推荐LTS版本）

#### 代码调试

1. 在解压实时服务器SDK的目录中，创建client.js和server.js脚本，具体可参考脚本示例。
  - client.js：本地测试框架的客户端命令脚本，方便本地执行查询房间列表和加入房间等操作。
  - server.js：本地测试框架的服务端脚本，用于启动本地HTTP(S)服务，并自动完成实时服务器SDK初始化。
2. 使用测试账号客户端调用Client.createRoom方法创建房间。
  本地调试时，仅支持加入调用Client.createRoom方法创建的房间。
3. 运行如下命令，启动本地HTTP(S)服务，并自动完成实时服务器SDK初始化。
  ```
  node server.js
  ```
4. 运行如下命令，查询测试房间列表。如果已提前获取到roomCode或roomId信息，则可以跳过此步骤。
  当roomType参数为空时，则默认使用server.js文件中已配置的defaultRoomType值。
  ```
  node client.js getRoomList roomType = {roomType}
  ```
5. 运行如下命令，加入测试房间。
  ```
  node client.js joinRoom roomCode = {roomcode}
  ```
  或
  ```
  node client.js joinRoom roomId = {roomId}
  ```
6. 加入房间成功后，即可在本地调试您的实时服务器代码。
  如果代码逻辑有修改，需要重启HTTP(S)服务，请重复上述步骤3~5。
