---
title: "使用HarmonyOS开发助手开发"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/harmony_bot_ascf_docs
fileName: harmony_bot_ascf_docs
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ASCF框架开发元服务 > 获取ASCF开发工具"
updated: "2026-11-27 07:14:30"
---
# 使用HarmonyOS开发助手开发

HarmonyOS开发助手是一款专为HarmonyOS应用和元服务开发者设计的AI插件，支持在VS Code上安装使用。它以自然语言对话为核心交互方式，提供一站式开发元服务功能。

HarmonyOS开发助手还支持更多功能，可通过[HarmonyOS开发助手主要功能](https://developer.huawei.com/consumer/cn/doc/start/hosdevassistant-intro-0000002588328126)了解。

#### 环境要求

为保证功能正常运行，请确保您的电脑配置满足如下要求：

- 操作系统：支持 Windows、macOS 12+（Intel / Apple Silicon）。
- VS Code：最低版本VS Code 1.85.0，推荐版本VS Code 1.90+（建议使用近半年内的稳定版）。
  支持VS Code及其衍生IDE（Cursor、码道、TRAE CN、CodeBuddy等）在“IDE模式”安装使用HarmonyOS开发助手。
- Node.js：最低版本Node.js 18.x，推荐版本Node.js 20.x LTS。
- DevEco Studio：需安装最新版[DevEco Studio](https://developer.huawei.com/consumer/cn/download/)。

#### 安装使用

1. 打开VS Code，点击左侧活动栏的扩展面板按钮。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/M-Wox90bS1WtTvv5y5ZIiw/zh-cn_image_0000002797159508.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=D413C0F18ECBB70BE3C311E3BDC87191EC3EE41433F62E97CB138103B48CCC00)
2. 在顶部搜索框中输入关键词“HarmonyOS Dev Assistant”，找到插件“HarmonyOS Dev Assistant for VS Code”，点击“安装”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/2fIB7M-KTzmdjm1a1ia4CQ/zh-cn_image_0000002796999568.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=16E5CC69745ED0CCD4537714AD9AE6E11A0DD5F1E475AB17BE8B1D394A799609)
3. 点击“信任发布者和安装”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/kYDRXL2NTFmDFk79cM2WuQ/zh-cn_image_0000002825599475.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F375D73D7EDA9F7D6441E916B4CDF89F8D5E861DCB0F8DB7132ADDD71FA8AAA)
4. 等待插件安装，完成后左侧活动栏将展示插件图标。![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/AGDnp2BARBy1afv3qG7bLA/zh-cn_image_0000002825519509.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF29F4A9DFE81DD5CFC72ECD6B9F3660BAEC806920E8E6ABE4CC7ECE7FE2D4AD)，点击图标，打开HarmonyOS开发助手登录界面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/1dznMeWhTo2e0-O2bdYg2Q/zh-cn_image_0000002797159510.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=CBF899F6A4903B16B4BEF4D76B52EE4D35AEF9AB9815A07BA0EEE3817B70DCFE)

#### 登录插件

使用HarmonyOS开发助手，需要使用[已实名认证](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-verification-introduction-0000002752607793)的华为开发者账号登录。

1. 点击插件主界面“华为账号登录”按钮。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/2kFLbaI2TByBzyD_IXa6pQ/zh-cn_image_0000002796999570.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=889328B2E947A8351F7F129878C93654BE757EC8EA19CA4929647EF883C838AA)
2. 在弹出的账号登录页面，输入已实名认证的华为开发者账号信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/LDiTwFSuQ16LJvr_ZzBiLg/zh-cn_image_0000002825599477.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=584A1A782DB9429C90D13F36AC5C7F1DAB714AFDC514F9C9E2A1C19F000868B2)
3. 返回编辑器，此时若当前账号团队尚未签署插件相关隐私声明与使用条款，点击蓝色链接阅读协议内容后点击“同意”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/-RKIiRP4THGPPoGiMUxCZw/zh-cn_image_0000002825519511.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=C5CCE8B5442CE92EC75CB6928F5969552F272FD77D092FBECD8CFD4EA0999E2E)
4. 进入主界面，接下来您需要先[对插件进行必要配置](#配置插件)，方可正式使用插件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/FlkdofBOQQCzC7R0UPbfjg/zh-cn_image_0000002797159512.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=26C0155BF20FDA4A6635DA854B17C18330F87C7008C0F6F7A82A20CAE8B446FE)

#### 配置插件

在正式使用插件前，您需要先配置AI模型与DevEco Studio安装路径。

#### 配置模型

1. 首次登录插件，界面会提示您当前未配置模型，点击“去配置”链接，前往模型配置界面。
  后续如需修改模型配置，可点击插件右上角设置按钮进入模型配置界面操作。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/8XButLbeR2iNaqs4SDaomw/zh-cn_image_0000002796999572.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C8AD97EFC2A8980A608BF000278F5CD9A47D207D5F61DDA12036004892BC068)
