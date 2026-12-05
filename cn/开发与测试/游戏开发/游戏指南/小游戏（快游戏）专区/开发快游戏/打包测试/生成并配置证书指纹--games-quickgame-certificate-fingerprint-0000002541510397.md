---
title: "生成并配置证书指纹"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-certificate-fingerprint-0000002541510397
fileName: games-quickgame-certificate-fingerprint-0000002541510397
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > 小游戏（快游戏）专区 > 开发快游戏 > 打包测试"
updated: "2026-10-29 02:18:12"
---
# 生成并配置证书指纹

证书指纹可以保证快游戏的完整性和安全性。在快应用IDE中生成，并在HarmonyOS 开发者中心进行配置。下载快应用IDE请[前往快应用IDE下载页](https://developer.huawei.com/consumer/cn/doc/Tools-Library/quickapp-ide-download-0000001101172926#section8185184915)。

1. 在华为快应用IDE菜单栏选择“工具 > 生成证书”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/mOAydG8uTiC4Y-GwwfPMAg/zh-cn_image_0000002510070406.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA732E63BD1EE382B3404DFC74CAC5AD2CF4F2F1BB77364A37033A073FE59015)
2. 右下角弹出提示窗口，点击“创建签名”创建签名文件。您也可以点击“导入签名”导入本地已有的签名文件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/phC4GMr9T8WKHQ4xNBPBKA/zh-cn_image_0000002509910414.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=2AF82C9288B5E3D54DA27DAB8D805D749D5ABD230BF39B7AD890D479339F1D77)
3. 在弹出的“创建新的签名”窗口中点击“创建”即可成功创建签名文件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/KjY64hZWTK6d-0b2FrDVpA/zh-cn_image_0000002541550393.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=954C0470D909E36FA286AD7F3AC166A53E223ADB77FD44F7ED18298356ABDE4F)
4. 您可以在菜单中再次选择“工具 > 生成证书”查看证书信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/QmbnhxEPRHKzjxWnsgf_Hg/zh-cn_image_0000002541510401.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACF37DB05399AD916B3EF3C4FB3DEE915B0365411EB9BAE1ECDD3579C93DE88B)
5. 登录HarmonyOS 开发者中心，进入开发者管理页面。在左侧导航栏选择“ID、证书和Profile > APP ID”，进入“APP ID”页面，左上角下拉选择“Android”。在APP ID列表中找到并点击选择待配置证书指纹的快游戏。
6. 在应用详情页面的“SHA256证书指纹”后面填写生成的SHA256指纹，完成后点击“保存”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/-Fsdj5HwQaemUCQn8D49vQ/zh-cn_image_0000002510070408.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=5BFA05B6405B77753B744E2235C97E780976EB1515409CAE9552FDFEBB61A034)
