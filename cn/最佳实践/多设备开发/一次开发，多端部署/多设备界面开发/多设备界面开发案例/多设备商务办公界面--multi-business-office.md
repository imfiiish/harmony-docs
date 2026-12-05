---
title: "多设备商务办公界面"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-business-office
fileName: multi-business-office
lang: cn
section: "最佳实践 > 多设备开发 > 一次开发，多端部署 > 多设备界面开发 > 多设备界面开发案例"
updated: "2026-11-30 07:59:55"
---
# 多设备商务办公界面

#### 概述

本文从目前流行的垂类市场中，选择商务办公类应用作为典型案例，详细介绍“一多”在实际开发中的应用。主要包含入口、备忘录、笔记汇总、笔记、日历等典型页面。

- 核心功能：
  侧边栏显隐：监听断点变化，设置[SideBarContainer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer)组件的SideBarContainerType属性或改变showSideBar属性参数，实现侧边栏根据不同断点显示隐藏及显示类型的变化。
  分栏布局：分栏布局通过[Navigation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation)实现，监听断点变化，根据不同断点或状态改变Navigation的mode属性，实现单双栏切换的效果。
  宫格卡片：用网格布局[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)组件，在不同断点下将父组件分为不同列数，来实现自适应布局的占比能力，可参考多设备长视频界面中[首页](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-video-app#section109591922155720)的推荐视频实现方案。

- 关键场景：
  入口-多实例：监听断点变化，设置[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件的listDirection属性。在断点为sm时，设置为Vertical纵向展示；其余断点为Horizontal横向展示。实现入口组件根据不同断点切换横向/纵向排列的效果。使用[startAbility()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startability)实现点击子组件时拉起新实例的效果。
  备忘录-侧边栏显隐：监听断点变化，设置SideBarContainer组件的SideBarContainerType属性或改变showSideBar属性参数，实现侧边栏根据不同断点显示隐藏及显示类型的变化。
  日历-navigation的单双栏变化：监听断点变化，根据不同断点或状态改变[Navigation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation)的mode属性，实现单双栏切换的效果。

下面的章节将分别从[UX设计](#section896911343456)、[架构设计](#section35961357151114)、[页面开发](#section183977201404)三个角度给出推荐的参考样例，介绍“一多”商务办公类应用在开发过程中的最佳实践。

阅读本文前，开发者需熟悉[ArkUI（方舟UI框架）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkui)和页面开发的“一多”能力（参考[一次开发，多端部署概览](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/bpta-multi-device-overview)）。下文将详细介绍它们在“一多”开发实践中如何使用。

#### UX设计

本示例中的商务办公应用包含入口、备忘录、笔记汇总、笔记、日历等页面。以平板端为例，应用的基本业务逻辑如下所示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/1sGSLL0OSfC_PRp0SECSTA/zh-cn_image_0000002229337365.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=3DBA471D14BBD804C947054F53F24A9CC71B1A0878BFF5CB65117F3538156268)

#### 架构设计

HarmonyOS的分层架构主要包括产品定制层、基础特性层和公共能力层，为开发者构建了清晰、高效、可扩展的设计架构。详细信息请参考[分层架构设计](https://developer.huawei.com/consumer/cn/doc/doccenter-architecture/bpta-layered-architecture-design)的逻辑设计。

#### 页面开发

本章介绍商务办公类应用中如何使用“一多”布局能力，完成页面层级的单页面和多端适配。下文将从不同页面展开，介绍每个页面区域使用的具体布局能力，帮助开发者从零开始进行商务办公类应用的开发。

#### 入口

- 将入口页划分为两部分，效果图如下：
  | 横向断点 | sm | md | lg | xl |
  | --- | --- | --- | --- | --- |
  | 效果图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/7-EPJTkFSruGjjBjANXJGw/zh-cn_image_0000002193851956.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0C7462A42E689B3A94EAB4A1C1C526333B4F96C66EB1BEE2644DC8AE88BDBCF) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/aN943estS06b_49W2IfR8w/zh-cn_image_0000002193851964.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=00EAABBA1A26642A5CF45C3DBDCBDE1FB4F96A72BE352A0ACC775E5A62C59521) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/O3S1ioZZQVyyGyxeX2XPdg/zh-cn_image_0000002194011556.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=38614DD042DBCEEBF30066AE2E1F4979A809FA910AEFBB2AAA262A4C252BF43A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/D9-VSxnVQfCQ7zQLcXAFUg/zh-cn_image_0000002193851948.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=1BD92CBEF081642F639018DD2B425047E06B55D4088ADA6C0ECF9458390359F6) |