2. 进入模型配置界面。通常您可以通过供应商添加常见的模型，如您需使用的模型不在供应商列表内，可通过URL添加。
  - 方式一：通过供应商添加
    1. 在“通过供应商添加”页签，点击“添加模型”。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/NXiGunlQQ5KKhN8ACtcIqw/zh-cn_image_0000002825599479.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0ED168832781751FD9BF58890AB4D1CB43FC7D6422B5A4D1D563A1E80AE9D34)
    2. 选择供应商，并输入对应的API Key，点击“保存”。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/lSlt407tSTOBjGm_py6uTg/zh-cn_image_0000002825519513.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=D22AADAAAE71711FE463BD252AFC34703191C3CE70EC7180FA93DEF36E527D4C)
  - 方式二：通过URL添加
    1. 在“通过URL添加”页签，点击“添加模型”。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/sx_cNxWMS7iBQgSBCmYamQ/zh-cn_image_0000002797159514.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=0AA51A1E0126227382A89D0CC6C4AF8D8036C716B4610720CF3DC08A71DC75C7)
    2. 配置模型的名称、协议、URL、API Key和模型，点击“保存”。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/0PVbfU1kTnWNnxCXvOZRIg/zh-cn_image_0000002796999574.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=65F607CE49C812E1F5582B6CE69C2C4041DCD434FF2095DF8B7AF14BF198F5D1)
  多设备适配的多模交互验证功能可执行UI效果比对验证，显著提升适配效果，强烈建议您使用此功能。此功能要求配置多模态大模型（如Kimi-K3、MiniMax-M3）。

#### 配置DevEco Studio安装路径

1. 点击插件右上角设置按钮。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/6O5rGck3QwuJUdUTCXn8HQ/zh-cn_image_0000002825599481.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=ABBFE620E3C1E5E896B2267983D7A5F1EC03C1B76942EDC91E12B5CAAD24F6E8)
2. 在“基础配置 > 安装路径”栏，设置本地DevEco Studio的安装路径。
  Mac上可以手动复制DevEco Studio安装路径保存：打开Finder进入Applications应用列表，找到DevEco Studio图标，右键选择Show Package Contents，进入应用内部目录。选中Contents文件夹，按住option键并右键选择Copy Contents as Pathname，即可获取到DevEco Studio安装路径。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/lWKaBKcFQZKngWZ9oXRy1g/zh-cn_image_0000002825519515.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE85D244D691CB14C440816D7F2AD9C5D6261FE010A32FDC0857AFA233DC2FD7)

#### 转换小程序项目为ASCF项目

#### 前提条件

- 已[登录插件](#登录插件)。
- 已[完成插件的配置](#配置插件)。
- 如果需要运行到模拟器上，确保DevEco Studio已安装所需要版本的模拟器。

#### 转换元服务

1. 在VS Code中打开待转换的工程的上一级目录。
  例如，待转换工程为“xiaochengxu”，则打开其上级目录“project”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/AMN1vBuYQGOQ_yNAhEBHvw/zh-cn_image_0000002797159516.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E3AA0309414DF90615DA7C6D2765FB4B1ED6BDEBD2D133265D5A6F20495CA27)
2. 进入插件界面，在左下角切换模式为“元服务转换”，在对话框中输入类似下述提示词：当前是一个XXX小程序，帮我转换为ASCF元服务工程。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/OwOcxbk0RN6vbQ57QBUSnA/zh-cn_image_0000002796999576.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=63A8A8E9B4663B6CB09E909A83A0E42321526645E614413643F03944EC0A3A47)
3. 等待“待办清单”中各任务的执行完成。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/QXUwY_BIRcSgl_LE4UNk3Q/zh-cn_image_0000002825599483.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=C548C660322C8C632E0A66AE816AE1246AB1FD19B4F0C50879DF56F78CE84BC3)
4. 进入资源管理器界面，查看转换生成的元服务。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/EK8QonwhSWuaesL7KpkgKw/zh-cn_image_0000002825519517.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A59864106F07F499F39C58F3BA9C7C423C315CCD35E53588AC7BACBCD03B045)

