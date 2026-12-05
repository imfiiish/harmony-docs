---
title: "应用图标配置与开发"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-feature-dev/bpta-app-icon-configuration
fileName: bpta-app-icon-configuration
lang: cn
section: "最佳实践 > 功能开发 > 应用框架 > 程序包结构"
updated: "2026-11-30 07:57:45"
---
# 应用图标配置与开发

#### 概述

应用图标是由图形、文字和色彩组合而成的视觉符号，用于标识应用程序的特征，可在设备桌面、应用列表、应用商店等界面呈现，帮助用户快速识别、区分并启动对应的应用。

根据组成结构的不同，应用图标可分为单层图标和分层图标。

- 单层图标：支持解码为PixelMap的图片。
- 分层图标：由前景图和背景图组成的JSON格式图标资源。
  - 前景图：通常是应用图标的主体部分，例如应用的主要图形、Logo或文字，需为透明的PNG格式。
  - 背景图：用于与前景图叠加形成完整的应用图标，需为纯色，不能含有透明像素。

本文旨在帮助开发者了解应用图标的配置与常见开发场景，主要内容包括：

- 使用DevEco Studio生成图标：使用DevEco Studio将分层图标生成为单层图标，或者将单层图标生成为元服务图标。
- 配置不同场景下的图标：介绍应用图标与启动页图标的使用场景及配置方法。
- 开发场景：应用图标主要开发场景有动态切换应用图标与应用内展示应用图标。
- 上架HarmonyOS开发者中心时的图标规范：介绍应用上架时软件包中应用图标应满足的标准，以及上传至HarmonyOS开发者中心平台的应用图标需遵循的规范，旨在帮助开发者了解相关要求，缩短应用审核与上架时间。

在开始阅读之前，建议开发者先了解[应用图标](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/application-icon-0000001953444009)和[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)。

在应用图标设计阶段，建议开发者依据[通用应用UX体验标准](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/ux-guidelines-general-0000001760708152)与[上架HarmonyOS开发者中心时的图标规范](#section1470095312575)，准备相应格式的图标资源。

#### 使用DevEco Studio生成图标

#### 生成单层图标

若开发者需将分层图标生成为单层图标，可使用DevEco Studio的Image Asset功能，具体操作可参考[生成单层图标](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-apply-generated-icon)。

发布应用时，phone-xxxldpi/media（设备类型为phone时生成）目录下的icon.png（216*216px）图片可用于在HarmonyOS开发者中心上传应用图标。

#### 生成元服务图标

当创建的工程为元服务时，可使用元服务图标生成能力，具体操作可参考[生成元服务图标](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/atomic-service-icon-generation)。

#### 配置不同场景下的图标

#### 配置应用图标

应用图标通常在下列场景中使用：

- 在设备桌面展示当前应用。
- 在设置应用的应用列表中展示当前应用。
- 在通知栏中展示发出消息通知的应用。

效果图如下：

| 设备桌面 | 应用列表 | 通知栏 |
| --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/Q8v4IBDiRiKXrA-lDA0OjQ/zh-cn_image_0000002516546238.png?HW-CC-KV=V1&HW-CC-Date=20261205T121458Z&HW-CC-Expire=31536000000&HW-CC-Sign=7FA8288AEFF8424608F0507979DCED9DB5EA85157F99960FC4BF0D30319AB3B6) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/jy7NZSHDQ3SaiRfo3JmCQw/zh-cn_image_0000002516386330.png?HW-CC-KV=V1&HW-CC-Date=20261205T121458Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D1A77BE48CE000412A93CF4524A78D92B0796E47FAAD037A12BCFD0DEDA8845) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/5yb66C_sQum6aQdrvT4baA/zh-cn_image_0000002548106139.png?HW-CC-KV=V1&HW-CC-Date=20261205T121458Z&HW-CC-Expire=31536000000&HW-CC-Sign=7CBBCBE56794AC532DBB19DAC539D1BE52C7A9D0D6D8B955BBA2DEEACCC50A2D) |

