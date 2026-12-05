---
title: "使用ASCF助手开发"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/ascf-assistant
fileName: ascf-assistant
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ASCF框架开发元服务 > 获取ASCF开发工具 > ASCF插件"
updated: "2026-11-27 07:14:52"
---
# 使用ASCF助手开发

为了方便使用VSCode的开发者，ASCF团队开发并维护了VSCode插件——[ASCF开发助手](https://marketplace.visualstudio.com/items?itemName=atomicservice.ascf-plugin-vscode)，提供了一键式项目创建快速转换及调试功能，帮助开发者开发元服务。

在使用VSCode插件前，需要先安装DevEco Studio并配置好环境变量。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/3n40Ql-2TcWDI0nFW3j9Rg/zh-cn_image_0000002825519479.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=31B635B58DF74B51CD6B6575E0F42FC12E0BEA9DAEF5C1FFC736AD84EC46DEDE)

#### 安装使用

在VSCode中，点击“扩展”在应用商店搜索“ASCF Assistant”并选择安装，在侧边栏出现元服务图标![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/OUcj7Y2ZTH6fswAk4hX6iA/zh-cn_image_0000002797159480.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=C28F9AD9454F33C1A7B3D60167765CBC2627EB9575B1C6E00CC3C7C173A45C2B)即安装成功。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/wWSxX3e3RXmz2LNRrZtcJA/zh-cn_image_0000002825519463.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8A390EA4A3CBC5CE599219F5FF6B68030962128EE412809812BDB6991BB51E4)

点击元服务图标![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/RwkvX2dyTQuEjFK4ZSQE6A/zh-cn_image_0000002796999540.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=1753C4BE55318107A3B03D059F6BF62746D57032366132CA51C350B9C7295A5F)即可使用ASCF助手开发。

ASCF助手1.0.7版本新增开发者主页功能，点击元服务图标点击元服务图标![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/-MmVzrS5TP24o1nqCNRVMQ/zh-cn_image_0000002825599447.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D77F9950E07A9978D61D0031813A40B54F38DBB51C70A7A0339C850A5AB24A9)可打开开发者主页，方便开发者开发元服务。详细请参考[开发者主页](#开发者主页)。

#### 新建/导入项目

#### 新建项目

1. 点击新建项目按钮，打开新建项目页。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/g4u-UsoqQWGKDSdULlCL9w/zh-cn_image_0000002825519481.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=79E7153C7E0DBA5761E59942401071C97FDF4A20066CD2ACD402315731DA361B)
2. 按提示配置项目信息并创建项目。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/_RAXm-eLR6OF60HHIQE-uA/zh-cn_image_0000002797159482.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=56E286B13506B9E9D31E9634803244B9D64B042FA048D57E2CB0BCCBB8AF7DF4)
3. 可以通过切换左侧的模板类型为行业模板，自行选择对应的行业模板进行体验开发。当前已提供教育、电商、新闻、阅读和外卖模板。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/qO-FWZuWQpOmZwL9-xD-kQ/zh-cn_image_0000002796999542.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=35D312BC324358D4ACC8638F3AD09E75C40022FB5B1E183F499D6A9D9BD72E42)
4. 填写项目配置相关信息，点击完成。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/o7TC1ZQMR1C0lrJwQYjAcw/zh-cn_image_0000002825599449.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=748CB8C4A02B44A3456CFD27D59721DC62121DF6FCA57EBBA191267F48BD879F)
  | 项目信息 | 描述 |
  | --- | --- |
  | App ID | 可通过在[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/)上，可以通过“开发者管理”左侧 > ID、证书和Profile > APP ID，可查询元服务的appid。 |
  | 项目名 | 创建的该项目的项目名。 |
  | 项目路径 | 创建的项目保存的路径，请确保选择的路径文件夹为空。 |
  | 设备类型 | 可选择元服务可运行的设备类型，当前支持运行在手机/平板上。 |
  App ID可以通过[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/)查询，但是vscode插件目前不支持元服务生成签名，需要开发者将对应App ID的签名配置到新建项目根路径下的build-profile.json5文件signingConfigs字段中。其中签名配置可以使用DevEco Studio项目自动生成或者已有的签名。
  例如：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/jsI_18M7SzCqhvqUK6tCgQ/zh-cn_image_0000002825519483.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=68F1BC9577C01EB44230737EC323C6A893837C6221BF53B792010EE4CE0EE900)