#### 关联元服务

将生成的元服务工程与HarmonyOS 开发者中心上的元服务关联，支持通过对话关联已有的元服务，或通过工具面板关联元服务/新建一个元服务进行关联。

#### 会话中关联元服务并配置签名

元服务构建编译过程中，插件会自动引导您进行签名配置。

1. 如当前元服务工程尚未与HarmonyOS 开发者中心上的元服务关联，则对话框会先弹出关联元服务卡片。
  - 如HarmonyOS 开发者中心已存在待关联的元服务，选择元服务所属的团队以及元服务名称，点击“提交”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/uSAv5bRQTRaKCez6oFZFig/zh-cn_image_0000002797159518.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=1AFE23CBE367B78E5228484520ED4F8E8984163EAFD293F412E242C12DE7EDF2)
  - 如需新建一个元服务进行关联，点击“新建应用”页签，选择团队、应用类型、应用名称和分类、项目，点击“提交”，新建应用成功且自动与当前元服务工程关联。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/yHZ5rAibRj-duZYjFc9hGw/zh-cn_image_0000002796999578.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE4E8B2EB0D280BE46A20C72434AF1DC7337D3DD32139340744C7D9D3BC91279)
2. 元服务关联成功后，插件会与您确认配置的签名类型（调试签名/发布签名）。
  - 如后续需将元服务推送至真机运行调试，建议选择“调试签名”，插件将为元服务配置调试签名。
    PC必须连接真机后才可配置调试签名。
  - 如后续计划直接打包元服务进行发布上架，建议选择“发布签名”，插件将为元服务配置发布签名。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/Yf5pr9pZT3mll-OuBajk-w/zh-cn_image_0000002825599485.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=BADF98BBB4400A450B79A8DA41E52B39632118FD69A552D67C04163C452B1521)

#### 关联已有的元服务

1. 点击插件右上角设置按钮。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/DG0fcOCfQzCms4f8Q76UfQ/zh-cn_image_0000002825519519.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=12425D037C344618D154B42A2DDEBBCFD4D331DB4EFEA5FCF1B9D85F9AC10E4D)
2. 在“关联应用”页签，点击“关联应用”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/QYUEAyCLRMuiBQ6MnkE3pg/zh-cn_image_0000002797159520.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=B90F44A447894707B3F4FB6EA7715796970C700220D52DC9E4DD9E33D9D74C0D)
3. 选择HarmonyOS 开发者中心上元服务所属的团队以及元服务名称，点击“关联”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/0QeZ-kH2TDy5SYEfJ0RnCg/zh-cn_image_0000002796999580.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1BA1975533F7424CBDA1C8A1710160E2F61DDB2EDF366F70C5027A87EBC1ACA)
4. 应用成功关联后，“当前应用”区域将展示应用的详细信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/gQnXSsKQR0yjemqT3m67bA/zh-cn_image_0000002825599487.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=93B8A219B45CF46D1ED5135B36FCEA472B90D9EBED8DF471EFB78082AA28D4DB)

#### 关联新建的元服务

1. 点击插件右上角设置按钮。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/qE3NIE7sQwGhPLCkr4ePGw/zh-cn_image_0000002825519521.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=62F74248632746290CEAC00A9A93773307943246AD79B40AE3A4055ECCE22CF7)
2. 在“关联元服务”页签，点击“关联元服务”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/XyHJSEXISyWwnI2Ze7vEXQ/zh-cn_image_0000002797159522.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=6782C0DAC95344E11ADDCC046B4B0675B4C5031E18A8699C5C540965AAE281DF)
3. 点击“创建元服务”，浏览器将打开HarmonyOS 开发者中心控制台页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/KDw3yVp_QhulSFy3615hzA/zh-cn_image_0000002796999582.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=2698579722205B322931C0606651576C8796A86B5644ED4F13E1ABAE75EDFAB6)
4. 在“应用开发基础信息”页面，填写待创建的元服务名称，分类仅支持选择“应用”，完成后点击“下一步”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/ur5fRWeRTT65vTQJ9Ghvqw/zh-cn_image_0000002825599489.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD2E60C67215BB2B4F94EFF22E1606E4B25307906D62308394216BC153FF02E3)
5. 进入“所属项目信息”页面，为元服务选择所属的项目后，点击“下一步”。
  - 如需将元服务添加到已有项目，点击下拉框进行选择。
  - 如需将元服务添加到新项目，直接在框中填写新项目名称。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/xBCKsUFVQ-eRHunyYDplbw/zh-cn_image_0000002825519523.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=AFF34237D68999F7E540EB9D5DF1123008C939B0D15E82DCA918E74F33CB7ED2)
