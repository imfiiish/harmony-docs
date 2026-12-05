---
title: "购物商城全场景应用案例"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/practice-purchase-app-architecture-v1-0000002077367333
fileName: practice-purchase-app-architecture-v1-0000002077367333
lang: cn
section: "行业解决方案 > 行业分类 > 购物比价类行业解决方案"
updated: "2026-11-11 09:10:23"
---
# 购物商城全场景应用案例

#### 简介

本文档为购物比价类HarmonyOS应用的架构设计实践，提供常见的商品列表、商品详情、购物车以及支付下单等功能，帮助开发者快速构建一款购物比价类应用。

- Stage开发模型+声明式UI开发范式。
- 基于自适应布局和响应式布局，实现购物应用在手机、折叠屏、平板等不同屏幕尺寸设备上按不同设计显示。
- 本实践性能优先，应用程序包大小可控，且无单独加载模块场景，业务模块包类型采用HAR包。

#### 应用布局

实践应用框架代码运行图，开发者可以基于框架代码替换相关资源文件，以保证应用良好的使用体验。

|  |  |
| --- | --- |
| 应用首页采用常见页面导航布局，首页页面上部是搜索框及商品Banner轮播图，中间是快捷入口和商品列表瀑布流，瀑布流以卡片的形式展示，应用底部导航包含“首页”，“消息”，“购物车”，“我的”四个主要的功能入口。点击商品列表中的商品卡片可以展开卡片，进入商品详情页。商品详情页整体由轮播图、商品信息、底部按钮栏组成，通过响应式布局能力的栅格布局，实现不同设备类型显示不同的效果，并通过自适应布局的拉伸能力，设置flexGrow属性使按钮位于底部。购物车标签页，由购物车列表和商品列表组成，商品列表实现逻辑同主页的商品列表，购物车列表使用自适应布局的均分能力实现。我的标签页主要由个人信息、我的订单、文字图片按钮，使用自适应布局的均分能力，Flex布局设置主轴上的对齐方式为FlexAlign.SpaceAround。 | **图 1 应用主要页面与布局** ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/MsNpL5WrSEGxpIpfynQTBw/zh-cn_image_0000002786509064.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BD63EB6CEE0D4864FFD0C682CE1B49A07C931B7A571845C23CFBF7D4ABDA25F) |

#### 应用架构设计

#### 模块划分

根据行业应用的功能，按照高内聚，低耦合的原则，常见购物比价类应用功能以及职责划分模块如下，开发者在实际设计过程中，可以根据模块的复杂程度实际情况再进一步细分。

**表 1 模块划分**

| 模块名称 | 功能点 |
| --- | --- |
| 首页 | 轮播图、搜索、扫码、以图识物、商品列表 |
| 商品详情 | 分享、加入购物车、购买 |
| 购物车 | 查看商品、删除商品、修改数量 |
| 订单 | 详情、支付 |
| 我的 | 订单管理、收货地址、隐私声明、消息、关于、登录/退出 |
| 消息 | 查看消息、删除消息 |

#### 软件视图设计

应用分层模块类型划分指导，参见[分层模块化实践](https://developer.huawei.com/consumer/cn/doc/doccenter-architecture/bpta-layered-architecture-design)。

产品定制层：本实践设备包含手机/平板，由于功能完全相同，仅仅是UI不同，所以设计为一个HAP，包含页面框架、导航、资源等。

基础特性层：“首页”、“购物车”等功能模块设计为HAR包，被上层引用。

公共能力层：本实践将“路由”、“基础工具”、“DFX”等基础公共模块打包为HAR包被上层业务组件引用，其中路由管理划分到公共组件。

**图 2 软件视图**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/NsXOIA-8S3O5AesUfU7NCQ/zh-cn_image_0000002815549745.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1699A3495ADAB5B9ACD448D9C13A509C6699CBA77D4A21E379BD1940A025807)

#### 逻辑视图设计

根据本应用功能的模块以及依赖，分解对基础服务以及三方的依赖，逻辑视图如下：

**图 3 逻辑视图**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/_S5lPEhHToSTIyh21WVQgA/zh-cn_image_0000002815389951.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=D6F7D87C501F2BE8684A4D9332B5826D905A76CAAE37D957893EE9FACA1BEAB2)