#### 导入ASCF项目

1. 点击打开ASCF项目按钮。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/P9_jaG3vTDKQaEHjQBU-sw/zh-cn_image_0000002797159484.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=30D29813BCF853207ED7D853DAD2C83EA543C13B24B6A223848A5C91FC7CFDC5)
2. 通过历史记录右键点击导入ASCF项目。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/RsMlhbCjTbu0hg7xksPC9A/zh-cn_image_0000002796999544.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=EBCC4C0E0F355EA185B23014584057DA94DAAEE69DC588B3F6C1E6D2AC0B1B1F)

#### 转换小程序项目为ASCF项目

1. 打开新建的ASCF项目，删除其中的ascf/ascf_src目录。
2. 点击转换按钮，选择小程序项目(微信小程序/支付宝小程序)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/q747V7uTRjOKTc8bqeHVbw/zh-cn_image_0000002825599451.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BCC3CA827570B66399DAE2CA1499A4E7CCAAC8CC28C9EFE507DC1E2F5BBE940)
  转换成功后，可通过右下角打开转换报告查看转换信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/BFCIOT3BSuSOXg-nDrfZxA/zh-cn_image_0000002825519485.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=E89051A4D01875EC28C8B569A5394CD7800A4E6BAD01EF473AA24CB630926F34)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/KHSJF33aTLqHt_wvtXyVkg/zh-cn_image_0000002797159486.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A358934C9FAB7992F64D816E7A0EAA6189C03683AA7FD3662B8409FFB42C573)

#### 开发指导

在开发过程中，ASCF开发助手支持以下特性，能够帮助开发者更便捷、高效地开发元服务。

- ASCF开发助手支持一键创建页面、组件。
  通过在目录文件下右键，选择一键创建页面，即可快速生成页面所需的文件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/7JBwtx70S5a-3LLVnXscqQ/zh-cn_image_0000002796999546.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0D1A8122941DDA6FD066D607A4350ECBF0C088B6A99C7417B663B54AC1EE49D)
- 智能联想，接口补全。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/pHjZBoxzT_eFuxJAMM4Mqg/zh-cn_image_0000002825599453.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C0B09F737C88CE78DFE370ECD84653DD424112065958BF2D178C1DEE4B30E2B)
- 代码高亮，组件属性自动补全。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/XmlMNR7fQs6eTjuuSlDJcg/zh-cn_image_0000002825519487.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=F7AFF83826DC72C65F6BC06895CFEFEB20B59713F545C1BA983146836C333510)
- 一键生成元服务图标。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/Rr-7XwPlT6O6glzhVrc7qQ/zh-cn_image_0000002797159488.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=372971DBAB2C235095404B90A83CFAE5B7156765C44E562A7A238B6BBCAEF379)
  详细请参考[元服务图标生成工具](#元服务图标生成工具)。

#### 编译元服务

可以点击VSCode下方运行按钮，编译元服务。如果已连接设备，会自动在已选择设备上运行元服务。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/GSCfsNSzSfSegLbfYIM0IA/zh-cn_image_0000002796999548.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A7ED93B4C762933A72E20F0D00216E5C446D7461E434E864004B994AC7C39D8)

启动构建后，会自动打开ASCF Assistant运行日志面板，可以点击旁边齿轮按钮进行日志级别查看。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/vH8RcLatQACKiUrQ1W26Mw/zh-cn_image_0000002825599455.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=D977B5FE5BFCC40DD5404D6AFEC374CA9B7FF299AAA6A481296BD98AB472F41C)

ASCF助手1.0.8及以上版本，支持HarmonyOS 4及以下设备上投屏功能，启动运行阶段自动开启投屏显示。

1、Mac OSX系统暂不支持投屏。

2、需要关闭运行时启动投屏功能，可以在setting > Ascf-plugin: Run And Start Screen Casting配置取消勾选即可。

