---
title: "C#（小游戏）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-export-csharp-minigame-0000002393227221
fileName: games-export-csharp-minigame-0000002393227221
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > 游戏多媒体附录 > 打包（C#）"
updated: "2026-10-26 08:59:29"
---
# C#（小游戏）

#### 前提条件

- 您已下载游戏多媒体SDK。
- 您已下载微信开发者工具。
- 您已下载快游戏开发者工具。

#### 导出为微信小游戏

1. 使用团结引擎完成游戏多媒体功能开发后，导出WebGL并转换为小游戏项目。
  首次使用团结引擎导出WebGL并转换为小游戏项目前，需安装小游戏团结引擎适配插件。
2. 使用微信开发者工具导入该项目。
  游戏集成游戏多媒体SDK后，如需发布到微信小游戏平台，还必须进行服务器域名配置，跟指定的域名进行网络通信，具体域名请参见[FAQ](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-faq-0000002304632344#section1890854563118)。
3. 将游戏多媒体SDK中的GMMEForMiniGames.js文件（获取路径：Plugins > js > GMMEForMiniGames.js）放在微信小游戏项目的根目录下。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/zyKPiGYgRX6Y-_pDD9pO_w/zh-cn_image_0000002372037726.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=0EB76A7D97C2E9325BB63BBCE60461CF8CA1F1FC288631F33CA826CE1EC636F0)
4. 在项目的game.js文件头部新增如下代码。
  ```
  import * as GMMEForMiniGames from 'GMMEForMiniGames.js'
  window.GMMEForMiniGames = GMMEForMiniGames;
  ```

#### 导出为华为快游戏

1. 使用Unity完成游戏多媒体功能开发后，导出为WebGL项目。
2. 使用快游戏开发者工具导入此项目。
3. 在工具主界面的顶部菜单栏选择“构建 > Unity游戏转换快游戏”，填写信息完成转换。
4. 将游戏多媒体JS SDK中的GMMEForMiniGames.js放在快游戏项目的根目录下。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/Y0TC22eARlOc3viZLLviTg/zh-cn_image_0000002405717365.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=3EBEB664E97735E57DD3FC00A2474D0BAA0900819BB9DB84D833AED82F575CBF)
5. 在项目的game.js文件头部新增如下代码。
  ```
  require("GMMEForMiniGames.js");
  window.GMMEForMiniGames = GMMEForMiniGames;
  ```