#### 公共关键技术方案

介绍行业应用通用的公共关键技术，详见[公共关键技术方案](https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/practice-common-app-architecture-v1_1-0000002317481234)。

#### 行业关键技术方案

#### 自定义扫码

**功能设计**

商品条码、快递码和取件码扫码是购物比价类应用常见的能力。常见页面路径：首页-扫码，如下图所示：

**图 4 购物比价类应用扫码功能入口**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/tHxGkiiLRAmT71vXX_w2lA/zh-cn_image_0000002815550021.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=280466C8B9E207EFAE9670DCEF94EBDBFEED8912B967197B50FCC7E7874FFA00)

**方案设计**

使用[Scan Kit（统一扫码服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scan-customscan)能力，本示例代码使用自定义界面扫码能力。自定义界面扫码能力提供了相机流控制接口，可根据自身需求自定义扫码界面，适用于对扫码界面有定制化需求的应用开发。

**表 2 方案对比参考**

| 能力 | 限制条件 |
| --- | --- |
| scanBarcode (默认界面扫码) | 系统体验一致的扫码体验，系统预授权，暂不支持悬浮屏、分屏场景；相册扫码只支持单码识别。 |
| customScan (自定义界面扫码) | 适用对扫码有定制需求的开发，需要授权使用相机权限；需要开发者自行实现扫码的人机交互界面。 |

**代码参考**

代码详情参见[商品扫码代码实现](#section1568113210817)。

#### 以图识物

**功能设计**

以图识物是购物比价类应用常见的能力。常见页面路径：首页-以图识物，如下图所示：

**图 5 以图识物功能页面**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/9_uo5TjSTdGUu52vmnTkfQ/zh-cn_image_0000002815390515.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A095C4BC6A3775877656A33DAAB60338A8A52817111E2FA799F9953F95FE083)

**方案设计**

使用HarmonyOS [Vision Kit（场景化视觉服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/vision-kit-guide)中的AI识图能力，实现以图识物能力。AI识图是通过聚合OCR（Optical Character Recognition）、主体分割、实体识别、多目标识别等AI能力，提供场景化的文本识别、主体分割、识图搜索功能。

**代码参考**

代码详情参见[以图识物代码实现](#section149631440245)。

#### 消息清除

**功能设计**

消息清除是购物比价类应用常见的能力。常见页面路径：首页-消息，如下图所示：

**图 6 消息消除功能页面**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/x08CX5DTSy6iDa2VeqM7OA/zh-cn_image_0000002786511348.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=70D9C07D30B471DB085414EC7E28FF9941F45925AC6264B5C5504DFF72A157CF)

**方案设计**

使用[类属性变化观测](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-state-management-trace)，使被装饰的类和属性具有深度观测能力，即能够深度观测嵌套消息对象中属性值的变化，并触发UI自动刷新，适用于需要精确观测和管理类属性变化状态的场景。

**代码参考**

代码详情参见[消息消除代码实现](#section14304488591)。

#### 行业创新设计

结合HarmonyOS生态，针对行业的创新场景设计，开发者可以参考行业创新设计方案，实现创新场景代码。

#### 地址信息填充

**场景说明**

收件人信息涉及到多个字段：所在区域、详细地址、收货人姓名和手机号，可以通过点击按钮直接获取通讯录手机号、当前定位信息。

**创新设计**

- 通过联系人拉起通讯录窗口，根据选择的手机号码自动填入表单对应位置。
- 通过位置服务快速获取当前定位信息并填入对应表单对应位置。

#### 应用框架代码

本篇代码非应用的全量代码，只包括应用的部分框架代码。

#### 代码运行环境

**软件要求**

- DevEco Studio版本：DevEco Studio 5.0.1 Release及以上。
- HarmonyOS SDK版本：HarmonyOS 5.0.1 Release SDK及以上。

**硬件要求**

- 设备类型：手机。
- HarmonyOS系统：HarmonyOS 5.0.1 Release及以上。
- 特殊硬件：摄像头。

**环境搭建**

- 安装DevEco Studio，详情请参考使用指南。

**历史工程迁移**

开发者使用HarmonyOS 5.0.1 Release及以上版本导入代码，使用一体化的[历史工程迁移能力](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/agc-harmonyos-project-migration)，帮助开发者快速完成工程转换。

#### 代码结构解读

本篇代码非应用的全量代码，只包主要应用框架代码，开发者可以通过链接下载全量的框架代码。

整个框架代码结构分为9个HAR包，所有的HAR在同一个IDE工程中维护开发。

**图 7 包结构图**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/s54lKUGFSQujZ0aj5Ku5PQ/zh-cn_image_0000002815392381.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=237E61D74420DB91DC4D966E2F1BF3963DC5F50AA84762E01732BDC91121BD62)

