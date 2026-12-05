---
title: "工具概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-codegenie
fileName: ide-codegenie
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 使用AI智能辅助编程（不推荐）"
updated: "2026-11-28 01:32:28"
---
# 工具概述

DevEco CodeGenie是DevEco Studio AI辅助编程工具，支持智能问答、代码生成、页面生成、万能卡片生成、单元测试用例生成、代码智能解读、编译报错智能分析、智慧调优、应用UI生成、意图装饰器生成、小艺智能体创建、自定义Agent等能力，帮助开发者更高效地开发应用。

#### 使用方式

在DevEco Studio右侧边栏点击**CodeGenie**，26.0.0 Beta1之前版本，可直接进入CodeGenie问答界面；从26.0.0 Beta1版本开始，进入CodeGenie后界面如下图显示，点击**View Installation Guide**可查看DevEco Code的具体操作指导，点击**Continue with CodeGenie**可进入CodeGenie问答界面。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/AT--c1m2TNSlcirFnTAXLA/zh-cn_image_0000002821743837.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=7765B09DEDF8AF26CA8D874455F678648663E78A9A91B223D70E75BDA7EB2335)

进入CodeGenie问答界面后，若未登录点击**Sign in**，跳转至华为账号登录页面。授权登录完成后返回DevEco Studio，提示登录成功后点击**Agree**，同意隐私安全政策及使用条款后开始体验。

若需使用最新版本的CodeGenie，可通过[下载中心](https://developer.huawei.com/consumer/cn/download/deveco-codegenie)获取并使用相关功能，具体请参考[插件获取及安装](#section18337533718)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/qjHAjmK7StqQFkxu9cDCLw/zh-cn_image_0000002792863936.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=93804C4D535C70FD698EA2EDEF95007D684D93BE7F5B9E22549D66617FB5382B)

- 若已经安装DevEco Code，打开CodeGenie后直接进入CodeGenie问答界面。
- 支持通过快捷键Alt/Option+U，进入或隐藏CodeGenie问答界面。

#### 插件获取及安装

若在历史版本的DevEco Studio中使用最新版本的CodeGenie，可通过[下载中心](https://developer.huawei.com/consumer/cn/download/deveco-codegenie)获取最新的CodeGenie插件版本，并根据下载中心页面**工具完整性**指导进行完整性校验。插件安装包的存放路径不能包含中文字符。

下载完成后，插件安装包**无需解压**，依照下方步骤进行安装：

1. 在DevEco Studio菜单栏，点击File > Settings（macOS为DevEco Studio > Preferences/Settings）> Plugins，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/mtcfSgi0SXuvR-AfediWdQ/zh-cn_image_0000002793023888.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=C69B36A93D861614AAE3042BA1FEA4D8EC3BEFC0C58E2105CF7CE21DC155784D) > Install Plugin from Disk…安装本地插件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/KAnZKeCmShiiarsze4CSbg/zh-cn_image_0000002821743835.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D262CDEDA7E66FFAE953BC11B2BB69316FFB78003EA0B3B3989F203C26C66E6)
2. 在弹出的文件选择窗口中，选择未解压的插件包的存放位置，点击OK确认安装插件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/9nTlLCerRaiLqpBrHNJ3og/zh-cn_image_0000002792863934.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=F52F60E1A150B967BCCE50D9F5F691B96E06A8123F54E7696F79C9A69D42FC93)
3. 点击Restart IDE，重新启动DevEco Studio。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/njphDNruSjGoeW-KtKt1HQ/zh-cn_image_0000002821823841.png?HW-CC-KV=V1&HW-CC-Date=20261205T121130Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C8339EB646FE4C1CC0975E34D7DB7CCC3CCEE2EB8D5371D9345DBD6AA741B1E)
4. 在DevEco Studio右侧边栏点击CodeGenie，完成登录并开始体验。

进入**File > Settings**（macOS为**DevEco Studio > Preferences/Settings**）**> CodeGenie****> General**页面，勾选**Auto Update**，可以自动升级插件配置。

若管理台配置的插件可以静默升级，且系统检测到插件需要更新时，插件会自动升级；不勾选时会有弹框提示用户手动升级。若管理台配置的插件不支持静默升级，均有弹框提示用户手动升级。