6. 进入“云开发数据处理位置”页面，设置或管理项目的数据处理位置。
  - 如项目尚未设置数据处理位置：
    - 点击“启用”。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/6HgRVuUdSKSb-280__h56Q/zh-cn_image_0000002797159524.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=CAE3A169268489749D6133F7C3EC23AD4F1AE3AD213B521FB4C0ED7B3E645ED9)
    - 在“启用”栏为您的项目勾选一个或多个数据处理位置，并在“设为默认”栏将其中一个设置为默认数据处理位置。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/O2cQ1QyfTLmm5cT_XXm8nw/zh-cn_image_0000002796999584.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=7129F91C391370104BE503DCFB4FC5008962603F7F910210F8F97B5207F84309)
  - 如项目已设置过数据处理位置，可点击“管理”启用新的数据处理位置、取消已启用的数据处理位置，或修改默认数据处理位置。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/TEmif8PQSuq-Lpy1CaWVHA/zh-cn_image_0000002825599491.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=8867B39490BA66131962A2552546F6FAF82D6E4A5B086C7354850B9A8443E864)
7. 点击“确认”，元服务创建完成。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/MsOt58UCST6yRISbDpy8FA/zh-cn_image_0000002825519525.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=F54B743E3D191C2A756DB1ABB7074DD14B4BEF449433239D782DBDB7CABD9B98)
8. 返回HarmonyOS开发助手界面，点击“关联元服务”，选择正确的团队和刚刚创建的元服务，点击“关联”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/lyIOyZGcQqiM6KgwfX2XZA/zh-cn_image_0000002797159526.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D13B98CE03EECE607AA3BA0DE3ABBF393C95BB94AE655C3F06D2A7328192BE9)
9. 界面展示元服务的详细信息，表示元服务已成功关联。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/YIlk8_jSTwqyADrKo0GMtw/zh-cn_image_0000002796999586.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=694E68FDA143059DFAE783F59A92C94C9E9AF87D330301C962806935CECB0EAF)

#### 运行元服务

#### 在模拟器上运行元服务

1. 在插件对话框中输入类似下述提示词：将包推送到模拟器上运行调试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/37yOeW39RlWW5hcs5FW1xA/zh-cn_image_0000002825599493.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=39C2AB114EED0EF7395B9F7C832A2AA8307037DF42257955AB46579805C3DF76)
2. 插件将拉起DevEco Studio中的模拟器运行元服务。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/w3BGwVXARyihFuc4pP0PqQ/zh-cn_image_0000002825519527.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=685535150DAE9B6A529C739DDB23D10924750B3BC37CA2C5544ADA6A50400852)

#### 在真机上运行元服务

