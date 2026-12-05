---
title: "调试应用"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-testing/agc-help-clouddebug-debugapp-0000002289629821
fileName: agc-help-clouddebug-debugapp-0000002289629821
lang: cn
section: "开发与测试 > 测试 > 云调测 > 云调试 > 单机调试"
updated: "2026-11-18 03:42:15"
---
# 调试应用

通过云调试服务，您可以在不同HarmonyOS 5及以上设备上调试HAP/APP格式的应用，从而提前发现并解决问题。

在本场景下，如无特殊说明，“应用”所指代的对象包括HarmonyOS 5及以上应用和元服务。

#### 前提条件

- 调试应用前必须先申请调试设备。
- 请准备好已配置签名信息的debug或release版本应用包，且应用包大小不可超过4GB。

#### 上传应用

1. 设备初始化成功后，系统将自动进入“单机调试”页面。若您申请的设备为折叠电脑，请勿切换至“显示器模式”，因为该模式会导致网络中断且无法进行其他操作，请点击“确定”继续调试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/Phyu3boaQveWQQ0uJJTYDw/zh-cn_image_0000002789635870.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=413F3D21CF3D79FA5C477868DC4DFAEA2FD7F9529A6DE12DBF0BB67B8699CEB6)
2. 点击右侧区域“应用”页签下的“本地上传”，上传本地待调试的应用包。上传完成后，应用自动安装。应用安装成功后，您可在左侧设备区域查看安装完成的应用。
  您还可以在“我的信息”页签下上传应用，具体操作方法请参见[管理应用](https://developer.huawei.com/consumer/cn/doc/doccenter-testing/agc-help-clouddebug-manageapp-0000002578460771)。
  - 当前支持上传和安装已配置签名信息的debug和release版本应用包，暂不支持In-house应用。若应用包未配置签名信息，将被系统拦截，无法上传。
  - 上传应用包时，系统会对包名、版本和SHA256进行重复性校验。允许上传具有相同包名和版本但SHA256不同的应用包。如果待上传应用包的包名、版本和SHA256与已成功上传的应用包完全一致，则无法上传并弹框提示您。
  - HAP和APP格式的HarmonyOS应用在真机设备上安装完成后均会自动打开，无需您手动操作。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/fmDNmlkfQ1WaD_4mGRpLHg/zh-cn_image_0000002789795742.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=243D083E0001FB7A0BB98B71FF6CC68FDB68A65EBA398D061A06484411218BDE)
3. （可选）如果应用安装失败，您可点击提示框中的“参考文档”查看问题解决方法。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/qVbARXrRQ1uFBjndLuCC6A/zh-cn_image_0000002789635950.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=ABB0F4FC80C815BCFD13CAEC5556F0936A576EED100F0BA97AD08E4B2A8B947C)

#### 调试说明

目前支持以下两种方式调试应用，请根据实际需求选择：

- 方式一：PC上调试应用
  应用安装完成后，您可以直接在“单机调试”页面通过鼠标滑动、点击等操作来调试应用。
- 方式二：扫码在本地手机上调试应用
  应用安装完成后，将鼠标悬停在“单机调试”页面的二维码上，然后在您的手机上左滑进入负一屏界面，触摸右上角按钮扫描二维码，将调试界面投屏到您的手机上进行调试。

#### PC上调试应用

完成应用安装后，返回“单机调试”页面，您可在左侧设备区域通过鼠标滑动、点击等远程操作调试设备，了解应用的运行和使用情况。

您还可以在右侧区域的不同页签（基于所选调试设备动态刷新）中，根据实际需要进行其他调试操作：

- 应用：您可以手动安装或删除已上传的其他应用。
- 控制参数：您可以通过控制参数面板与调试设备进行交互，支持剪贴板同步、打开网页、推送图片至调试设备、Shell脚本调试和模拟定位等操作。
- 截屏：当您在调试应用过程中遇到需要保存的特殊场景信息时，可以通过截屏功能保存场景界面，方便后续定位问题。
- HiLog：您可以在线查看和导出设备运行期间的系统日志和应用日志。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/pzdZ31R_RvWDnUg8e0ufHA/zh-cn_image_0000002818955315.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA9B8B638A2EBC93F5B617504671335F8E5617987C9AF7C692AB9477C07A1A38)