#### 功能按钮介绍

除了编译运行按钮之外，ASCF助手还提供了常用的功能按钮。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/IYoS0f03RRmT4RjXmMeufQ/zh-cn_image_0000002825519489.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA0EFDE947D367985485FEF272CE763BD6F6D000FA3DAFB6CA9C152E630E9372)

#### 选择设备

开发者可以点击“选择设备”（[功能按钮介绍](#功能按钮介绍)图中的标注①），选择已连接在电脑的设备。如果连接设备发生变化，需要重新选择。开发者可以点击“选择设备”（[功能按钮介绍](#功能按钮介绍)图中的标注①），选择已连接在电脑的设备。如果连接设备发生变化，需要重新选择。支持HarmonyOS 4及以下设备、HarmonyOS 5.0及以上设备上调试运行。在设备选择列表会展示设备名称和系统版本，选择对应的设备进行调试运行。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/Q9bs2L0bTWSggUUt76vAfQ/zh-cn_image_0000002797159490.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=0012B83E86387D4CB40E23CB6C271E77840B64DEF350E1626976C86C0E7D8D50)

切换连接设备后，需要在运行之前点击“选择设备”按钮切换设备。

#### 切换编译环境

开发者可以点击“编译环境”（[功能按钮介绍](#功能按钮介绍)图中的标注②），切换编译环境。

支持调试/发布编译环境。

- 调试环境下使用调试编译，默认不分包，有sourceMap，支持调试。
- 发布环境下使用发布编译环境，将会对代码进行压缩混淆打包。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/haXosL9DSl2uqeHKGomaBw/zh-cn_image_0000002796999550.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=AB6EA41B6748BB8B7C23BF06CA1062D0B9AF3DA8991BB6D410AB45554E343EA6)

选择HarmonyOS 4及以下设备，元服务有以下产物：

- 选择编译环境：调试，不分包，产物为entry\build\default\outputs\default\entry-default-signed.hap；
- 选择编译环境：调试，分包，在ascf\ascf_src目录添加ascf.config.json文件并配置{ "disableSubpackages": false }，产物为ascf\build\name-default.zip；
- 选择编译环境：发布，产物为build\outputs\default\name-default-signed.app。

在HarmonyOS 4及以下系统设备上，需要[下载安装快应用加载器](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/faqs-quickapp-loader-manual-installation)调试运行元服务，可使用adb命令在快应用加载器上运行上述产物。

通过服务器的方式：在上述产物目录下启动服务器，${appid}替换为自己的appid，${app}替换为产物名。

```
http-server -p 3000
adb reverse tcp:3000 tcp:3000
adb shell am start -a android.intent.action.VIEW -d hap://app/com.atomicservice.${appid} -p com.huawei.fastapp.dev --es pkgUrl http://127.0.0.1:3000/${app}
```

通过本地推包的方式：path/to/app替换为上述产物的路径，${appid}替换为自己的appid，${app}替换为产物名。

```
adb push path/to/app /data/local/tmp/
adb shell am start -a android.intent.action.VIEW -d hap://app/com.atomicservice.${appid} -p com.huawei.fastapp.dev --es pkgUrl file:///data/local/tmp/${app}
```

#### 热加载开关

开发者可以点击“热加载”（[功能按钮介绍](#功能按钮介绍)图中的标注③），选择是否开启热加载编译运行。点击运行按钮，即可启动热加载编译运行。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/u43ElNJfTCenqVsdmMFj_w/zh-cn_image_0000002825599457.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=EAE6884840127C0CE47FE846B66E25B63010747DEDDDAA06776016165C21E237)

HarmonyOS 4及以下设备暂不支持热加载。

#### 打开日志

开发者可以点击“打开日志”（[功能按钮介绍](#功能按钮介绍)图中的标注④），开发者可通过日志级别和搜索关键词来筛选日志信息，还可以使用日志导出、折行显示、清空窗口日志等功能。设备连接电脑后可以点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/masqW3TxTeyNszaWBV3KHQ/zh-cn_image_0000002825519491.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=4EA800D4FFEC240C6AA0B40138CFFB94FE961D5480F9390BF0655F883CBC6EFF)启动日志功能。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/QfGwpBVMReKLIy_6ykoDdg/zh-cn_image_0000002797159492.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=506A060B208E7206FF5891B404487AB16046B8FEB344FFCE10CE48CD01851FE1)

设备连接电脑，启动了ASCF元服务后，可以启动HiLog日志功能，查看对应级别日志。

HiLog日志窗口各个按钮的作用为：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/phaK9yYSQlq_Rul6yZm9Sg/zh-cn_image_0000002796999552.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=A50DA3FD0A09438CE8634436E77C17DC303D542386911449FD8A6BA2213F05F9)单击该按钮可开启日志进程。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/bQgFiaATRvGOfY_KpnHrig/zh-cn_image_0000002825599459.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=388418708B1CD5A1DE886EF40F201B23EA026F08642D794F4130AC240725ADA1)单击该按钮可暂停日志输出。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/3e37byOSSLy2kFDTVxRz7Q/zh-cn_image_0000002825519493.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0AD8C68818B15618BFC007F6F72AC682649562F884E05CBB111F64F9760F737)单击该按钮可恢复日志输出。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/sY2-3JOTRJqVQwgRvzG0og/zh-cn_image_0000002797159494.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=11BA4B6D56CAAB2991EB085EA063B17FDAEF4DCDE0E46432AC4885B6E744D3A0)单击该按钮可以保存日志缓存到指定文件。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/-TkTc0wESrqF0yf6DyU85g/zh-cn_image_0000002796999554.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=8559EA04F4937A2D631792AB917E1A8E6328DEDDEA55EA4ADB13C06ACF268BBB)单击该按钮可以日志自动换行显示，否则日志按行显示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/bTPyF9nMRxqgiu6wEPyKFA/zh-cn_image_0000002825599461.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACAEBD061B0FC7E9BC99383F1170E9E68901C438FC9345E2FC60F7A9E5DC442F)单击该按钮可退出日志进程。

