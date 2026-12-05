---
title: "采集性能数据"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-hismartperf-collection-0000002321404205
fileName: games-hismartperf-collection-0000002321404205
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 游戏性能诊断（HiSmartPerf） > Editor"
updated: "2026-11-12 01:26:18"
---
# 采集性能数据

#### 前提条件

游戏性能调优工具已[设置采集要求](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-hismartperf-setting-0000002321517289)。

#### 操作步骤

1. 在HiSmartPerf-Editor主界面左侧导航点击“游戏性能测试”。
2. 工具识别到手机设备上安装的应用后，您可以在搜索框内搜索或下拉选择待采集数据的游戏。
  - 若工具未识别手机安装的游戏，建议点击右上角![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/Kv1HnSg2Sbi-0ogOPNu1FA/zh-cn_image_0000002348453780.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=640FE83F01F726B4AAC8C744B1057E6BE54C02921C5FFDE363B2A6ECDB541E46)实时刷新。
  - 设备支持点击右下方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/o5fVxrNiSWiz3U7N12QAfQ/zh-cn_image_0000002382174181.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C5806DA9BCC889DA3B28941F88A784EF40EAA3F668F9F55DABDD537964DCB20)开启手机投屏。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/lOsx37NEQD2dLGZNfmr7EA/zh-cn_image_0000002780650596.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A2B78A4546D484A099DC60451376B6486B5A92EE3B5E0144A0CFED3A25F6C55)
3. 点击“启动”，手机自动启动对应的游戏后，您可以手动进入到特定的游戏场景。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/BTjaAM9OS4OFbtIknFjGlw/zh-cn_image_0000002487500885.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=0178FC2E7DB0315750954C33DE95C96B703B148DC9556EABF5072D2862B16D80)
4. 确保启动状态为“测试中”，点击“![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/Z0DgxdcHS2icXl1ERTSVtA/zh-cn_image_0000002348294012.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=49BE206DC34AF8E2EAEDA4E136F6E8270C8CCC4AE236F77F68E4FD336EDD7F5C)记录数据”即可开始采集游戏数据。如需采集当前运行的不同进程的性能数据，点击进程下拉框，选择不同进程（默认为Main process）即可切换。
  - 测试过程中如需抓帧，点击“抓帧”按钮即可开始抓取，显示抓帧完成后，可点击“查看帧文件”进行查看及分析。
  - 查看帧文件需测试设备连接Graphics Profiler工具。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/atSA0tbtTeiWPubQcbrAqA/zh-cn_image_0000002454421146.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=14E23E267F3ECA05AF1DD3B9BECA4B3B9835938D28953F759BCEF91F21F2B510)
5. 采集数据的过程中，您需在手机上进行游戏操作。若想停止采集，请手动点击“![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/HYr9Xuv-RJW9Zx5nuLXUjQ/zh-cn_image_0000002382174205.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=1ABA7E87DC01B80C38AF56D0FD0301F125582B6CBBA3189662C46A3CD82D70E2)保存数据”结束。若想结束测试，请手动点击“测试中”结束。
  - 在生成测试报告的过程中请保持手机和工具的连接顺畅，否则报告可能会生成失败。
  - 建议单次采集时长不超过30分钟，否则可能因为数据量过大造成报告生成失败。
  - 采集实时数据的过程中可监控数据变化，采集后台数据的过程中则无法查看数据变化及其测试报告。
  - 在测试过程中，您可以随时点击记录数据和保存数据来生成测试报告。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/7gKyZ_yLQQew2fitmPWZjg/zh-cn_image_0000002487420857.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A2353DF73116C3337035143606AC1331FE795CEDF3496FA2263857C3F4DB053)
6. 若通用设置的测试报告保存设置为自动保存/自动上传，采集到的数据项和游戏截图将自动保存至本地并自动上传至云端。若设置为询问保存/询问上传，您可以在弹出的“保存设置”窗口中决策是否保存至本地或上传至云端。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/1KLiiyJlS-anlBrkDZhh-A/zh-cn_image_0000002382174189.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=C950A810EFB31A864CEC6BEFC312565B53B7B1347D3E2493ACDEBDF1B0D5FBD4)