应用图标可通过单层图标或分层图标两种方式进行配置，具体操作可参考[配置单层图标和应用名称](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/layered-image#配置单层图标和应用名称)与[配置分层图标和应用名称](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/layered-image#配置分层图标和应用名称)。

轻量级智能穿戴应用在entry/src/main/config.json文件的abilities标签下配置icon和label字段。相关要求请查看[上架HarmonyOS开发者中心时的图标规范](#section1470095312575)。

#### 配置启动页图标

启动页是在应用进程没有运行或应用内容没有加载完成前展示的页面，承载了应用展示品牌特性的功能。启动页主要用于以下场景：

- 应用在没有后台进程的情况下启动，会先展示启动页。
- 应用仍处于启动页阶段时退出到后台，多任务中会展示该应用的启动页。
- 应用主动销毁且系统未生成快照时，会在退出动效展示启动页。例如：使用ApplicationContext.killAllProcesses()接口终止应用的所有进程。

| 应用冷启动 | 启动页阶段退出到后台 | 应用主动销毁 |
| --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/YeX3_1TWSo6C6mbXF-E4gg/zh-cn_image_0000002548066133.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121458Z&HW-CC-Expire=31536000000&HW-CC-Sign=51C5CBA5DC2520C60514C24A4E7B883C46F5646B2576CF1371712036E52C68C7) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/eFFhZ99DSVm9vIWzrgsRTw/zh-cn_image_0000002516546240.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121458Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A1682C53532D15331433BECF8F4816449D5BDFD80922EC356E27273E0F7C06D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/5QsLiHLgQrawwn548qzivw/zh-cn_image_0000002516386332.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121458Z&HW-CC-Expire=31536000000&HW-CC-Sign=742D742F4FB7A2D79A75C8D496AA421D5DCCF97C1470A0A1E8C9C360E2DDF5DF) |

开发者可通过配置简单启动页和配置增强启动页两种方式配置启动页图标。

