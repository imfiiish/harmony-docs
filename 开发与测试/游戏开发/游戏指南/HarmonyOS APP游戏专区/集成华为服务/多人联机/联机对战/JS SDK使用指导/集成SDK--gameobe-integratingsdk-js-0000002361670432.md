---
title: "集成SDK"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-integratingsdk-js-0000002361670432
fileName: gameobe-integratingsdk-js-0000002361670432
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > JS SDK使用指导"
updated: "2026-10-26 08:59:09"
---
# 集成SDK

使用联机对战服务相关功能，必须集成联机对战SDK。

#### 开发准备

您可选择下列引擎之一进行开发：

- Cocos Creator：2.4.4及以上版本
- 白鹭：5.4.1版本
- LayaAir：2.12.2版本

#### 开发步骤

目前，联机对战服务JS SDK支持[Cocos Creator](#section151784012910)、[白鹭](#section205145111117)、[LayaAir](#section27087503112)游戏开发引擎进行游戏开发。

#### Cocos Creator

1. 打开您的Cocos Creator工程，其目录示例如下。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/NfcNQm6mQQSEMynS03FbOw/zh-cn_image_0000002395350761.png?HW-CC-KV=V1&HW-CC-Date=20261205T121335Z&HW-CC-Expire=31536000000&HW-CC-Sign=42CADACEC6261F5E8E74E1267720126805B9D9DB5344C212C60734441E8519E5)
2. 下载联机对战服务SDK脚本，建议单独创建目录用于存放SDK脚本。
3. 在资源管理器中，点击存放联机对战SDK脚本目录（如示例中的GOBE目录）中的js文件，并勾选“属性检查器”中的“导入为插件"，点击右上角的“应用”，将js脚本设置成“导入为插件”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/97yxqEExRg26aSaKFupH_A/zh-cn_image_0000002361510960.png?HW-CC-KV=V1&HW-CC-Date=20261205T121335Z&HW-CC-Expire=31536000000&HW-CC-Sign=1876FB89370F028E4258CC1C95589898C2F4A5855D24DE29BA5FA173D6B7DF5E)
4. 在项目任意目录下，新建一个后缀名为.js或.ts的文件，用于后续实例化Client对象。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/J0Zc8iuETQmJtZxe8MLu0g/zh-cn_image_0000002395190909.png?HW-CC-KV=V1&HW-CC-Date=20261205T121335Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B4029FCEFF79968DD8E7553F1AC1BEB2E2FE4B9DDDD0C740FD5FC50FCE835DE)
5. 若需要使用Cocos Creator引擎发布Android/HarmonyOS 5.0及以上游戏，则需要从JS SDK包体中取出endpoint-cert.cert证书，放到Cocos Creator工程目录下，然后在实例化Client对象时需传入对应的平台类型和证书路径（如下示例中，JS SDK提供的证书放在了resources目录下）。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/tXINenuhQGOHzBhB7325uA/zh-cn_image_0000002361670828.png?HW-CC-KV=V1&HW-CC-Date=20261205T121335Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F9AFE0E77AB55F8D9B49AE8F673EC73024BAC7E92915C871F7291A1FEDD92DA)

#### 白鹭

由于Wing长期未更新，旧的环境可能引入不可预期的问题，因此推荐您使用VSCode + Chrome开发调试。

1. 打开您的Egret项目，其目录示例如下。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/GxBUys9uTbizqcoUOK0Yfg/zh-cn_image_0000002395350781.png?HW-CC-KV=V1&HW-CC-Date=20261205T121335Z&HW-CC-Expire=31536000000&HW-CC-Sign=33848B0B98F4B5888A1A291FBD7C822C253B24472B2DF05C604E1362AFFC43B8)
2. 下载联机对战服务SDK脚本，在./libs目录下创建GOBE文件夹，将GOBE.js、GOBE.d.ts拷贝到GOBE文件夹，同时创建GOBE.js的副本并重命名为GOBE.min.js，用于发布时使用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/bKIdqPHDRbWbFWtN5w1LzA/zh-cn_image_0000002361510964.png?HW-CC-KV=V1&HW-CC-Date=20261205T121335Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB6AA8F14EBF1A2D8DB11D46811024E77F15A7DC84550B17694CEFC9D3884A71)
3. 编辑egretProperties.json文件，在modules数组中新增GOBE库的描述。
  ```
  { 
      "name":"GOBE", 
      "path": "./libs/GOBE" 
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/Xa9HNdOjTeOvaCIkgk96Jw/zh-cn_image_0000002395190913.png?HW-CC-KV=V1&HW-CC-Date=20261205T121335Z&HW-CC-Expire=31536000000&HW-CC-Sign=285062B643AB73E06AFF2E46B052CEF1B2A43082C8AA660DE3ABEA4EEE646FA6)
4. 使用如下命令编译或直接运行项目，完成联机对战SDK导入。
  - 编译
    ```
    egret build GOBE
    ```
  - 运行项目
    ```
    egret run -a
    ```

#### Laya

1. 使用VSCode打开您的LayaAir工程，其目录示例如下。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/UqCYQuVOS2C4RmEO5na4Eg/zh-cn_image_0000002361670832.png?HW-CC-KV=V1&HW-CC-Date=20261205T121335Z&HW-CC-Expire=31536000000&HW-CC-Sign=F53AB740A9EF3645E03980B0BC7B4B4EA6F788C4B9E987EB4CE61A03DEE0BBD4)
2. 下载联机对战服务SDK脚本，并将下列不同文件拷贝到对应目录下。
  - 将GOBE.d.ts拷贝到./libs目录下。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/vSHO-qoUQkeEwpOqtMKGMw/zh-cn_image_0000002395350785.png?HW-CC-KV=V1&HW-CC-Date=20261205T121335Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D2487F2D5DBE27E87CEDA68DB8AC3FB52766685EE977DC700BE22BE224D0BB4)
  - 将GOBE.js拷贝到./bin/libs目录下。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/mojN8QHCThKPmuHLAXQq5w/zh-cn_image_0000002361510968.png?HW-CC-KV=V1&HW-CC-Date=20261205T121335Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A8FEC540F1BFF34D323AA991179BA83C3C049B790AE4A8164AB3DBD237A4583)
  - 同时创建GOBE.js的副本并重命名为GOBE.min.js，然后将GOBE.min.js拷贝到./bin/libs/min目录下，用于发布时使用。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/GMzVmEAXTH2a2-_nTBxVlw/zh-cn_image_0000002395190917.png?HW-CC-KV=V1&HW-CC-Date=20261205T121335Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7CC36972951730B2FFA23CF4B3EA99E1476349360A476BDFA13031C93E9B888)
3. 在LayaAir IDE界面按F9打开“项目设置”，选择“类库设置”，勾选“GOBE.js”并点击“确定”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/089odNN5T-uGJbQlU2GLxw/zh-cn_image_0000002361670836.png?HW-CC-KV=V1&HW-CC-Date=20261205T121335Z&HW-CC-Expire=31536000000&HW-CC-Sign=F7F913C53022811383245E6A72686FC412E1B0E03381CADE7FF76D9ADBE25769)
