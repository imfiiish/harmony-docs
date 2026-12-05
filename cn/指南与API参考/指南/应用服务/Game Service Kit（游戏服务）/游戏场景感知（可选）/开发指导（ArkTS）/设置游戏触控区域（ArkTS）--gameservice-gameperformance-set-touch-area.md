---
title: "设置游戏触控区域（ArkTS）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/gameservice-gameperformance-set-touch-area
fileName: gameservice-gameperformance-set-touch-area
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Game Service Kit（游戏服务） > 游戏场景感知（可选） > 开发指导（ArkTS）"
updated: "2026-11-30 07:09:11"
---
# 设置游戏触控区域（ArkTS）

从API版本26.0.1开始，游戏场景感知服务支持触控区域优化设置触控区域能力。通过传入游戏触控区域信息，优化游戏跟手性，提升游戏触控响应速度。

#### 业务流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/rtEpSbY7T9i5ck7EchoeSA/zh-cn_image_0000002826512643.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9E5F65134FCEC93C63EF065A4A3BA80AAC95AB747FE84982593BF082B494B8C)

1. 游戏启动后调用[gamePerformance.init()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceinit)接口对游戏场景感知进行初始化。
2. 初始化成功后，游戏调用[gamePerformance.updateGameInfo()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceupdategameinfo)接口向游戏场景感知上报游戏触控信息。
3. 游戏场景感知服务根据接收到的游戏上报的触控信息设置触控区域。

#### 接口说明

具体API说明详见[接口文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/gameservice-gameperformance)。

| 接口名 | 描述 |
| --- | --- |
| [init](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceinit)(gamePackageInfo: GamePackageInfo): Promise<void> | 游戏初始化接口，对游戏场景感知进行初始化，通过Promise对象获取返回值。 |
| [updateGameInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceupdategameinfo)<T extends BaseGameInfo>(gameInfo: T): Promise<void> | 更新游戏信息接口，主要用于上报游戏信息（包信息、配置信息、场景信息、网络信息和游戏触控信息等），通过Promise对象获取返回值。 |

#### 接入步骤

#### 导入模块

导入Game Service Kit及公共模块。

```
import { gamePerformance } from '@kit.GameServiceKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';
```

#### 初始化

导入相关模块后，需先调用[init()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceinit)接口对游戏场景感知进行初始化。

init接口是调用其他接口的前提，如果未初始化或初始化失败，将无法调用其他接口。

```
let gamePackageInfo: gamePerformance.GamePackageInfo = {
  messageType: 0,
  bundleName: 'com.example.demo', // 仅示例，请替换为实际的游戏包名
  appVersion: '1.0'
};
try {
  gamePerformance.init(gamePackageInfo).then(() => {
    // 初始化成功
    hilog.info(0x0001, 'demo', `Succeeded in initializing.`);
  });
} catch (error) {
  // 初始化失败
  let err = error as BusinessError;
  hilog.error(0x0001, 'demo', `Failed to initialize. Code: ${err.code}, message: ${err.message}`);
}
```

#### 上报游戏触控信息