- 配置简单启动页
  在module.json5文件的[abilities标签](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file#abilities标签)下配置startWindowIcon（启动页图标）和startWindowBackground（启动页背景颜色）字段。[生成单层图标](#section1982161535013)时，会生成icon.png和icon_startwindow.png图标，其中icon_startwindow.png图标可用于配置startWindowIcon字段，startWindowBackground字段的值建议在resources/base/element目录下的color.json文件中配置。
  ```
  "startWindowIcon": "$media:icon_startwindow",
  "startWindowBackground": "$color:start_window_background",
  ```
- 配置增强启动页
  从API version 19开始，支持使用startWindow字段配置增强启动页。步骤如下：
  1. 在resources/base/media目录下添加以下文件：
    1. icon_startwindow.png：增强启动页的图标资源文件。
    2. illustration.png：增强启动页的插画资源文件，startWindowAppIcon字段与startWindowIllustration字段同时配置时，仅展示图标资源。
    3. brand.png：增强启动页的品牌标识资源文件。
    4. bgImage.png：增强启动页的背景图片资源文件。
  2. 在resources/base/profile目录下创建start_window.json文件。
    ```
    {
      "startWindowType": "REQUIRED_SHOW",
      "startWindowColorModeType": "FOLLOW_SYSTEM",
      "startWindowAppIcon": "$media:icon_startwindow",
      "startWindowIllustration": "$media:illustration",
      "startWindowBrandingImage": "$media:brand",
      "startWindowBackgroundColor": "$color:start_window_background",
      "startWindowBackgroundImage": "$media:bgImage",
      "startWindowBackgroundImageFit": "Contain"
    }
    ```
  3. 在module.json5文件的abilities标签下配置startWindow字段。
    ```
    "startWindow": "$profile:start_window",
    ```
  若开发者需要了解相关字段配置要求和增强启动页示意图，请查看[配置增强启动页](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/launch-page-config#配置增强启动页)。

#### 开发场景

#### 动态切换应用图标

通过图标管理服务，开发者可以在不升级应用版本的情况下动态切换应用图标。例如在元宵节、中秋节等节日时加入对应节日元素。开发步骤可分为两步：

- 在HarmonyOS开发者中心动态管理应用图标
  1. 使用图标管理服务前，请向运营人员发送邮件申请开通服务。
  2. 登录HarmonyOS开发者中心，点击“APP与元服务”查看已上架应用列表，在应用列表选择已开通图标管理服务的应用进入应用信息页面，选择“分发>服务>图标管理”进入图标管理页面。
  3. 在图标管理页面可进行创建图标、编辑和更新图标和删除图标。
- 使用AppGallery Kit实现应用图标动态切换
  1. 调用appInfoManager.queryDynamicIcons()接口查询动态图标信息。
  2. 调用appInfoManager.selectDynamicIcon()接口通过图标ID切换动态图标。
  3. 调用appInfoManager.disableDynamicIcon()接口恢复默认图标。
  详细开发步骤可参考[实现应用图标动态切换](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/appgallery-appinfo-use)。

#### 应用内展示应用图标

UI Design Kit提供了应用图标处理能力，支持单层图标和分层图标，开发者可使用[hdsDrawable](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ui-design-hdsdrawable)模块处理应用图标并获取处理后的图标数据对象。以下是一些典型的应用场景：

- 在应用列表中展示应用图标。例如：设置应用的应用列表。
- 在应用详情页展示应用图标。例如：应用版本信息页面。

下面以在应用列表中展示应用图标为例介绍应用内展示应用图标的开发步骤。

- 展示分层图标
  1. 在entry/src/main/resources/base/media目录下添加前景图和背景图（icon_foreground.png和icon__background.png），并在该目录下配置分层图标资源文件（如drawable.json）。
    ```
    {
      "layered-image":
      {
        "background" : "$media:icon_background",
        "foreground" : "$media:icon_foreground"
      }
    }
    ```
  2. 通过getDrawableDescriptor()接口获取原始分层图标信息，并调用hdsDrawable.getHdsLayeredIcon()接口、hdsDrawable.getHdsLayeredIconAsync()接口或hdsDrawable.getHdsLayeredIcons()接口获取处理后的PixelMap对象。
  3. 使用List组件和Image组件展示带图标的应用列表。
  示例代码可参考[（推荐）分层图标处理](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ui-design-layered-process)。
- 展示单层图标
  1. 在entry/src/main/resources/base/media目录下配置单层图标资源文件（如normal_icon.png）。
  2. 通过getDrawableDescriptor()接口获取原始单层图标信息，并调用hdsDrawable.getHdsIcon()接口、hdsDrawable.getHdsIconAsync()接口或hdsDrawable.getHdsIcons()接口获取处理后的PixelMap对象。
  3. 使用List组件和Image组件展示带图标的应用列表。
  示例代码可参考[单层图标处理](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ui-design-normal-process)。

#### 上架HarmonyOS开发者中心时的图标规范

在HarmonyOS开发者中心上架应用或元服务时需要上传软件包和应用图标。请开发者在软件包中正确预置图标资源，确保图标符合UX体验标准和审核标准。

- 软件包中图标规范
  - 应用图标资源使用PNG格式，不同设备上的应用图标资源应满足多平台图标资源规格。
  - 应用图标资源不允许自行裁剪圆角，不允许在资源内添加内间距。
  - 应用图标显示正常，无明显的模糊、拉伸、压缩、锯齿等情况。
  - 轻量级智能穿戴应用开发时需要配置的应用图标与智能穿戴应用不同，如下表：
    | 文件名 | 资源分层 | 资源形状 | 资源尺寸 | 典型使用场景 |
    | --- | --- | --- | --- | --- |
    | icon.png | 单层 | 圆形 | 104*104px | Launcher |
    | icon_small.png | 单层 | 圆形 | 92*92px | 权限管理 |
- HarmonyOS开发者中心平台规范
  - 上传至HarmonyOS开发者中心的应用图标资源需满足素材规范。
  - 上传的应用图标必须与软件包中的应用图标一致。
  - 应用图标应符合实际功能、用途，不能包含误导性、不相关、不恰当的信息。详细介绍请查看应用信息。

#### 常见问题

#### 验证应用图标是否符合规范的方法

开发者可使用以下三种方法验证应用图标是否符合规范：

- 使用DevEco Testing进行UX测试。
- 使用DevEco Testing的上架预检服务。
- 使用HarmonyOS开发者中心平台的云测试服务进行UX测试。

#### 在app.json5文件或module.json5文件中配置图标后不生效

**问题现象**

1. 在entry/src/main/resources/base/media目录下预置应用图标资源，并完成前景图与背景图配置，但应用实际显示的图标与module.json5文件中配置的图标资源不一致。
2. 在app.json5文件中配置了应用图标资源，但实际显示的是module.json5文件中配置的应用图标。

**可能原因**

1. 当module.json5文件中未配置UIAbility或skills标签下的entities未配置“entity.system.home”或actions未配置“ohos.want.action.home”时，app.json5文件中配置的应用图标生效。
2. 当AppScope/resources目录与entry/src/main/resources目录存在同名文件时，在编译构建过程中，entry/src/main/resources目录下的同名资源文件会被AppScope/resources目录下的资源覆盖。此时会显示module.json5文件中配置的被覆盖后的应用图标。
3. 当module.json5文件中正确配置UIAbility且模块中的图标资源文件与AppScope中的图标资源文件名称不同时，根据配置优先级和生成策略，将显示module.json5文件中配置的应用图标。

**解决方案**

1. 当需要显示app.json5文件中配置的应用图标时，若模块使用的API不依赖module.json5文件的icon和label字段，可以不配置module.json5文件中对应字段，或者模块中图标资源与AppScope中图标资源保持一致。
2. 当需要显示module.json5文件中配置的应用图标时，可以修改AppScope中的图标资源文件名称（如修改分层图标资源文件为app_layered_image.json，并修改前景图名称为app_foreground.png、背景图名称修改为app_background.png）。
  app.json5文件：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/c3ALfl9oSwybSg_4LV4P6Q/zh-cn_image_0000002548066135.png?HW-CC-KV=V1&HW-CC-Date=20261205T121458Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D7B5F0463D9836991B2AC918DED5ABC611DBA0DB92458B5B740B60C056732FB)
  module.json5文件的abilities标签：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/7Jouv-7MRESrfnidRJjtaw/zh-cn_image_0000002516546242.png?HW-CC-KV=V1&HW-CC-Date=20261205T121458Z&HW-CC-Expire=31536000000&HW-CC-Sign=25A944D63CFF5520E3F1B54A1D8C003A13EB22D84D2432EE9C340B280EC61123)