9个HAR分别为common，camera，commoditydetail，conversation，home，orderdetail， personal，search，shopcart。

```
├── common/src/main/ets                                // 公共模块
│   ├── components
│   │   ├── AddressFormPage.ets                        // 地址表单页
│   │   ├── CommodityList.ets                          // 商品列表组件
│   │   ├── CounterProduct.ets                         // 数量加减组件
│   │   ├── DetailAddressView.ets                      // 地址详情视图
│   │   ├── EmptyComponent.ets                         // 空页面组件
│   │   └── ShippingAddress.ets                        // 收货地址页
│   ├── constants
│   │   ├── BreakpointConstants.ets
│   │   ├── GridConstants.ets
│   │   └── StyleConstants.ets
│   ├── service
│   │   └── AlbumService.ets                           // 相册选图服务
│   ├── utils
│   │   ├── BreakpointSystem.ets                       // 断点监听系统
│   │   ├── CommonDataSource.ets
│   │   ├── LocalDataManager.ets                       // 本地数据管理
│   │   ├── LocationManager.ets
│   │   ├── Logger.ets
│   │   ├── PermissionsRequest.ets
│   │   └── Utils.ets                                  // 通用工具（joinSpecValues 等）
│   └── viewmodel
│       ├── AddressData.ets                            // 预设地址数据
│       ├── CommodityModel.ets
│       ├── OrderModel.ets
│       ├── ProductModel.ets
│       └── ShopData.ets                               // 本地化种子数据
├── features
│   ├── camera/src/main/ets                            // 扫码/识图模块
│   │   ├── components
│   │   │   ├── CameraPage.ets
│   │   │   ├── CustomCamera.ets                       // 自定义拍照识图
│   │   │   ├── CustomScan.ets                         // 自定义扫码
│   │   │   └── SearchSimilarDialog.ets                // 找相似弹窗
│   │   └── service
│   │       └── CameraService.ets                      // 相机服务封装
│   ├── commoditydetail/src/main/ets                   // 商品详情模块
│   │   ├── components
│   │   │   ├── CapsuleGroupButton.ets
│   │   │   ├── CommodityDetail.ets
│   │   │   ├── CommodityDetailPage.ets
│   │   │   └── SpecificationDialog.ets                // 规格选择弹窗
│   │   ├── constants
│   │   │   └── CommodityConstants.ets
│   │   ├── utils
│   │   │   └── ShareOperations.ets                    // 分享能力
│   │   └── viewmodel
│   │       ├── CommodityDetailData.ets
│   │       └── TypeModel.ets
│   ├── conversation/src/main/ets                      // 消息模块
│   │   ├── components
│   │   │   ├── ButtonWithWaterRipples.ets
│   │   │   ├── ConversationDetail.ets
│   │   │   ├── ConversationDetailBottom.ets
│   │   │   ├── ConversationDetailItem.ets
│   │   │   ├── ConversationDetailNone.ets
│   │   │   ├── ConversationDetailTopSearch.ets
│   │   │   ├── ConversationItem.ets
│   │   │   ├── ConversationList.ets
│   │   │   ├── HomeTopSearch.ets
│   │   │   ├── IntroduceText.ets
│   │   │   ├── MessageBubble.ets
│   │   │   ├── NormalText.ets
│   │   │   ├── StandardIcon.ets
│   │   │   └── VoiceComponent.ets
│   │   ├── constant
│   │   │   └── HomeConstants.ets
│   │   ├── utils
│   │   │   └── Util.ets
│   │   └── viewmodel
│   │       ├── AudioRecorder.ets
│   │       ├── AVPlayer.ets
│   │       ├── ConversationModel.ets
│   │       └── ConversationViewModel.ets
│   ├── home/src/main/ets                              // 首页模块
│   │   ├── components
│   │   │   ├── AIImage.ets
│   │   │   └── Home.ets                               // 首页
│   │   ├── utils
│   │   │   └── PictureRecognize.ets
│   │   └── viewmodel
│   │       └── HomeData.ets
│   ├── orderdetail/src/main/ets                       // 订单模块
│   │   ├── components
│   │   │   ├── AddressInfo.ets
│   │   │   ├── CommodityOrderItem.ets
│   │   │   ├── CommodityOrderList.ets
│   │   │   ├── ConfirmOrder.ets
│   │   │   ├── ConfirmOrderPage.ets
│   │   │   ├── HeaderBar.ets
│   │   │   ├── OrderDetailList.ets
│   │   │   ├── OrderDetailListPage.ets
│   │   │   ├── OrderListContent.ets
│   │   │   ├── Payment.ets
│   │   │   ├── PayOrder.ets
│   │   │   └── PayOrderPage.ets
│   │   ├── constants
│   │   │   └── OrderDetailConstants.ets
│   │   └── viewmodel
│   │       └── OrderData.ets
│   ├── personal/src/main/ets                          // 我的模块
│   │   ├── components
│   │   │   ├── IconButton.ets
│   │   │   ├── Personal.ets
│   │   │   └── Setting.ets
│   │   ├── constants
│   │   │   └── PersonalConstants.ets
│   │   └── viewmodel
│   │       ├── IconButtonModel.ets
│   │       └── PersonalData.ets
│   ├── search/src/main/ets                            // 搜索模块
│   │   ├── components
│   │   │   └── SearchPage.ets
│   │   ├── constants
│   │   │   └── SearchConstants.ets
│   │   └── viewmodel
│   │       └── SearchHistoryViewModel.ets             // 搜索历史管理
│   └── shopcart/src/main/ets                          // 购物车模块
│       ├── components
│       │   └── ShopCart.ets
│       └── constants
│           └── ShopCartConstants.ets
└── product/phone/src/main/ets                         // 入口模块
    ├── constants
    │   └── PageConstants.ets
    ├── entryability
    │   └── EntryAbility.ets
    ├── pages
    │   ├── Index.ets
    │   ├── MainPage.ets
    │   └── SplashPage.ets
    └── viewmodel
        └── MainPageData.ets
```

