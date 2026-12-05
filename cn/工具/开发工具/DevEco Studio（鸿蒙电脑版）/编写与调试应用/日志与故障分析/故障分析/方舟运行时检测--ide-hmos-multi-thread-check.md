---
title: "方舟运行时检测"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-multi-thread-check
fileName: ide-hmos-multi-thread-check
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版） > 编写与调试应用 > 日志与故障分析 > 故障分析"
updated: "2026-11-28 01:36:10"
---
# 方舟运行时检测

#### 方舟多线程检测

在JS运行时环境中，多线程的安全问题是一个重要的考虑因素。由于JavaScript主线程是单线程的，在主线程中创建的JS对象（尤其是DOM相关对象）只能在主线程上进行操作。如果违反了这一规则，就会导致多线程安全问题。针对该场景，鸿蒙电脑DevEco Studio集成多线程检测能力，并通过FaultLog展示错误的堆栈详情及导致错误的代码行。关于多线程检测的原理请参考[原理介绍](https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-ark-runtime-detection#section18515155816101)。

开启多线程检测会有较大性能损耗，请开发者按需开启。

#### 开启方舟多线程检测

可通过以下方式开启方舟多线程检测。

- 方式一
  1. 点击编辑器上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/tpfMsY41SJykZ0gjoHNojg/zh-cn_image_0000002791840922.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CCBFB040EB6E2F445453EE5102F51085421D44BF4B908F212BB0F25F3EE42CE)按钮，在菜单中点击Application并选择相应模块，点击右侧![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/cyjotwjTTYyLauPu4wM2vQ/zh-cn_image_0000002820680847.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED44464DFD2B5160C2974BE899968453C941D829E080FC4C24E789BDFFA2A061)按钮打开配置界面。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/PyVml-O3TBOxVpd34H8MPA/zh-cn_image_0000002820680855.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=0D39AAD6B03F2E1A7D7025E417ACBCEC6DAF5005F83534D7BADA58E8E5E9936A)
  2. 在配置界面点击故障分析，勾选多线程检测。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/1_L50POGTdCb1lmHDcp1bQ/zh-cn_image_0000002792000890.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE1717A791FCDB0FB797F593DA4174712746B46AFCF3D03F761F2ED1FE5F49BE)

- 方式二
  通过命令行开启。
  ```
  hdc shell aa start -a {abilityName} -b {bundleName} -R
  ```

#### 使用方舟多线程检测

1. 运行或调试当前应用。
2. 当程序出现多线程安全问题时，会弹出Crash log信息，点击信息中的链接即可跳转至引起多线程安全问题的代码处。关于多线程安全问题的分析方法请参考使用Node-API接口产生的异常日志/崩溃分析。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/x2yn4nmMRIGBLKi_qg7vpg/zh-cn_image_0000002820720857.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=B6F7C50F9F5E1F19A19A34461F62AE45F3424E21B18EEBBDC10B85B52E816D52)

#### 方舟native模块加载异常信息增强

在进行ArkTS项目开发中可能存在需要加载native模块的场景，开启方舟native模块加载异常信息增强功能后，可以丰富ArkTS项目中因加载native模块导致的报错信息，以便更准确地进行native问题定位。

#### 开启方舟native模块加载异常信息增强

可以通过以下两种方式开启方舟native模块加载异常信息增强。

- 方式一
  1. 点击编辑器上方![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/jvS_Vj7jTFa6o9o8ElMQaw/zh-cn_image_0000002820720855.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F05102AAB1B0263B1CC2E894C6184BF82A5253785CB155C855EFACF2920F39B)按钮，在菜单中点击Application并选择相应模块，点击右侧![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/msYLbHOoR6STm2WKD9Xe4g/zh-cn_image_0000002792000884.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=4853FC9FE1D228531EE63032BAB9F3E06AFAE36067FFB8F6BB25297486028038)按钮打开配置界面。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/9lFFKGRrRCmxx3tMQdsYPQ/zh-cn_image_0000002792000888.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E6BEA7C27599E1018CB3B6A4C9B92FDBE86DC3D9D7EEA2D6C770C9994C44DCF)
  2. 在配置界面点击故障分析，勾选增强错误信息。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/BzNnFdjXQA2AaKnTmKkx0w/zh-cn_image_0000002820720859.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=481CF7413024E67D00EB1AD64B7B93C21512D607B715585E991F637D61690037)

- 方式二
  通过命令行开启。
  ```
  hdc shell aa start {abilityName} {bundleName} -E
  ```

#### 使用方舟native模块加载异常信息增强

1. 运行或调试当前应用。
2. 当程序出现因native模块加载导致的报错信息时，会显示更详细准确的错误信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/HyIVtZqZTteICmFkcJ9Ayw/zh-cn_image_0000002792000894.png?HW-CC-KV=V1&HW-CC-Date=20261205T121133Z&HW-CC-Expire=31536000000&HW-CC-Sign=C9CC1F890D339F2C1C3F29A725B269C4B3ABFDD25AEE625A9FD25DD78CB0EA2B)
