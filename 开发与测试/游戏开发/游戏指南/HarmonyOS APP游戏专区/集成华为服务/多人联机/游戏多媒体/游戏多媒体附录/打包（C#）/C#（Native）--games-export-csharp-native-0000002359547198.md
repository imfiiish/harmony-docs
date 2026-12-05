---
title: "C#（Native）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-export-csharp-native-0000002359547198
fileName: games-export-csharp-native-0000002359547198
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > 游戏多媒体附录 > 打包（C#）"
updated: "2026-10-26 08:59:26"
---
# C#（Native）

GMME SDK 支持IL2CPP编译。

1. 使用团结引擎直接导出HarmonyOS 5.0及以上工程，然后再用DevEco Studio打开和编译，此处不做详细描述。
2. 在DevEco Studio工程中的entry目录下新建一个libs文件夹，根据实现需要添加依赖包。
  | 依赖包 | 说明 |
  | --- | --- |
  | mmesdk_common.har | 游戏多媒体服务基础SDK，必须集成。 |
  | mmesdk_audio_msg.har | 游戏多媒体服务语音消息模块，实现语音消息、语音变声功能时集成。 |
  | mmesdk_voice.har | 游戏多媒体服务实时语音模块，实现实时语音、效果音播放、3D音效和语音变声功能时集成。 |
  | mmesdk_rtm.har | 游戏多媒体服务实时信令模块，实现实时信令功能时集成。 |
  | mmesdk_spatial_sound.har | 游戏多媒体服务3D音效模块，实现3D音效功能时集成。 注意： 实现3D音效功能时还需集成[游戏多媒体服务实时语音模块](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-integratingsdk-harmonyos-0000002304632332#ZH-CN_TOPIC_0000002382173737__zh-cn_topic_0000001717945166_p9472183931311)。 |
  | mmesdk_voice_conversion.har | 游戏多媒体服务语音变声模块，实现语音变声功能时集成。 注意： 实现语音变声功能时还需集成[游戏多媒体服务实时语音模块](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-integratingsdk-harmonyos-0000002304632332#ZH-CN_TOPIC_0000002382173737__zh-cn_topic_0000001717945166_p9472183931311)**或**[游戏多媒体服务语音消息模块](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-integratingsdk-harmonyos-0000002304632332#ZH-CN_TOPIC_0000002382173737__zh-cn_topic_0000001717945166_p1447123912134)。 |
3. 在Module的oh-package.json5中引用游戏多媒体SDK包。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/4d2TEw-bSmGVy-kl-iw4sw/zh-cn_image_0000002405717341.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=A905448C734ED7399B7B2028A2E9287AFCF41EDABFC2C7470918F953D2D73C45)
  ```
  "dependencies": {
      "@ohos/hms-multimediaengine-common": "file:libs/mmesdk_common.har", // mmesdk_common.har：游戏多媒体服务基础SDK，必须集成
      "@ohos/hms-multimediaengine-voice": "file:libs/mmesdk_voice.har", // mmesdk_voice.har：游戏多媒体服务实时语音模块，实现实时语音、效果音播放、3D音效和语音变声功能时集成（可选）
      "@ohos/hms-multimediaengine-audio-msg": "file:libs/mmesdk_audio_msg.har", // mmesdk_audio_msg.har：游戏多媒体服务语音消息模块，实现语音消息、语音变声功能时集成（可选）
      "@ohos/hms-multimediaengine-rtm": "file:libs/mmesdk_rtm.har", // mmesdk_rtm.har：游戏多媒体服务实时信令模块，实现实时信令功能时集成（可选）
      "@ohos/hms-multimediaengine-spatial-sound": "file:libs/mmesdk_spatial_sound.har", // mmesdk_spatial_sound.har: 游戏多媒体服务3D音效模块，实现3D音效功能时集成（可选）
      "@ohos/hms-multimediaengine-voice-conversion": "file:libs/mmesdk_voice_conversion.har", // mmesdk_voice_conversion.har: 游戏多媒体服务语音变声模块，实现语音变声功能时集成（可选）
  }
  ```
4. 在项目工程根目录下的oh-package.json5文件中添加overrides配置，强制指定游戏多媒体服务基础SDK依赖。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/NXsxm1ijTEepq8S2bV-UIA/zh-cn_image_0000002405837201.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CF20FA43D2071C734F5557EF1419E358C44D2297ADA01ED9F6F5CAC67F76FC3)
  ```
  // 强制指定游戏多媒体服务基础SDK依赖
  "overrides": {
      "@ohos/hms-multimediaengine-common": "file:./entry/libs/mmesdk_common.har",
      "@ohos/protobufjs": "2.0.0"
    }
  ```
5. 添加权限
  在实现游戏多媒体SDK语音消息功能前，您还需要在module.json5文件中申请如下权限。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/z4sAIBPTRxmrXyCEJXsOag/zh-cn_image_0000002372197610.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6AC0F090FD1C38B2303E79D7AFC815924F51744F631024031983A57DFD857DC)
  ```
  "requestPermissions": [
        {
          "name": "ohos.permission.INTERNET",
          "usedScene": {
            "abilities": [
              "TuanjiePlayerAbility"
            ],
            "when": "always"
          }
        },
        {
          "name": "ohos.permission.MICROPHONE",
          "usedScene": {
            "abilities":[
              "TuanjiePlayerAbility"
            ],
            "when": "inuse"
          }
        }
  ]
  ```
  在应用打开时权限申请：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/RFmQQNMwS7uFHr2iXrZQLw/zh-cn_image_0000002372037718.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD4BA57C75EDB381877DE61184E145E587698E6A2AB734001B2F16FC39A5F8B5)
  ```
    permissions: Array<string> = [
      'ohos.permission.MICROPHONE'
    ];
    async aboutToAppear() {
      TuanjiePermissions.requestUserPermissions(this.permissions, 0, 0);
      this.permissions.forEach((permission) => {
        TuanjiePermissions.checkPermission(permission, 0, 0);
      });
    }
  ```
6. 在TuanjieJSScriptRegister.ets文件中添加本地桥接脚本
  ```
  import { RegisterNativeBridge } from '../NativeBridge';
  //代码片段
  export function registerJSScriptToCSharp() {
    //代码片段
    register(tuanjieJSClasses, RegisterNativeBridge);
    //代码片段
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/25r0NX1DSm-OUXee39REgQ/zh-cn_image_0000002405717349.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=B383D7DE9BB081AAD0C7468DBAB21DBEAEE3597C1724DAEB212EC1EE23F0DA4A)
7. 如果报Object literal must correspond to some explicitly declared class or interface (arkts-no-untyped-obj-literals)错误则按照下图修改内容：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/Mk6A6vyiR1CDYtQHTfj5_g/zh-cn_image_0000002405837209.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E1D1CAF91DE89E6A5F2E6E0A0C81E4EBE539A337AA9DCDD48DF97BBE31602E0)
8. 团结引擎导出来的项目结构和配置需要升级，迁移项目。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/_JMVFTPpREywP2mzrG6oig/zh-cn_image_0000002372197622.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D42AA9AA74F0545FDD2BE681975950681C9FA348DA2D8CD4E98EACC472DB746)