#### 商品扫码代码实现

使用[Scan Kit（统一扫码服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scan-kit-guide)实现扫码能力。本示例采用自定义界面扫码能力，支持对条形码、二维码等进行扫码识别，获得码类型、码值等信息。开发者集成自定义界面扫码能力可以自行定义扫码的界面样式。

1. 扫码页通过XComponent承载相机预览流，加载完成后获取surfaceId：
  ```
  XComponent({
    type: XComponentType.SURFACE,
    controller: this.mXComponentController
  })
    .onLoad(async () => {
      // Obtain the surface ID of the XComponent
      this.surfaceId = this.mXComponentController.getXComponentSurfaceId();
      // ...
      this.init();
    })
    .width(this.cameraWidth)
    .height(this.cameraHeight)
    .position({ x: this.offsetX, y: this.offsetY });
  ```
2. 初始化扫码选项并调用customScan.init初始化扫码能力：
  ```
  init() {
    if (!this.userGrant) {
      return;
    }
    let options: scanBarcode.ScanOptions = {
      scanTypes: [scanCore.ScanType.ALL],
      enableMultiMode: false,
      enableAlbum: true
    };
    // Step 2 of custom startup: set the preview stream layout size
    this.setDisplay(this.getUIContext());
    try {
      // Step 3 of custom startup: initialize the scanning capability
      customScan.init(options);
    } catch (error) {
      hilog.error(0x0001, TAG, `Failed to init customScan. Code: ${error.code}, message: ${error.message}`);
    }
    this.initCamera();
  }
  ```