#### 按运行中的元服务包名过滤日志

HarmonyOS 5.0及以上设备默认会根据项目的bundleName查询运行中的元服务的进程，查看该进程的日志。如果没有匹配到进程，自动选择“不限制”。如果需要查看启动日志需要先根据“不限制”启动日志，然后再运行元服务。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/c7P3aVeTTT-7GP-JJMomGg/zh-cn_image_0000002825519495.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C7D4CBFFCEEB95D97C581737D3A48CD5C7B11AAFD8558F8CE7D43349A0F6F1E)

HarmonyOS 4及以下设备默认会查询运行中的元服务的进程，查看该进程的日志。如果没有匹配到进程，自动选择“不限制”。如果需要查看启动日志需要先根据“不限制”启动日志，然后再运行兼容版元服务。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/GKp8QRmLT1-adsn1wKZqew/zh-cn_image_0000002797159496.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=873A80BEF7D44F584687DE43CB690B1E83BD660860E49761E5B3FCE6087C7437)

#### 按关键字过滤日志

支持输入关键字过滤日志。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/iiPXHZPrQs2_6JmtklLS7w/zh-cn_image_0000002796999556.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAB293B39B35CB814864A1482C8F35A950FAA693E397327EB3EF31F58FACB94D)

#### 按日志级别过滤日志

支持下拉筛选查看不同级别的日志。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/nXLmXSWqRwCcDwmDTn7aLQ/zh-cn_image_0000002825599463.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=46FD98F4F3C460B4B371AB789B0521BBC9321759AF3332EEC6912B1692456782)

#### 按domain过滤日志

支持按domain查看日志。默认为0x006F（表示开发者元服务打印的业务日志）。配置空打印所有日志。支持多个逗号分隔（如：0x006F,0x8BF2）。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/uH2yzGkeTYet2SM9SLSMVA/zh-cn_image_0000002825519497.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=85C41CF860667CB10FBB3883BBC7D4C9C9AAF0AA54C89267B8FD0FE4836BEE53)

#### 缓存最大日志数量

默认内存缓存日志最大数量为5000。可以按需配置为更大值。