- 对各个区域使用的一多能力进行分析，实现方案如下表：
  | 区域编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 标题 | [Text](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-text)组件实现。 |
  | 2 | 多实例入口 | 设置[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件的listDirection属性在断点为sm时为Vertical纵向展示，其余断点为Horizontal横向展示，同时点击子组件使用[startAbility()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startability)拉起新实例。 |

- 多实例入口的实现：
  监听断点变化，设置List组件的listDirection属性。当断点为sm时，设置为Vertical纵向展示；其余断点时，设置为Horizontal横向展示，实现入口组件根据不同断点横向或纵向排列的效果。使用startAbility()实现点击子组件时拉起新实例的效果。
  ```
  Column() {
    // ...
    List() {
      ForEach(this.directory, (item: DirectoryItem, index: number) => {
        ListItem() {
          Column() {
            // ...
          }
          // ...
          .onClick(() => {
            if (index === CommonConstants.COMMON_ZERO) {
              let want: Want = {
                bundleName: this.bundleName,
                abilityName: 'SecondAbility'
              };
              let option: StartOptions = { displayId: CommonConstants.COMMON_ZERO };
              this.context.startAbility(want, option);
            } else {
              let want: Want = {
                bundleName: this.bundleName,
                abilityName: 'ThirdAbility'
              };
              let option: StartOptions = { displayId: CommonConstants.COMMON_ZERO };
              this.context.startAbility(want, option);
            }
          })
        }
        // ...
        })
      }, (item: DirectoryItem) => JSON.stringify(item))
    }
    // ...
    .listDirection(this.breakPoint === CommonConstants.BREAK_POINT_SM ? Axis.Vertical : Axis.Horizontal)
  }
  ```

#### 备忘录

- 将备忘录页划分为6个部分，效果图如下：
  | 横向断点 | sm | md | lg | xl |
  | --- | --- | --- | --- | --- |
  | 效果图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/CqhxdinnTaaWiT8w60JgMQ/zh-cn_image_0000002194011568.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=02E991847B4D712F4CCA66C7B3CBD646F0F4D2947A7BFE1A099FE889CE4FCCCC) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/9QPVycSxQmCXn7_KWqfBUA/zh-cn_image_0000002194011540.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B4237D45D47C43366619EF732D764D94207B0473E9554BE89AA0B1455BF5A90) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/SYBWSnCsTL6bqfZot8IvrA/zh-cn_image_0000002229451829.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B3BF0F9400C93757A1B435D160FF57DC0EC437BAF5F6F6699FB38F17EA0C8EE) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/eAueM6S8QAukguYG4i5DCA/zh-cn_image_0000002193851980.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=91E9101300B4C5DD9617BEDF9A3A36CCB43648663227C0BBD2F60F02426097A9) |