3. 调用customScan.start传入ViewControl启动扫码，通过Promise接收识别结果；识别成功后暂停并释放相机流，弹出找相似服务弹窗：
  ```
  initCamera() {
    // ...
    this.scanResult = [];
    let viewControl: customScan.ViewControl = {
      width: this.cameraWidth,
      height: this.cameraHeight,
      surfaceId: this.surfaceId
    };
    try {
      // Step 4 of custom startup: start scanning and receive the result through a promise callback
      customScan.start(viewControl)
        .then(async (result: Array<scanBarcode.ScanResult>) => {
          // ...
          if (result.length) {
            // Save the code value and open the result dialog
            this.scanResult = result;
            // Pause the camera stream after the scan result is obtained
            await this.customScanStop();
            await this.customScanRelease();
            this.dialogController.open();
          }
        })
        .catch((err: BusinessError) => {
          hilog.error(0x0001, TAG, `Failed to start customScan. error: ${err}`);
        });
    } catch (error) {
      hilog.error(0x0001, TAG, `Failed to start customScan. Code: ${error.code}, message: ${error.message}`);
    }
  }
  ```
  开发者需要申请相机权限，需要在配置文件module.json5里添加ohos.permission.CAMERA，参见[应用权限列表](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-permissions)。

#### 以图识物代码实现

使用HarmonyOS [Camera Kit（相机服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-shooting)能力。

1. 识图页通过XComponent承载相机预览流，加载完成后获取surfaceId，并按屏幕尺寸计算预览流布局：
  ```
  XComponent({
    type: XComponentType.SURFACE,
    controller: this.xcomponentController
  })
    .onLoad(async () => {
      this.surfaceId = this.xcomponentController.getXComponentSurfaceId();
      this.setDisplay(this.getUIContext());
      this.init();
    })
    .width(this.cameraWidth)
    .height(this.cameraHeight)
    .position({ x: this.offsetX, y: this.offsetY });
  ```
2. init中调用CameraService.initCamera打开相机会话，识别完成后弹出找相似服务弹窗：
  ```
  async init() {
    this.url = '';
    await CameraService.initCamera(this.surfaceId, this.getUIContext().getHostContext() as common.BaseContext, () => {
      this.dialogController.open();
    });
  }
  ```

开发者可以基于此示例代码，使用[AI识图](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/vision-imageanalyzer)能力，实现识图搜索功能。

#### 消息消除代码实现

1. 会话模型ConversationModel维护会话列表与未读总数，提供单条消除、一键全部清除与删除会话三类消除操作。单条消除与删除会话均先做索引边界校验，每次操作后调用statisticMessage重新汇总未读总数：
  ```
  /**
   * Clean the unread count of the conversation by index.
   *
   * @param index index of the conversation
   */
  cleanSingleMessageByIndex(index: number): void {
    if (index < 0 || index >= this.conversationList.length) {
      return;
    }
    this.conversationList[index].numbers = 0;
    this.statisticMessage();
  }
  
  /**
   * Clean the unread counts of all conversations.
   */
  cleanAllUnread(): void {
    this.conversationList.forEach((item: ConversationData) => {
      item.numbers = 0;
    });
    this.statisticMessage();
  }
  
  /**
   * Delete the conversation by index.
   *
   * @param index index of the conversation
   */
  deleteConversationByIndex(index: number): void {
    if (index < 0 || index >= this.conversationList.length) {
      return;
    }
    this.conversationList.splice(index, 1);
    this.statisticMessage();
  }
  ```
2. 消息列表标题栏提供一键清除入口：当前无未读消息时弹出轻提示，存在未读时调用cleanAllUnread清除全部会话的未读角标，标题栏高度按断点自适应：
  ```
  HomeTopSearch({
    title: HomeConstants.CONVERSATION_TITLE,
    onCleanClick: (): void => {
      if (this.conversationModel.totalUnread === 0) {
        this.getUIContext().getPromptAction().showToast({ message: $r('app.string.no_unread_message') });
      } else {
        this.conversationModel.cleanAllUnread();
      }
    }
  })
    .height(new BreakPointType({
      sm: '11%',
      md: '11%',
      lg: '10%'
    }).getValue(this.currentBreakpoint));
  ```

#### 示例代码

[购物商城全场景应用案例示例代码](https://gitcode.com/scenario_samples/MultiShopping)