**界面按钮说明**

| 按钮位置 | 样式 | 功能名称 | 功能介绍 |
| --- | --- | --- | --- |
| **顶端区域** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/gVgcEajJTc-heNP6bkS7Cg/zh-cn_image_0000002818955211.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=34F47FD48AED45762C4D6BF494C30FB859F3B4E7EB0830AAE54A65D772E53E9B) | 设置权限 | 点击该按钮申请设置权限后，系统将开放已申请调试设备的部分“设置”功能，例如开启深色模式、切换输入法等。详情请参考[设置权限](#section181007123237)。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/qCinJO6cSlmu77LoIgyuiw/zh-cn_image_0000002789635872.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE0791C5D9F682A59D0A9CF164C728604480A91918288EE60404D898BEAB5315) | 设备报障 | 调试过程中，如遇调试设备发生故障，可点击该按钮进行反馈。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/_mHZxN84RYCtrwU7CUzEfg/zh-cn_image_0000002789635934.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=359DEA23D1719683F244CAC339C1D6031031DB5FEEE6A3E8F466CC991964E2F0) | 停止测试 | 在单次调试时长未用完时，可点击该按钮手动释放设备以提前结束调试，系统将按照实际使用量进行扣费结算。 |  |
| **左侧设备区域** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/evA4vGp1TpaFSPCbCoEbsw/zh-cn_image_0000002818835207.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=962924F27686241E931E92C70E3393D9F339F4AACC51AA9C73AF5BA54DC1484E) | 多设备切换 | 在调试界面切换想要调试的设备。系统最多支持同时打开两个窗口，申请两台设备进行调试。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/LblnsbyrTBqBd2OQ_D2vrA/zh-cn_image_0000002789795788.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8FB555284DF0DFB60D2693DC52BED1A852188061DA50C514E832BF81E1DF0DF) | 显示设备详情 | 显示当前调试设备的基本信息，包括设备型号、系统版本等。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/zutvWP0yS2-Q6HB-fghMdA/zh-cn_image_0000002789795760.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=795285002D1A0B94C84585B3F42EF3691FBC54C5D4CE6B05AC56EF8611F7EE99) | 切换设备分辨率 | 根据需要选择设备分辨率，分辨率选项包括：流畅、标清和高清。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/fHnwakSqQYuWJl1CNE9XYg/zh-cn_image_0000002818955117.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E78D2CE2E0E58A0B78B8F79C842C6B800DB5339AF6BED58EDD209F721E0CD2D) | 放大 | 放大设备界面。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/GsiCOW0tRVW4Y4vFCuN_IA/zh-cn_image_0000002789635976.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=94FDB397A7AFC7D33C6ACDB0CC4FA3468858BB2619C4BA4B4308180DFDA2E4E3) | 缩小 | 缩小设备界面。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/0wu-5yglRbSxE4Hc58JWyQ/zh-cn_image_0000002789795920.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=06DCE05175FD8CD701192CD43E626AA04C558E2B31B48868C5D76CE9D7D208A3) | 按钮组 | 点击后，将展示按钮组中包含的各个按钮。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/mkQQD8pxRPCNsSmlsO1HpA/zh-cn_image_0000002789635984.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=73723D422E3420ED22262103BF8E8EE3C450330F99FED5E4370BB3C99735730B) | 内屏 | 以内屏展示调试界面。 **仅选择阔折叠手机调试时显示该按钮。** |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/XsLnElrGQ4WsvMFn0jeIhA/zh-cn_image_0000002818835219.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C9BE2B94066E27695C53BA47A1C94BFE92C7DAFE766FE615EE522AED8AC7CC9) | 外屏 | 以外屏展示调试界面。 **仅选择阔折叠手机调试时显示该按钮。** |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/XXQAF2cLQKyXKyUqUmT_9Q/zh-cn_image_0000002789795856.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=B77AD9B501CC0DC382D9F5578895BAF0DB186E4F904EA489F6187093FBC73CB2) | 内屏 | 以内屏展示调试界面。 **仅选择内折叠手机、双折叠手机或折叠电脑调试时显示该按钮。** |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/PFBKIuxTQN-BOjN70_DbaQ/zh-cn_image_0000002818835199.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=3376C7E7002B6A90D6D6C6F289748678544AB6993705F7D28B728EB30C9EDE78) | 外屏 | 以外屏展示调试界面。 **仅选择内折叠手机、双折叠手机或折叠电脑调试时显示该按钮。** |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/5HMBhTCbRtm3GM1CctqoZg/zh-cn_image_0000002818955257.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=2826222071AA52C8DE8A99BCD9917B47660056BFE6DAD67BE39436B18109DFBB) | 三屏态/三屏 | 手机完全展开，以全屏展示调试界面。 **仅选择三折叠屏手机（例如Mate XT系列）调试时显示该按钮。** |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/r9G2PIAmTWWojRyJ28Qcsw/zh-cn_image_0000002818835323.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=25F167F2CEA779B9A2C957BDBFB88654A0DC07FDCE9FF13B8A024124D6C3B89E) | 双屏态 | 手机左右两块翼板向内折叠，以内屏展示调试界面。 **仅选择Mate XT或Mate XTs型号的三折叠屏手机调试时显示该按钮。** |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/RfnlTX9gSiawaEj9D8t8ow/zh-cn_image_0000002818955137.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=F71B0C2CFEA152BA0B42A146510F05A4A5AE272B0646DF88AB2B73F7E0161FC7) | 单屏态/单屏 | 手机完全折叠，以外屏展示调试界面。 **仅选择三折叠屏手机（例如Mate XT系列）调试时显示该按钮。** |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/Ne-aRbAaS_CkIklbNBE4KQ/zh-cn_image_0000002789635944.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=D034267298B72084A27D5EB626A837FC308F0FA75A704A658B92C65F4E86FD9F) | 左折叠右展开 | 手机左边两块翼板折叠，只展开右边翼板，以右边内屏展示调试界面。 **仅选择Mate XT 2型号的三折叠屏手机调试时显示该按钮。** |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/8DeUpCNHTMGaHYv9qa9o2g/zh-cn_image_0000002789635806.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=4556BAF810EE223E43A85C65FDEEAA2BE109F7580CC13F443DD0E85F1834F459) | 左展开右折叠 | 手机右边两块翼板折叠，只展开左边翼板，以左边内屏展示调试界面。 **仅选择Mate XT 2型号的三折叠屏手机调试时显示该按钮。** |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/ynKnwiUMSuWxz_IxXxfp9A/zh-cn_image_0000002818955321.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=428683D44FDAA5C17F6EACFAB78FC72B7DFCD1468D7F8608389F75D85AE9698A) | 左半折右展开 | 手机左边翼板半折，右边两块翼板展开，以中间内屏和右边内屏展示调试界面。 **仅选择Mate XT 2型号的三折叠屏手机调试时显示该按钮。** |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/bLDSr1U1RfK213Xy_pqeSA/zh-cn_image_0000002789635874.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=82D1D9E56E08993E3B19D2EEB67AF8992A2DA098E7EC5BA83506E9A9A8FE206C) | 左展开右半折 | 手机右边翼板半折，左边两块翼板展开，以左边内屏和中间内屏展示调试界面。 **仅选择Mate XT 2型号的三折叠屏手机调试时显示该按钮。** |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/Og03XPKoQzOy9x0CYIipNA/zh-cn_image_0000002789635990.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=90584EBF46CED77E28B8CD18E911D3E7384DBFA088FB6F42A7E200902CA36CA5) | 左半折右折叠 | 手机半展开并反向立在桌面上，以外屏展示调试界面。 **仅选择Mate XT 2型号的三折叠屏手机调试时显示该按钮。** |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/uxBf7tcbQZ2sE5WLlYAopQ/zh-cn_image_0000002789795864.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA1A5895E7C5F628AC3235CEB60466945B636090BB2723623658626CABF59F76) | 获取控件树 | 由于隐私安全的限制，登录界面不会显示屏幕内容。您可以通过点击该按钮启动辅助控件绘制功能，系统将自动绘制与登录相关的控件，以帮助您完成账号登录。详情请参见[使用获取控件树按钮完成登录](#section1851413117162)。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/NLqTVDUcQZCfte2tK1NCvg/zh-cn_image_0000002789795792.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2B290018ED755E415CA78DFD131D80BF56C6A5C3FE72D06198134C253E78F4F) | 逆时针旋转 | 根据实际情况切换横屏或竖屏。 说明： 在不支持旋转的界面，点击“![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/WBR9vVMNRXe_jCaY4QxQEA/zh-cn_image_0000002818835245.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=1FE3CEF057504D634BED68561A7E0EC69D2045E89D7C16E550849398F16BBD45)”，界面右上角会提示“不支持屏幕旋转”。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/FN7BbW0wTSmdlPkKR2Iung/zh-cn_image_0000002789795812.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFDE828A00589D576CA0615AE863DDFEB61727BFE4A7CDF2646AB3149569B715) | 顺时针旋转 | 根据实际情况切换横屏或竖屏。 说明： 在不支持旋转的界面，点击“![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/LHltebPQTA6TZ4wKvaxz3w/zh-cn_image_0000002789635954.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=98A66A7148866EA5C39B1214D3151FF982074931090A4797509A7D3C3FB04E69)”，界面右上角会提示“不支持屏幕旋转”。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/bHGgrFkkRFaR0vyI2SOZtA/zh-cn_image_0000002818955149.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=100ED371A8E9A043E18CE1AB4D58FE0BF3102EF3079242BD844B0FEEC8F28864) | 双指捏合 | 在某些特殊场景下，例如地图或图片处理类应用，当需要使用捏合功能时，请点击此按钮。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/G9tJiN5ERSuRFHpRVCwktw/zh-cn_image_0000002789795914.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=4465D329B967C29B7F38E06B543BD254BEE0EEA65B8DC5A8A5B71F0E55D8E7D7) | 双指展开 | 在某些特殊场景下，例如地图或图片处理类应用，当需要使用展开功能时，请点击此按钮。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/AKsPalmITYWRcF4yS6O36g/zh-cn_image_0000002789635912.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=A0A67D4EDA83C113F83D9CC6689D24CE0290F44F12EB8DDAABDB42F1958C8386) | 截屏 | 对调试设备界面进行截屏。 调试过程中可在调试界面右侧的“截屏”页签查看截图。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/98i0v-5zQyetxEwRORnG2w/zh-cn_image_0000002789795878.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=98BBF86809183F469F989F422281F6A8CE14F88F3483767B161DA7508BEBBE7F) | 电源 | 使设备立即进入黑屏状态或是从黑屏状态唤醒。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/SLflqgXkTr-fyN15aETQpQ/zh-cn_image_0000002789795838.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=192E3C2333910FDB854217BA4EA8FDCAC1CE4EA32C93CDE89A1C48294F81E0A5) | 返回主页 | 使设备从当前操作界面返回主页。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/6U5YCvs1QxCknxohJADGEw/zh-cn_image_0000002818955103.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=C859AC3D523477656CC1C936C96C087DD79527FC51209A96B390B270EAE4B436) | 返回 | 返回上级界面。 |  |
| **右侧上传应用区域** | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/w-52t8a6SJyz9pmZk51J7w/zh-cn_image_0000002789795834.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACDEFA7B010B49713EC713A40F4B4A16577804C2E40E39D7D919470BE42E52B1) | 安装 | 手动安装已上传应用。 |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/p2uMFWgvSSantGYarGPpTg/zh-cn_image_0000002818955199.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=2459BD3B69DADC3693B34B3ED3BBBA72044B2A33F88A60B20095478965E22D53) | 删除 | 删除已上传的应用文件。 |  |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/Bkquwpo8Qpa1Q2As7hEUxw/zh-cn_image_0000002789635982.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A09CB98E771B07BDBF71D1D83414063BF633C6694F379D885811DC5C9DAE77D) | 更多 | 显示已上传应用的基本信息，包括文件大小、上传时间和API Level信息。 |  |