- 对各个区域使用的适配能力进行分析，实现方案如下表：
  | 区域编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 侧边栏 | 监听断点变化，设置[SideBarContainer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer)的SideBarContainerType属性在断点为lg时为Embed，其余断点为Overlay，实现侧边栏根据不同断点显示类型变化的效果，代码可参考[侧边栏显示类型变化](#li46232105014)。 |
  | 2 | 侧边栏显隐控件 | 监听断点变化，设置SideBarContainer组件的showSideBar属性，实现侧边栏根据不同断点显示隐藏的效果，代码可参考[侧边栏显隐变化](#li68811147079)。 |
  | 3 | navigation导航页 | 通过[Navigation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation)路由栈[NavPathStack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#navpathstack10)，将NavDestination页面信息入栈，实现NavDestination页面的展示。 |
  | 4 | navigation内容页 | NavDestination页面信息。 |
  | 5 | navigation内容页-控制按钮 | 给控制按钮添加onClick事件，通过自定义变量notesNavMode改变Navigation中mode属性的值，控制单双栏的变化，并通过自定义变量sideBarStatus改变SideBarContainer组件中showSideBar属性的值，控制侧边栏的显隐，实现内容页全屏展示或退出全屏的效果，代码可参考[navigation内容页-控制按钮](#li14995047141210)。 |
  | 6 | 按钮组件 | 监听断点变化，不同断点展示的位置不同。 |

- 侧边栏显示类型变化
  监听断点变化，同时设置SideBarContainer组件的SideBarContainerType属性在断点为lg时为Embed，其余断点为Overlay，实现侧边栏根据不同断点显示类型变化的效果。
  ```
  SideBarContainer(this.breakPoint === CommonConstants.BREAK_POINT_LG ? SideBarContainerType.Embed :
  SideBarContainerType.Overlay) {
    // ...
  }
  ```

- 侧边栏显隐变化
  监听断点变化，同时设置SideBarContainer组件的showSideBar属性，实现侧边栏根据不同断点显示隐藏的效果。
  ```
  .showSideBar(this.breakPoint === CommonConstants.BREAK_POINT_LG ? this.arrowStatus : false)
  ```

- navigation内容页-控制按钮
  给控制按钮添加onClick事件，通过自定义变量notesNavMode改变Navigation中mode属性的值，控制单双栏的变化，并通过自定义变量sideBarStatus改变SideBarContainer组件中showSideBar属性的值，控制侧边栏的显隐，实现内容页全屏展示或退出全屏的效果。
  ```
  Row() {
    if (this.arrowStatus && this.breakPoint !== CommonConstants.BREAK_POINT_SM) {
      Column() {
        // ...
      }
      // ...
      .onClick(() => {
        this.notesNavMode = NavigationMode.Stack;
        this.arrowStatus = false;
        this.sideBarIsShown = false;
      })
      // ...
    } else {
      Column() {
        // ...
      }
      // ...
      .onClick(() => {
        if (this.breakPoint === CommonConstants.BREAK_POINT_SM) {
          this.notesPageInfos.pop();
        } else {
          this.notesNavMode = NavigationMode.Split;
          this.arrowStatus = true;
        }
        this.sideBarIsShown = true;
        if (this.breakPoint === CommonConstants.BREAK_POINT_LG) {
          this.sideBarStatus = true;
        }
      })
      // ...
    }
    // ...
  }
  ```
- 整个页面使用的是分栏布局，点击navigation导航页的某一备忘清单时，可分栏显示备忘内容，该功能在多设备银行理财界面中有详细介绍。

#### 笔记汇总

- 笔记汇总页划分为4个部分，效果如下图所示：
  | 横向断点 | sm | md | lg | xl |
  | --- | --- | --- | --- | --- |
  | 效果图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/f8l9QHTaTFSqQJTSo5_GrA/zh-cn_image_0000002229451861.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=04EA55C5640E538378CC75EF470526AE9189C10CDFC749C53B94DE89641F3D31) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/tvjuvYSwTCyAx-Rezfc7aQ/zh-cn_image_0000002193851968.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=449EB103BDA5E6DD36D8A7D3BF4E8817BBF43190605C376B63DA6A3FAF6F2399) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/69AcVFl2R4Wv-iW6HohMvw/zh-cn_image_0000002362020341.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=C936EF290887342708BAEB08ED0ACB135A790F84ECBBE01D975796048B20A7CE) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/8H7oF4BqT3i85f1ZIu0eeA/zh-cn_image_0000002362021569.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D30C8B131B745F31575E907AA6A23C4D1CB44936EEF5618B176633765158577) |
- 对各个区域使用的多种能力进行分析，实现方案如下表：
  | 区域编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 侧边栏 | 监听断点变化，设置[SideBarContainer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer)组件的SideBarContainerType属性在断点为lg时为Embed，其余断点为Overlay，实现侧边栏根据不同断点显示类型变化的效果。 |
  | 2 | 侧边栏显隐控件 | 监听断点变化，设置SideBarContainer组件的showSideBar属性，实现侧边栏根据不同断点显示隐藏的效果。 |
  | 3 | 标题栏 | 空白部分使用[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)组件填充，实现拉伸能力。电脑设备需设置setWindowDecorVisible()接口，隐藏标题栏后避让系统绘制的右上角三键区域。 |
  | 4 | 笔记汇总 | 使用网格布局[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)组件，在不同断点下将父组件分为不同列数，来实现自适应布局的占比能力，可参考多设备长视频界面中[首页](https://developer.huawei.com/consumer/cn/doc/doccenter-multi-device/multi-video-app#section109591922155720)的推荐视频实现方案。 |

- 整个页面使用的是宫格卡片，点击某一个笔记时，可打开笔记实例。

#### 笔记

- 将笔记页划分为3个部分，具体效果见下图：
  | 横向断点 | sm | md | lg | xl |
  | --- | --- | --- | --- | --- |
  | 效果图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/YBSfZx9VRMupGRd8P_dWIw/zh-cn_image_0000002229451825.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=092927575B5D9E1999D878F3F1FFDE4B701951256748A6359E83DB76E8B01F63) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/pbe0rx2JRQq_zIdwLp4w2w/zh-cn_image_0000002229337345.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=868CEE272972414BAC4A864596E3F2B2004A2286A58A7B800AE66983C3D7397D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/bhrm3jzsQb2n6Ki7Wj2kiA/zh-cn_image_0000002193851960.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=925A4F71F127C230B3DD2F2A44742F15E855F0C4539A4379B236017D50F3360F) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/fe4ZR4hDQCOm_ikNegvW-Q/zh-cn_image_0000002194011532.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=20D029F6B505C537AD5D9FF5DF025FA3E4D9BECF2D119E913EB4F4E55B9DA037) |
