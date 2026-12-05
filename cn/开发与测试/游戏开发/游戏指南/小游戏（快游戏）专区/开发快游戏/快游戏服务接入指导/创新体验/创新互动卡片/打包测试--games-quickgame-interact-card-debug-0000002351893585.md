---
title: "打包测试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-interact-card-debug-0000002351893585
fileName: games-quickgame-interact-card-debug-0000002351893585
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > 小游戏（快游戏）专区 > 开发快游戏 > 快游戏服务接入指导 > 创新体验 > 创新互动卡片"
updated: "2026-10-26 08:59:15"
---
# 打包测试

#### 准备工作

- 下载并安装最新的快游戏开发者工具。
- 准备HarmonyOS 6.0.0 Release及以上版本的手机设备，且要求手机设备登录已实名认证的华为账号。
- 提前将带有互动卡片入口的HarmonyOS 5.0及以上游戏安装在手机设备上。

#### 操作步骤

快游戏开发者工具支持运行创新互动卡片，具体步骤如下：

1. 请使用登录手机设备相同的华为账号登录快游戏开发者工具。
2. 在工具界面左侧点击“打开项目”，选择工程项目后，点击“确定”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/maEnaX4LS12I1P3iPidwDg/zh-cn_image_0000002399696033.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=42AEA38BD79DF66FC10453D13680295FF8DDAA12B1AEDB026AEB0C72D569EBA0)
3. 快游戏开发者工具连接手机后，点击“开始运行”，工具将编译快游戏，并向手机推送快游戏rpk包。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/wU3hxu8WS2ey6Te1Vqq5Pw/zh-cn_image_0000002366336098.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=684105BED0D8234AF620063B4ADF759C508E05F25FB956C28C780EDA0EF28774)
4. 完成推送后，手机弹出文件管理界面，选择rpk包后点击“完成”。
  |  |  |  |  |
  | --- | --- | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/hT1UDl8PRMO_dDRdLxoNuw/zh-cn_image_0000002399815913.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=4CA05C86CEC4826D50AE75AA6179E435F6D4E9D8E539CD0DB2514028879483DB) |  |  |  |
5. 在手机桌面长按HarmonyOS 5.0及以上游戏的图标，在弹出的提示框中选择“卡片”。
  |  |  |  |  |
  | --- | --- | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/_zYATqsVQ9GDvsqxisWhJg/zh-cn_image_0000002366176234.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=A13BE4A9643E224AB7A785C2A45807BDA017994F2CF8D26C8BA344065B17E5FC) |  |  |  |
6. 在弹出的窗口中点击“添加至桌面”，创新互动卡片添加至桌面。
  |  |  |  |  |
  | --- | --- | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/zmnewyaOTpKjB2z58EXsBg/zh-cn_image_0000002399696037.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=D751779195867EC52F624037CA1AD2E44E76988605A7BC956E5340B1898BAB3E) |  |  |  |
7. 在桌面上点击互动卡片。
  |  |  |  |  |
  | --- | --- | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/a1-06vjXSLuObnwblTXjLg/zh-cn_image_0000002366336102.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=0A8B26FED96EF812292913DB89B07B6084486628E50E538B99D1A1364BA71B0D) |  |  |  |
8. 首次打开创新互动卡片将弹出隐私协议授权窗口，点击“同意”。
  若当前华为账号同意过该隐私协议，后续使用该华为账号登录的游戏将不会再弹出隐私协议窗口。
  |  |  |  |  |
  | --- | --- | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/7LBIKjLWQLqk6mh-zn14wQ/zh-cn_image_0000002399815917.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=870342EEC8AFDA0213EB14E1C1CAD9966919BC51D4BCCCC2ECD7264427653AEF) |  |  |  |
9. 在卡片上完成游戏内容的交互。若玩家关闭卡片后再想重新打开卡片，需从快游戏开发者工具中重新推送rpk包至手机端。
  |  |  |  |  |
  | --- | --- | --- | --- |
  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/a8p_QHVARtOTStHURlG-pw/zh-cn_image_0000002366176238.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=55D9A47F1489EE4D2B1251A477AFAEB3459724AAED4B91BFFD6EA32BD0785E37) |  |  |  |
10. 确保运行效果符合预期后，在顶部菜单栏点击“构建 > 打包正式包”生成用于上架华为应用市场的RPK包，具作打包步骤请参见打包正式版本。