- 较多日志数量可能会影响性能，请勿配置太大的值。
- 修改完之后需要重启日志进程才可生效。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/JvKbIp_SSBO0zl0CXTv5Mw/zh-cn_image_0000002797159498.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=C5DFD1306EAC32240395D94B9326218CA5D5A78031716F984ABAEECED6594F7B)

#### debug调试

开发者可以点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/NvmkvcdvQJS783t6BFs5zQ/zh-cn_image_0000002796999558.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=38DB1B9468561F6C55383ED7617E934D83B85464BDF694DE734216D3E2B366F9)，选择是否开启调试。点击调试按钮，即可启动debug调试。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/q-VsV-zDTEaZxGoH9ElRag/zh-cn_image_0000002825599465.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E419244D61A047179CAE300BEC7C0D513358C6AC107F3442E642415DE580666)

详细请参考[ASCF助手调试](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/debug-ascf-code#ascf助手调试)。

#### 元服务图标生成工具

元服务图标生成工具分为两部分：IDE工具和SDK。

**IDE工具**

和DevEco Studio中[生成元服务图标](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/atomic-service-icon-generation)的方式类似，在ASCF助手中开发也可以直接生成元服务图标。

ASCF助手1.0.5及以上版本支持使用元服务图标生成工具。

1. 在安装ASCF助手并打开ASCF项目之后，在项目中右键任意文件夹，点击“生成元服务图标”即可打开元服务图标生成工具，如下图所示。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/sYa6YdPrSaiLOnEkq33ErA/zh-cn_image_0000002825519499.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=53AA8A50D29DF5F0C029922E03F2E003301C9DFDD5373721D417B2FFA8BE9216)
2. 打开元服务图标生成工具之后，按照提示，点击选择一张图片。图片具体格式参考：[元服务图标设计规范](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/ux-guidelines-overview-0000001900384976)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/VnJGH4UwQkuk4iWpX1lbUA/zh-cn_image_0000002797159500.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=F48F9374A60DDE4BAA50A096AC0DB026ADC7FA930280BB3D87DEF1DB2A5AC9AC)
3. 选择外圈颜色，点击按钮即可生成元服务图标。

**SDK**

为了满足服务商使用场景，ASCF提供了SDK版本，帮助服务商集成元服务图标生成能力。

1. 在前端项目中安装SDK。
  ```
  npm install @atomicservice/as-icon-generator
  ```
2. 使用SDK。
  ```
  import { AsIconGenerator } from '@atomicservice/as-icon-generator';
  // 注意：srcImg既可以是url也可以为image对象
  const img = new Image();
  img.src = 'src/assets/test.jpg';
  const asIconGenerator = new AsIconGenerator({ srcImg: img });
  // 获取颜色
  const colors = await asIconGenerator.getColors();
  // 注意：需要界面中展示出来所有可选的颜色，方便用户能够根据颜色来选择合适的颜色
  asIconGenerator.setColor(colors[0]);
  // 生成图片， agc: true 表示同时生成agc中使用的图标
  const result = await asIconGenerator.generate({ agc: true });
  // result.outputImage
  // result.agcImage
  ```

如果选择的图片存在跨域的问题，由源图片的服务器配置支持跨域。

#### 开发者主页

开发者主页在ASCF项目中的默认效果如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/OrEhrvPQSgK6tCYvcTopUQ/zh-cn_image_0000002796999560.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=54AD4F18A6A504673074D80622A8DBD92EFDD876986DC20E33779C341ECF2655)

当未打开ASCF项目时，点击元服务图标，如下图所示。点击图标可以新建、导入ASCF项目或者将小程序项目转换为ASCF项目。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/1zkF1F_vRFWIYHurZETwYg/zh-cn_image_0000002825599467.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0827475C8C19C8F6EF7C3E1921B2781B53DA7DBA2CCE2159821938D6E59C741)

**元服务基础信息**

元服务基础信息模块有：元服务图标、AppName、AppID、签名配置、运行时版本五个部分。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/fj5v26vWTxeq_yEtcvYrYg/zh-cn_image_0000002825519501.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=FCDB81C8F724ED91E83676671E6D3DF96FE59ACF28F79E4D59B0671C3D61E4F8)

