---
title: "打包快游戏"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-runtime-packing-0000002351893525
fileName: games-quickgame-runtime-packing-0000002351893525
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > 小游戏（快游戏）专区 > 开发快游戏 > 打包测试"
updated: "2026-10-29 02:18:12"
---
# 打包快游戏

#### Cocos Creator

菜单选择“项目 > 构建发布”，在“构建发布”窗口填写发布信息后点击“构建”即可在快游戏项目的\build\huawei\dist路径下生成RPK文件。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/Bv_lHpGHS3Wbe-L4N0qyVA/zh-cn_image_0000002399804005.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFD9C0779E17349B6D2BD31D377FCD204FFD1545A6139A0EF4D05464BB860B85)

#### 低版本LayaAir

若LayaAir引擎在**2.8.0及以上版本**，请参考[华为快游戏接入与发布调试指南](https://ldc2.layabox.com/doc/?language=zh&nav=zh-ts-5-9-1)打包快游戏。

若LayaAir引擎

低于2.8.0版本

，打包快游戏步骤如下：

1. 下载laya_project_demo.zip，提供如下两种打包成RPK文件的方式：
  若未安装node.js，或node.js的安装版本小于6，请前往[NodeJS官网](https://nodejs.org/en/)下载安装。
  - 方法一：node 命令方式。在命令行窗口输入如下命令：
    ```
    // node {签名工具路径} {签名目录} {目标目录} {包名} {私钥} {证书}
    node .\signtool\package\index.js .\web .\dist com.demo .\release\private.pem .\release\certificate.pem
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/xzByfd5CSwOcRUlhrUcQEg/zh-cn_image_0000002399684101.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=4202BD0DF1B12E05F3C5F1E7E7D7E4CC48D8773DD4B3EA698BFE224229E26B6B)
  - 方法二：buildrpk.bat脚本：
    1. 将生成的签名文件复制到laya发布后的release目录下。
    2. 将laya_project_demo中的buildrpk.bat脚本和signtool文件夹复制到laya发布后的release目录下。
    3. 双击运行buildrpk.bat，将在dist目录下生成RPK包。

#### 低版本Egret

若EgretLauncher版本大于等于1.2.1且引擎版本大于等于5.3.9 ，打包快游戏请参考打包指南。

1. 下载egret_project_demo.zip，提供如下两种打包成RPK文件的方式：
  若未安装node.js，或node.js的安装版本小于6，请前往[NodeJS官网](https://nodejs.org/en/)下载安装。
  - 方式一：node命令方式。在命令行窗口输入如下命令，其中signtool目录的内容可以从 egret_project_demo 中获取。
    ```
    // node {签名工具路径} {签名目录} {目标目录} {包名} {私钥} {证书}
    node .\signtool\package\index.js .\build .\dist com.demo .\release\private.pem .\release\certificate.pem
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/_gM-2QdZTyeVqsr0memygw/zh-cn_image_0000002399804013.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=793521C8329FD8EE16FB4AC955C2849B585F83CB504020465D3766F1D98594E9)
  - 方式二：buildrpk.bat脚本：
    1. 将本地egret_project_demo中bin-release\web路径下的release文件夹、signtool文件夹、buildrpk.bat脚本复制到Egret当前项目的bin-release\web路径下，与build目录同级别。
      复制到当前项目中的release文件夹、signtool文件夹、buildrpk.bat脚本需与在egret_project_demo中的存储路径保持一致。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/x66MwfyHQxqAAI12LqIUmQ/zh-cn_image_0000002366004304.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C020D2191C6C5505B83FF24CF6AA5D155CF48E2155581807143F233A58B870D)
    2. 双击运行buildrpk.bat，将在dist目录下生成RPK文件。

#### 相关链接

#### FAQ

[快游戏加载资源场景，运行时卡屏报错](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-faq-others-0000002425293774#section397430191311)