1. 确保真机已与PC连接，且真机上已安装ASCF引擎（在负一屏或华为应用市场搜索“元服务ASCF示例”，点击运行，系统会自动安装）。
2. 配置应用签名。
  - 打开插件配置界面，在“关联元服务”页签点击“添加签名”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/ZWKXGOvrSK-YI9ttgJWOCA/zh-cn_image_0000002797159528.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=EDDCD8BE5D071E5A9876D1B34B699EA2C9EF1197AB73A715BEFC1ED0B3A470B4)
  - 输入签名信息。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/t3Gs9Rt-SsyWyCvYIxL_cQ/zh-cn_image_0000002796999588.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=F85D86F6A7E4F8DDFC41018341273049CC555A9D2CE766C3E234B297488650E5)
    | 参数 | 说明 |
    | --- | --- |
    | 密钥名称 | 输入密钥名称。 |
    | 密钥密码 | 输入密钥密码，必须由大写字母（A-Z）、小写字母（a-z）、数字（0-9）和特殊符号（`~!@#$%^&*()_+\|[];:'",<.>/?）中的两种以上字符的组合，长度为8-32位。 |
    | 签名类型 | 选择调试签名。 |
    | 调试设备 | 选择已在HarmonyOS 开发者中心注册的设备。如需使用本地设备调试，可点击"使用本地设备"，当前连接的真机设备将被添加到调试设备列表。之后，您可以在列表中勾选该设备。 |
    | 证书名称 | 输入证书名称。 **说明：** 每个账号仅支持创建3个调试证书。 |
    | Provision名称 | 输入Provision名称。 |
    | 签名存储地址 | 选择签名存储地址，默认存储在当前工程的.cert文件夹下。 |

- 在对话框中输入类似下述提示词：已完成签名，帮我运行到真机上。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/7aVpm87ORTinDOCT5PHa9w/zh-cn_image_0000002825599495.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A6BA05B69AA813E78B54E0C9197DC6007CE536844301E3E2BDB1DDC3D5B79AB)

- 插件将元服务推送到连接的真机上运行。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/xd_9hR8kQ9eveyBBCXdkXw/zh-cn_image_0000002825519529.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CB51C135D805A7AB77D7C162AED2566FA3EC80BC259151E7DC4F54C70D84F45)

#### 上架自检

1. 为元服务配置发布签名。
  - 打开插件配置界面，在“关联元服务”页签点击“添加签名”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/wQRIZaYVRVuY0KgyKvbL1g/zh-cn_image_0000002797159530.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8B5E33DF523CCB09CBE9055FA58ED1CF17ACAF0B6B863E87BCABD24D72ECE48)
  - 输入签名信息。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/sv_XCBZ8SSi9QQkRYZwWLA/zh-cn_image_0000002796999590.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=16C9E7AA22C7D2761F8D6185AEBFECD08C2984D7EFC86C20198FAF13326D40A6)
    | 参数 | 说明 |
    | --- | --- |
    | 密钥密码 | 输入密钥密码，必须由大写字母（A-Z）、小写字母（a-z）、数字（0-9）和特殊符号（`~!@#$%^&*()_+\|[];:'",<.>/?）中的两种以上字符的组合，长度为8-32位。 |
    | 签名类型 | 选择发布签名。 |
    | 证书名称 | 输入证书名称。 **说明：** 每个账号仅支持创建3个发布证书。 |
    | Provision名称 | 输入Provision名称。 |
    | 签名存储地址 | 选择签名存储地址，默认存储在当前工程的.cert文件夹下。 |
2. 在插件对话框中输入类似下述提示词：帮我打包用于最终上架。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/c-75CdsURqiByynde02aGg/zh-cn_image_0000002825599497.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=380A6AC8B57F1B67DD6001F1099E3C34FA020655ECC8F2D8F91907DBA9AA2ECE)
3. 等待“待办清单”中各任务的执行完成。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/KdSA0vHsRZO6p43GE5PXag/zh-cn_image_0000002825519531.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=224C7E6DFED8E91EF4BF7A00053B1DD4BC16C5B5525DD56DB0645DE451D38F55)
4. 进入资源管理器界面，在“build > outputs > release”目录下获取带签名的元服务软件包。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/bYuXQmhyTzWG2K1iQkeYxA/zh-cn_image_0000002797159532.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=BBE16BB15C67FE4804D7E70344560E3AA25089EE482AB883F84708AEB3A6681C)
5. 打开插件配置界面，在“关联元服务”页签的“上架自检”区域，点击文件选择按钮。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/ZAsr7l3-RyS_UHvo2oNF0A/zh-cn_image_0000002796999592.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=3922B5E3C78A0750262A2B2C8B29D2C4F5E3AA6815A30A02BF2E9DCF4930D52E)
6. 选择刚刚编译生成的带签名的元服务软件包，点击“提交自检”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/CfYjkaIvSce4sdB-E_SAbw/zh-cn_image_0000002825599499.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=603C17589C9C5FFB38D8913C46492D26944F579E9FE636961925CC66284E258C)
7. 等待自检结果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/qOzH-PkYTaSXfetsiE0joA/zh-cn_image_0000002825519533.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=4288650259D7D8C1A86370EA6B655C71FAADF2E823D6DF78E1CC9807ADD5E24F)
8. 报告生成后，点击“报告”可查看详细信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/4BlsBl7hT5eGrjN8xxiHqw/zh-cn_image_0000002797159534.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5DD4311461652AE2DDF2C616487D9032F1EBCB07A91996A4BA8357D746A6604)