1. 元服务图标
  开发者主页左上角图标即为当前元服务项目的图标，点击开发者主页左上角的图标，即可打开[元服务图标生成工具](#元服务图标生成工具)。点击元服务图标生成工具界面以外的地方或者点击工具界面下方的“关闭”按钮，可以关闭该工具。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/tp-yt19oQgamC0IyhSGi2w/zh-cn_image_0000002797159502.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=64305DA0FCD8F79A68DBF744E36E7A64682AC756504A163312AA2540D4B225BA)
2. 元服务名称
  AppName即为当前元服务项目的名称，点击“编辑名称”按钮，在弹出的对话框中可以修改元服务名称，之后点击保存即可修改元服务名称。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/ZAqvmUCORUCg3ejaFm0gEQ/zh-cn_image_0000002796999562.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F139BDB59E1FD7A218AE28043084D6BCBA2886C55A15CBECCC423440B847685)
3. AppID
  当前元服务项目的AppID。
4. 元服务签名配置
  显示当前元服务项目是否配置debug或者release签名。
  根据元服务项目根路径下的build-profile.json5的signingConfigs字段来显示签名是否配置，不支持开发者自定义的targets签名配置。
  点击“参考”，即可打开签名配置参考文档。点击“配置”，会打开build-profile.json5文件，开发者修改signingConfigs字段保存之后，开发者主页会自动刷新签名配置状态。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/XAvDvVpXSHKEe8K7kWAzbA/zh-cn_image_0000002825599469.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4A0ED558DBFABACACA40C5340B411CC801FBC36A52BE01D8F3895FF950CDCC3)
5. 运行时版本
  显示当前项目运行时版本。

**快捷操作**

1. 权限配置
  点击“权限配置”，即可打开权限配置窗口。
  修改、申请权限弹窗中的申请原因和调用时机都不是必填项，具体使用参考：[声明权限-申请应用权限-应用权限管控-程序访问控制-安全-系统 - 华为HarmonyOS开发者](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/declare-permissions)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/4-fjSHmXQImtlf7HunrNVQ/zh-cn_image_0000002825519503.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=8842DACB8D4666D8296F5F092379C692CAB0417A26563DB4BC00F04C15514992)
  勾选下方“未获取权限”列表中的权限，然后点击“申请权限”按钮，在弹出的界面中输入申请原因和调用时机，点击“保存”按钮后即可添加权限申请配置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/lIQqw_LXRoGDYcW7hOL_Zw/zh-cn_image_0000002797159504.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=E66E6B71CAF1D1DC1BCEC41B423DFE848FE8A7C899E179AE1A16C9BC2E3D251A)
  勾选上方“已获取权限”列表中的权限，然后点击“修改权限”按钮，在弹出的界面中修改申请原因和调用时机，点击“保存”按钮后即可修改权限申请配置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/XHpQ7zIHQYKuJK1xM3HTAw/zh-cn_image_0000002796999564.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E35073901A1ACFB2CF34EF8B02869AEE8F35F7DB90A1FC5CBFC35DCCBC611E9)
  在勾选权限之后，点击“删除权限”，可以删除不要的权限配置信息
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/qT2ipB2JQSebC3LSkLDehQ/zh-cn_image_0000002825599471.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=B6D12CFF9C8C142D42C753E18503184C67050F9E04B1D19DCC8D7886CA7BCED5)
2. 分析包大小
  使用分析包大小功能之前，请确保项目是可以正常编译的。
  点击“分析包大小”按钮，即可开始对当前项目的包进行多种维度的分析。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/Fo5mC8gBSSeVJQu6Ps9WHg/zh-cn_image_0000002825519505.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=821D6D9F7722CA98C375CC60B76622BFEDEC265093AB394B887AA755CB4099D6)
  点击“关闭服务”，即可关闭包大小分析。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/tQ9OHTuvTS6Nj6uPsw8iMQ/zh-cn_image_0000002797159506.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=56C64074E1529E5975E54FD24172492E185F37D9E80406E5853035F5F1F66F4E)

**基础配置**