#### 扫码在本地手机上调试应用

1. 应用安装完成后，返回“单机调试”页签，将鼠标悬停在二维码上。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/9QOTPj1NSFGeBEuYJuOSLQ/zh-cn_image_0000002789795722.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F09C8EE9819AEA45736E4909084DB67D39816A007251F23FF22425A846767A9)
2. 左侧设备区域将显示完整的二维码。此时，您可以在本地手机上通过开发者联盟APP扫描二维码，或向左滑动进入负一屏界面，然后触摸右上角按钮进行扫码。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/kOL89wWMSOmygxAyfb89rQ/zh-cn_image_0000002818955151.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9C3F6921F1BF664DC02EC8F27B5DE5A0FB8B011D57355A31DC03B703EBC82DB)
3. 当左侧设备区域显示“远程手机操作中...”时，表示调试界面已成功投屏，您即可在本地手机上的浏览器H5页面调试应用。
  当您在手机上调试应用时，PC上“单机调试”页面右侧的应用、控制参数、截屏功能将不允许使用。如果您需要上传其他应用软件包、使用控制参数面板调试或者截屏等，可以点击左侧设备区域的“断开”，系统将停止投屏并恢复应用、控制参数、截屏相关功能。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/RCEANJyaRvScguJSSeBNRw/zh-cn_image_0000002789635972.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=D4F4506003B7648A2CF02CAF2DB5A67C162E1365B5336B36206B3D2F0DE475BF)