初始化成功后，可以通过调用[updateGameInfo()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/gameservice-gameperformance#gameperformanceupdategameinfo)接口上报游戏触控信息，提升游戏触控响应速度。

```
let gameTouchArea: gamePerformance.GameTouchArea = {
  areaShape: gamePerformance.GameTouchAreaShape.RECTANGLE,
  coordinateType: gamePerformance.GameTouchAreaCoordinateType.NORMALIZED,
  xMin: 0.0,
  xMax: 1.0,
  yMin: 0.8,
  yMax: 1
};
let gameTouchInfo: gamePerformance.GameTouchInfo = {
  touchAreas: [gameTouchArea],
  messageType: 5
};
try {
  gamePerformance.updateGameInfo(gameTouchInfo).then(() => {
    console.info(`Update game touch info succeeded.`);
    this.logText = 'Update game touch info succeeded.'
  });
} catch (err) {
  let error = err as BusinessError;
  console.error(`Update game touch info failed. errCode is ${error.code}, errMessage is ${error.message}`);
  this.logText = `Update game touch info failed. errCode is ${error.code}, errMessage is ${error.message}`;
}
```

如果发生折叠屏幕切换/屏幕旋转等事件，需要重新设置热区。

#### 使用HiSmartPerf验证收益

您可以使用[HiSmartPerf](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/smartperf-tool-0000001873208929)工具查看游戏设置触控区域前后的性能变化，验证设置触控区域的收益。

1. 安装HiSmartPerf工具并完成准备工作，详情请参见[准备工作](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/smartperf-tool-preparation-0000001530990002)。
2. 点击“游戏性能分析 > CPU Trace”，进入CPU Trace页面设置trace采集配置。设置完成后点击“开始采集”，分别采集设置触控区域前后，在游戏内点击相同区域时的trace信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/_BgF63UJTne1TCW-4H-CYA/zh-cn_image_0000002798152648.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB9F0A06FE355E1C8322764CFA87FF97BF2C61B776101D542B52DAE3B77064E7)
3. 采集结束后，点击“查看Trace”查看采集的trace文件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/hQL2JvEBTUu67faPpBFZbw/zh-cn_image_0000002797992720.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FF85666A6044AB3AA4B04447643F259326E8146FC22DA4537A58E95DE303020)
4. 在trace文件内搜索“thp”，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/AzErm0MaRxa9vUdvUECXpg/zh-cn_image_0000002826632587.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B8C2910DB90CB897AC377DAED2EDFE8E94BB94888ED9FC3BA1E5761BC100902)打开对应的进程，并点击thp旁的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/tBFxMzgQQeiu5FiWIDQ2kw/zh-cn_image_0000002826512645.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=6BAF8E64E3899FDFE47A6BE54B37FAD59AB36F0182A2B73E00709020102C2981)进行标记。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/eb9Mx2HeS_m4NBg2id6EWQ/zh-cn_image_0000002798152650.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=C55EAC6F041E1D19D9559EF3CC32AFA2064EA57988E60C9B2C1C4F6F53844A89)
5. 在trace文件内搜索“aptouch_daemon”，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/b36k31Y7RpS6E-K0iYogrw/zh-cn_image_0000002826632587.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B7558A9A106EBB38BF9DE0FD9EC3FAD265B5A19F478E951763C3CD4782045AB)打开对应的进程，并点击aptouch_daemon旁的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/r_YcOLdRRlGuNqQvnVDEtg/zh-cn_image_0000002826512645.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8BA19780E6657C911809FF577BCFA658E2924EA3BC0EB6AA1B09C2E05EB9401)进行标记。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/kGbVaMKUR6KGzS6EuKl_2Q/zh-cn_image_0000002797992722.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=3239DEC3E44886F575CC83FBDB97BA64017B85715DB0B8C6911ACBD61DA2E0A3)
6. 在trace文件内搜索“mmi_service”，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/TDTPkInWTFy4VyLTQ2jTfA/zh-cn_image_0000002826632587.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C870FE4098A848C0D8813E1095B494D8CB2C575395B6570FFFCD16F82767F30)打开对应的进程，并点击mmi_service旁的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/w7jYloZlRAmRpH7MkyK83g/zh-cn_image_0000002826512645.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=50E41E1886DCABE7D7B5337792117C0805244E0D78B24AAEFB61AB0158414301)进行标记。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/_8aJmo_vRTqmHTLTE7UF2w/zh-cn_image_0000002826632589.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C0F0CD457289A7B7E47A789E031BC369B8A3C45ED120D6FCEF6CA5E99CF388F)
7. 展开测试游戏的包名，并点击游戏包名和touchEventDispatch旁的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/1pJEsXJFRhWDohQQ7oMpaw/zh-cn_image_0000002826512645.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACBA585B5FDD7F7CE6203CC1C7900661E0649CA8CBD719E4023CDD022ECEDF4C)进行标记。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/tZPeTVnhSzarWOee6Ir23g/zh-cn_image_0000002826512647.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=C599544024874992FD9936AB2310B015DF94ADFFAA1F50419B13B0F8D9BE2B74)
8. 通过对比设置触控区域前后从出现thp信号到mmi响应的时间，即可验证设置触控区域的效果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/zR1lJfOIT4KwD7UMuCUTnQ/zh-cn_image_0000002798152652.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=3DC5307FDA4294DC8E870E4ED99FEFD43D78BEF970659F6AC9FF966AB0144FC8)