1. 元服务域名管理
  点击“编辑域名”按钮，会在浏览器跳转打开华为开发者官网[配置服务器域名](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/agc-help-harmonyos-server-domain)指南页面，方便查看配置指南文档。
2. 开发能力
  点击“前往配置”按钮，会在浏览器跳转打开华为开发者官网[为HarmonyOS应用开启华为开放能力](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506#section1817619495251)指南页面，方便查看配置指南文档。

**资源中心**

点击“开发者文档”、“接口文档”、“服务商文档”、“鸿蒙小助手”、“元服务社区”这几个按钮，将在浏览器打开华为开发者官网相应的指导文档，方便查看相应的指导文档。

#### VSCode顶部搜索框命令

如图所示，可以执行ASCF相关的命令。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/COlo5EvNR9izTN7WkM7mRg/zh-cn_image_0000002796999566.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE928827E5A2042456EC3D02744B2F2DD50A0166F86049820FFC09F1A18496D7)

#### 插件内置命令

| ID | 标题 | 描述 |
| --- | --- | --- |
| ascf-plugin.addProject | Create ASCF Project | 创建ASCF项目 |
| ascf-plugin.ascfBuild | Build ASCF | 构建ASCF |
| ascf-plugin.ascfBuild.clean | Clean | 清除 |
| ascf-plugin.ascfBuild.install | Install dependencies | 安装依赖 |
| ascf-plugin.ascfBuild.stop | Stop build ASCF | 停止构建 |
| ascf-plugin.ascfBuild.sync | Sync | 同步 |
| ascf-plugin.ascfBuildAndDebug | Build and debug ASCF | 构建并调试ASCF |
| ascf-plugin.ascfBuildAndDebug.stop | Stop build ASCF | 停止构建 |
| ascf-plugin.ascfBuildApp | Build ASCF App | 构建ASCF App |
| ascf-plugin.ascfDebugger.start | Start Debugger | 启动调试 |
| ascf-plugin.ascfDebugger.stop | Stop Debugger | 关闭调试 |
| ascf-plugin.chooseDevice | Choose device | 选择设备 |
| ascf-plugin.createAscfComponent | New ASCF Component | 创建ASCF组件 |
| ascf-plugin.createAscfPage | New ASCF Page | 创建ASCF页面 |
| ascf-plugin.createServiceWidget | New ASCF Service Widget | 创建ASCF服务卡片 |
| ascf-plugin.deleteRecentProject | Remove recent ASCF project | 移除最近的ASCF项目 |
| ascf-plugin.hilog | Hilog | Hilog |
| ascf-plugin.hilog.stop | Stop Hilog | 停止Hilog |
| ascf-plugin.importProject | Import miniprogram | 转换小程序资源 |
| ascf-plugin.initTypings | Init typings | 初始化typings |
| ascf-plugin.openProject | Open ASCF project | 导入ASCF项目 |
| ascf-plugin.openSelectProject | Open ASCF project | 导入ASCF项目 |
| ascf-plugin.showConvertReport | Show convert report | 显示转换报告 |
| ascf-plugin.startAbility | Start ability | 启动 |
| ascf-plugin.startScreenCast | Start ScreenCast | 启动投屏 |

#### 插件配置

ASCF助手插件支持设置运行配置，可通过VSCode左下角齿轮按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/h3Ava_JxTkW1t4P97NLghA/zh-cn_image_0000002825599473.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B5BB06D91CD94AF4BBBAEA3B8F8F0539D412ECC481D46E0D15603D7B39A1516)打开“管理”菜单 -> 选择“设置” -> 在搜索设置中输入ascf-plugin，可设置ASCF助手插件的行为。

| ID | 描述 | 默认值 |
| --- | --- | --- |
| ascf-plugin.devecoSdkHome | DEVECO SDK位置 | “” |
| ascf-plugin.forceNewWindow | 以新窗口打开新建项目 | false |
| ascf-plugin.hilogDomains | Hilog关键字 | "0x006F" |

如何配置插件请参考：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/_t9RHK1vSF6NFW52IjsrzA/zh-cn_image_0000002825519507.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=8249CEDA4ED0282E4D297EA7E95D5AE4826F762F6A4EA89130DD26A732685754)