4. 当手机调试界面提示您调试时长不足2分钟时，如果您需要继续调试，请返回PC端延长调试时间。延长调试时间详情请参见申请调试设备。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/IxeRWcSmQ9K5VCFHQkkoXg/zh-cn_image_0000002789635824.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=29188F71E7FC409853C6D9E2130DF54464F76826746D4706B1BD13FC0BFC7C42)

#### 使用获取控件树按钮完成登录

在应用调试过程中，由于隐私安全的限制，当系统检测到进入登录界面时，会显示黑屏以避免展示屏幕内容。您可以按照以下步骤完成登录：

1. 当进入登录界面出现黑屏时，调试界面会弹出提示框，请点击“启动”。若未自动弹出提示框，是由于个别设备存在差异所致，请点击左侧设备区域的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/US-LckHMSBqRivche-JN9g/zh-cn_image_0000002818835189.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=5604596839C97B664B94CB7D5D6B08853DD41B9DAEAFB13A8407DD0FE644840B)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/g0OJpk3XTpuu79V_Ysbu_g/zh-cn_image_0000002818955107.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=D3C23E5B622DD6794BC425974D7A487B7BE713A6DA1F0B65C477681230D1D506)
2. 系统将启动辅助控件绘制功能，设备界面会绘制出账号、密码/验证码等控件，展示效果类似如下图。此时，您可以输入账号相关信息进行登录。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/hKDnfFYgRJO2aEP13QeqQA/zh-cn_image_0000002818955131.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=50635C9A969387DDD4F9BD4B267C02ADB8F09C7ABFDEC99414B7EF957EF2B3D7)
3. 登录成功后，设备调试界面会自动完成刷新，界面显示将恢复正常。此时点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/SqhLsYz5Sk2YThHTCETVdw/zh-cn_image_0000002789635994.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=37BB13EC134CAB5E4FCD7D52EBC438B8815C13627CDB550C377C4AC5790B2F00)按钮可以去除设备界面的绘制控件。