- 对各个区域使用的多种能力进行分析，实现方案如下表：
  | 区域编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 标题栏 | 点击加号，增加[Tabs](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs)标签及[TabContent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabcontent)，实现多实例的效果，空白部分使用Blank组件填充，实现拉伸能力。 |
  | 2 | 编辑按钮 | 监听断点变化，改变[List](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-list)组件下子组件的间隔宽度，同时设置固定宽度，当List组件下的Tabs内容超过设定宽度时隐藏部分Tabs，延伸显示更多。 |
  | 3 | 笔记内容 | Tabs标签下的TabContent。 |

#### 日历

- 将日历页划分为6个部分，效果图如下：
  | 横向断点 | sm | md | lg | xl |
  | --- | --- | --- | --- | --- |
  | 效果图 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/8dsZGpZjQTeTkqIdn5bf5Q/zh-cn_image_0000002193851992.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3491DDCE90B3721FE4A5984D6129ED8804690AD25DB71830A9B998D811C7402) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/nNVReEmDSCGq09TvuWJIcQ/zh-cn_image_0000002229451849.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A7CF0659CFD6C5BD5BE80B30784644FE0C7F9B7CBCAF323796080A800946119) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/OpY509tKSPamEZ9eWvI2tw/zh-cn_image_0000002229337337.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=DFEA8422DBAE548DC1C53F97EA3AA012349579520773AC937B7115761F90EF37) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/5oRN_rSlQGqt401ENLHKYw/zh-cn_image_0000002194011544.png?HW-CC-KV=V1&HW-CC-Date=20261205T121454Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3A8CA591EBE0C76811430DAF7F8D6301F1A62E5EA5E2BFCEB741CF6AB1FD30A) |
- 对各个区域使用的多种能力进行分析，实现方案如下表：
  | 区域编号 | 简介 | 实现方案 |
  | --- | --- | --- |
  | 1 | 侧边栏 | 设置[SideBarContainer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-sidebarcontainer)组件的SideBarContainerType属性在断点为lg时为Embed，其余断点为Overlay，实现侧边栏根据不同断点显示类型变化的效果。 |
  | 2 | 侧边栏显隐控件 | 设置SideBarContainer组件的showSideBar属性，实现侧边栏根据不同断点显示隐藏的效果。 |
  | 3 | 标题栏 | 空白部分使用[Blank](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-blank)组件填充，实现拉伸能力。电脑设备需设置setWindowDecorVisible()接口，隐藏标题栏后避让系统绘制的右上角三键区域。 |
  | 4 | navigation导航页 | 使用[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)组件设置columnsTemplate和rowsTemplate属性，实现五行七列的自适应布局。 通过[Navigation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation)路由栈[NavPathStack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation#navpathstack10)，将NavDestination页面信息入栈，并监听断点变化，根据不同断点或状态改变Navigation的mode属性，实现单双栏切换及navigation内容页显隐的效果。 |
  | 5 | navigation内容页 | NavDestination页面信息。 |
  | 6 | navigation控制按钮 | 给控制按钮添加onClick事件，用来改变Navigation的mode属性，实现单双栏切换及控制navigation内容页显隐的效果，代码可参考[单双栏切换](#li12736428201)。 |

- 单双栏切换
  监听断点的变化，通过控制按钮的点击事件，用来改变Navigation的mode属性，实现单双栏切换及navigation内容页显隐。同时监听navigationMode变化，控制页面是否跳转。
  ```
  Row() {
    // ...
  
    if (this.breakPoint !== CommonConstants.BREAK_POINT_SM) {
      Column() {
        // ...
      }
      // ...
      .onClick(() => {
        if (this.navMode === NavigationMode.Split) {
          this.navMode = NavigationMode.Stack;
        } else if (this.navMode === NavigationMode.Stack && this.selectedItem.isTrip) {
          this.navMode = NavigationMode.Split;
        }
      })
    }
    // ...
  Navigation(this.calendarPageInfos) {
    CalendarView()
  }
  .navDestination(this.pageMap)
  .mode(this.breakPoint === CommonConstants.BREAK_POINT_SM ? NavigationMode.Stack : this.navMode)
  // ...
  .onNavigationModeChange((mode: NavigationMode) => {
    if (this.breakPoint === CommonConstants.BREAK_POINT_SM || mode === NavigationMode.Stack) {
      this.calendarPageInfos.clear();
    } else if (mode === NavigationMode.Split) {
      this.calendarPageInfos.pushPath({ name: this.selectedItem.date, param: this.selectedItem }, false);
    }
  })
  ```
- 整个页面使用的是分栏布局，点击navigation导航页的某一日期时，可分栏显示行程内容，该功能在多设备银行理财界面中有详细介绍。

#### 示例代码

- 多设备商务办公界面