#### 设置权限

为满足开发者的日常调试需求，云调试服务对远程真机设备开放了部分“设置”功能，例如开启深色模式、切换输入法等。在修改远程真机设备的系统设置之前，请先按照以下步骤开通设置权限。

1. 在调试界面，点击右上角的“设置权限”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/IyA7H_6TSDSBMb92tTp7Sw/zh-cn_image_0000002789795884.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=E459C51465D68208C459120B99CBE6048CCEEB8799B46500C8571BFBB097BE22)
2. 请仔细阅读“设置项权限申请说明”弹窗中的远程真机使用规范说明。如确认需要申请设置权限，请勾选选框，然后点击“申请权限”。
  - 基于安全风险考虑，开通“设置权限”后，云调试服务仅开放部分“设置”功能，以下高风险操作仍被禁止：设置锁屏密码、登录/修改华为账号、管理云空间、开启设备锁/查找设备、尝试Root、自行升级或降级设备操作系统版本、恢复出厂设置或刷机，以及其他任何因非正常使用行为导致设备无法恢复或严重影响后续用户使用的不可逆操作等。
  - 每日申请设置权限的次数上限为10次，以账号为维度计数。规则如下：
    - 统计周期：自然日（00:00~23:59），以北京时间为准。
    - 计数规则：以点击“申请权限”按钮的时间为准，每成功申请1次计数加1。
    - 重置规则：每日00:00自动重置所有开发者账号的申请次数。
    - 权限有效期：单次调试结束后，权限将自动收回。如需再次进行设置操作，需重新申请权限。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/6Bvw-bG0SuWcz78QMlu3Wg/zh-cn_image_0000002818835233.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E59BD1B04017D775BEBE36425742A3E789D838C38988816C803FEAC538CDA34)
3. 当调试界面顶部出现“权限申请成功”提示时，表示设置权限已申请成功，您即可在左侧设备区域进入系统“设置”界面进行操作。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/DoYGBgsSR7yxfab_qByVIA/zh-cn_image_0000002789795904.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC2E1F8E66144F83851B6B28D34F7E0F089DC6CED341CF244C36993038BDB4CE)

#### 释放设备

当您申请的调试设备的使用额度未用完时，您可手动释放设备以提前结束调试，方法有如下两种：

方法一：

1. 在调试界面，点击右上角的“停止测试”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/1FufF0p-Tsi7PPa9PorXHQ/zh-cn_image_0000002789795814.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=8DD7A9AB9FDD886C31F12CF158ED872A4B1FB31D556A9543A846FEA001531FBD)
2. 在弹出的提示框中点击“确定”，即可结束调试并释放设备，页面随即跳转回“机型选择”页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/_wYb-4XxTQOi4bN2CSQ6rw/zh-cn_image_0000002789635822.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0FB98453AFC83FA5DCE0C8E31818DB43C7A640ED61C33AD77534D1ED917F098)

方法二：

1. 在云调试服务下“我的信息”页面，点击“单机调试”。
2. 在“设备列表”下，点击想要释放设备“操作”列的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/Z-eHqHgtTMKGgX8IpyQvJw/zh-cn_image_0000002818955217.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=820695986D1980AC504F3ECB619A3AF8EDD9710BCCE60BC817DD7A100BF72259)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/qutmXdNHTrGV4RQLKYz8AQ/zh-cn_image_0000002818835221.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF2398920F9DDA230F707681C613B6FC9FBB86F686A11CFD85C4F5B03D7C7043)
3. 在弹出的提示框中点击“确定”，即可结束调试并释放设备。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/oAPEQlmTTuSCLfnB6RaCrA/zh-cn_image_0000002789635916.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E4D0CAF9C5BA6C192DDE6C65F28DB5C684FDC233DFEE8BAAB087A595AC4036F)

#### 设备报障

如果您申请的设备存在故障，您可以通过设备报障告知我们。

1. 在调试界面，点击右上角的“设备报障”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/HW6uHS28STmXiRSrgvMt3Q/zh-cn_image_0000002789635918.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=DAAF1A3C3CD311E2F0CA64A30E7F70D59CF10E8ABF44760516D09EF3941E6E0E)
2. 在“设备报障”弹出框的文本框中输入故障原因后，点击“确定”。收到您的报障后，技术人员会尽快处理。
  “故障原因”长度为5-100个字符，仅允许包含中英文、数字及以下特殊字符：~$@#%&*/()（）《》-+_，、：:。,!.?？=或空格。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/THobuzlnSR6IOkOiR3AOow/zh-cn_image_0000002789795868.png?HW-CC-KV=V1&HW-CC-Date=20261205T121345Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D52F12790EF13892B6FE26C63963B4A1F56D2773ECED6E51E7E054E27644610)
