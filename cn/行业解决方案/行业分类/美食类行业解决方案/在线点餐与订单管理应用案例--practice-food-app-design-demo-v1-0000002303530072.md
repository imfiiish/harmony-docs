---
title: "在线点餐与订单管理应用案例"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/practice-food-app-design-demo-v1-0000002303530072
fileName: practice-food-app-design-demo-v1-0000002303530072
lang: cn
section: "行业解决方案 > 行业分类 > 美食类行业解决方案"
updated: "2026-12-01 08:46:46"
---
# 在线点餐与订单管理应用案例

#### 简介

本文档为美食类的HarmonyOS应用的架构设计实践，提供常见的菜单、点餐、外卖、订单、海报等功能，帮助开发者快速构建一款美食类应用。

- Stage开发模型+声明式UI开发范式。
- 支持手机、平板、PC（2in1）多种设备形态，通过自适应布局与断点适配（lg断点下底部页签自动转为侧边导航，内容区限宽），规划一个Entry类型HAP包。
- 元服务大小可控，性能优先，无单独加载模块，模块全部采用HAR包。

#### 应用布局

实践应用框架代码运行图，开发者可以基于框架代码替换相关资源文件，以保证应用良好的使用体验。

|  |  |
| --- | --- |
| 首页底部导航包括“首页”、“点餐”、“订单”、“我的”四个功能入口。首页页面上部是商家海报轮播图，中间是功能入口。平板/PC等大屏设备上，底部页签自动转为侧边导航，内容区限宽显示。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/Q7ICTLbYSjK341WWswN6jg/zh-cn_image_0000002827364551.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=34CB72A8805C8F761132C7D86D297D3BD656DF336C9B57D64022FF9FE25A5FBC) |

#### 应用框架设计

#### 模块划分

根据行业元服务的功能，常见应用功能以及职责划分如下，开发者在实际设计过程中，可以根据模块功能的复杂程度实际情况再进一步细分：

**表1 模块划分**

| 模块名称 | 功能点 |
| --- | --- |
| 首页 | 堂食、外卖 |
| 点餐 | 选择门店、菜单分类、各类目下详细菜单、点餐、支付 |
| 订单 | 订单列表 |
| 我的 | 账户、扫码点餐、卡券中心、收货地址、礼品卡、设置 |

#### 软件视图设计

应用分层模块类型划分指导，参见[分层模块化实践](https://developer.huawei.com/consumer/cn/doc/doccenter-architecture/bpta-layered-architecture-design)。

产品定制层：本元服务涉及手机、平板、PC（2in1）多种设备形态，设计为一个HAP，包含页面框架、导航、多设备适配资源等。

基础特性层：“点餐”、“我的”等功能模块打包为HAR包，被上层产品组件引用。

公共能力层：本元服务将“账户”、“网络交互”等基础公共模块打包为HAR包被上层业务组件引用。

**图1 软件视图**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/cGb0fUpPTuudXztIoJkSWA/zh-cn_image_0000002827245103.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FADB62656587C6B7809F6413CE153AC2C3D53C09EE31DA988BACE02077B2C17)

#### 逻辑视图设计

根据本元服务功能的模块以及依赖，分解对基础服务以及三方的依赖，逻辑视图如下：

**图2 逻辑视图**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/VbA5AymQSFegeNkqBQMxsw/zh-cn_image_0000002827601989.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=79CBF2DA16FD64CF1C4BF0DD8FC355219249A377E231E247827E924A1E54BCAE)

#### 公共关键技术方案

介绍行业应用通用的公共关键技术，详见[公共关键技术方案](https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/practice-common-app-architecture-v1_1-0000002317481234)。

#### 行业关键技术方案

#### 点餐

**功能设计**

- 选择菜单列表中具体选项，进入详情页，并加入购物车。
- 支付完成结账。

**图3 点餐功能设计**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/_hrXgsxtQg2ZCjJTO-qRxw/zh-cn_image_0000002798645510.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=FCF172139178DF9DD51A921E4CDD3459C18C83B20DD12D6FFADCCE09312F1925)

**方案设计**

使用ArkData的[Preferences](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/data-persistence-by-preferences)进行用户订单存储。Preferences会将该数据缓存在内存中，当用户读取的时候，能够快速从内存中获取数据，也可以使用flush接口将内存中的数据写入持久化文件中。

**代码参考**

代码详情参见[点餐代码实现](#section102111345161020)。

#### 餐饮店地址选择

**功能设计**

- 具有选择门店的功能。
- 展示地图，对门店地址打标记，列出门店详细地址。
- 能够根据当前位置匹配最近的门店。

**图4 餐饮店地址选择功能设计**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/aMWBrU1ITJCH24Whsf6K1Q/zh-cn_image_0000002827245681.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA9079C48774442C1A665F735977A06B64095B727C23095919008492D3302F6D)

**方案设计**

- 使用Map Kit（地图服务）实现地图展示，并对具体的门店进行标记。
- 使用Location Kit（位置服务）实现定位功能。定位功能需要在module.json5添加权限ohos.permission.LOCATION，可以获取到精准位置，精准度在米级别。根据定位匹配最近的门店。

**代码参考**

代码详情参见[餐饮店地址选择](#section1525095181015)。

#### 行业创新设计

结合HarmonyOS生态，针对行业的创新场景设计，开发者可以参考行业创新设计方案，实现创新场景代码。

#### 扫码拉起元服务

**场景说明**

在线上或者线下场景中，可以通过扫二维码，跳转到该元服务的首页进行点餐。

**创新设计**

- 使用App Linking创建元服务链接，链接中可设置自定义参数来精确定位到元服务指定页面。拉起方应用通过UIAbilityContext.openLink接口，传入目标元服务链接，从而拉起目标元服务。
- 使用“扫码直达”服务。配置App Linking完成域名注册后，用户通过HarmonyOS扫码入口发起扫码请求，HarmonyOS扫码入口调用系统能力解析码值，并跳转到元服务页面。

#### 应用框架代码

本篇代码非元服务的全量代码，只包括元服务的部分框架代码。

#### 代码运行环境

**软件要求**

- 本示例基于DevEco Studio 26.0.0 Release版本进行编译运行。
- 本示例基于API Version 26 Release版本进行开发与验证。

**硬件要求**

- 设备类型：华为手机、平板、PC（2in1）。
- HarmonyOS系统：HarmonyOS 7.0.0 Release及以上。

**环境搭建**

- 安装DevEco Studio，详情请参考使用指南。

#### 代码结构解读

本篇代码非元服务的全量代码，只包括主要应用框架代码，开发者可以通过链接下载全量的框架代码。

整个框架代码结构分为多个HAR包，所有的HAR在同一个IDE工程中维护开发。

**图5 features层集成的HAR列表**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/0giIHnnAS-e7bIceDKJAqg/zh-cn_image_0000002798646790.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5EA06B3D291935403D67BF31623D92296F9AD43EFA5B0C11DF1D00FC68DBB9B)

```
├── common
│  ├── common_utils/src/main/ets/
│  │   ├── constants                      // 常量类
│  │   │   └── CommonConstants.ets        // 通用常量类 
│  │   ├── model                          // 模型
│  │   │   └── OrderType.ets              // 订单类型
│  │   └── utils                          // 工具类
│  │       ├── BreakpointSystem.ets       // 断点工具类
│  │       ├── Logger.ets                 // 日志工具类
│  │       ├── MathUtil.ets               // 数学工具类
│  │       ├── PermissionsUtil.ets        // 权限工具类
│  │       ├── PreferenceUtil.ets         // 首选项工具类
│  │       └── ResourceUtil.ts            // 资源工具类
│  └── router_manage/src/main/ets/
│      ├── commons                        // 常量类
│      │   ├── AnimateMap.ets             // 枚举 
│      │   ├── NavRouterMap.ets           // 页面常类 
│      │   └── NavStackMap.ets            // 主页面常类 
│      └── models                         // 模型
│         ├── NavRouterInfo.ets           // 路由类
│         └── RouterModule.ets            // 路由工具类
├── feature
│   ├── feature_food/src/main/ets/
│   │   ├── components                     // 组件
│   │   │   └── FoodCategory.ets           // 美食组件
│   │   ├── model                          // 模型
│   │   │   └── FoodModelData.ets          // 美食数据
│   │   └── pages                          // 页面
│   │       └── PageFoodDetail.ets         // 美食详情页面
│   ├── feature_home/src/main/ets/
│   │   ├── components                     // 组件
│   │   │   └── HomeComponent.ets          // 首页组件
│   │   ├── model                          // 模型
│   │   │   └── TakeOutAddressInfo.ets     // 外卖地址数据
│   │   └── pages                          // 页面
│   │       ├── PageAddAddress.ets         // 新增外卖地址
│   │       └── PageTakeOut.ets            // 外卖地址列表
│   ├── feature_map/src/main/ets/
│   │   ├── utils                          // 工具类
│   │   │   └── MapUtil.ets                // 地图工具类
│   │   ├── model                          // 模型
│   │   │   └── ShopModelData.ets          // 店铺数据
│   │   └──pages                           // 页面
│   │       └── PageShopList.ets           // 店铺选择页面
│   ├── feature_mine/src/main/ets/
│   │   ├── components                     // 组件
│   │   │   └── MineComponent.ets          // 我的组件
│   │   └── model                          // 模型
│   │       └── MineConfig.ets             // 我的数据
│   └── feature_order/src/main/ets/
│       ├── components                     // 组件
│       │   └── PageOrderList.ets          // 订单组件
│       ├── model                          // 模型
│       │   └── OrderInfo.ets              // 订单数据
│       └── pages                          // 页面
│           └── PageOrderPreview.ets       // 订单预览页面
└── product
    └── phone/src/main/ets
       ├── food                            // 页面
       │   └──pages
       │      └── FoodCard.ets             // 卡片页面
       ├── pages                           // 页面
           ├── Index.ets                   // 首页
           └── Main.ets                    // 主页面
       ├── phoneability                    // 启动入口
       │   └── PhoneAbility.ets            // 手机启动入口
       └── phoneformability                // 卡片启动入口
           └── PhoneFormAbility.ets        // 手机卡片启动入口
```

#### 点餐代码实现

点餐并加入购物车中，核心代码位于feature/feature_food/src/main/ets/components/FoodCategory.ets：

```
@Builder
buyNumBuilder(foodDetail: FoodDetail) {
  if (this.buyFoods.get(foodDetail.id)) {
    Image($r('app.media.ic_public_remove'))
      .width(25).height(25).objectFit(ImageFit.Fill)
      .onClick(() => {
        let item = this.buyFoods.get(foodDetail.id);
        if (item) {
          if (item.buyNum > 1) {
            item.buyNum--;
            this.buyFoods.set(foodDetail.id, item);
            this.choosePrice = subtraction(this.choosePrice, foodDetail.price);
            if (this.choosePrice === 0) {
              this.chickShop = false;
            }
          } else if (item.buyNum === 1) {
            item.buyNum--;
            this.buyFoods.delete(foodDetail.id);
            this.choosePrice = subtraction(this.choosePrice, foodDetail.price);
            if (this.choosePrice === 0) {
              this.chickShop = false;
            }
          } else {
            // Prompt that the quantity cannot go below 0
          }
        }
      });
  }

  if (this.buyFoods.get(foodDetail.id)) {
    Text(this.buyFoods.get(foodDetail.id)?.buyNum + '').fontSize(16).margin({ left: 10, right: 10 });
  }

  Image($r('app.media.ic_public_add_norm'))
    .width(25).height(25).objectFit(ImageFit.Fill)
    .onClick(() => {
      this.choosePrice = addition(this.choosePrice, foodDetail.price);
      let item = this.buyFoods.get(foodDetail.id);
      if (item) {
        item.buyNum++;
        this.buyFoods.set(foodDetail.id, item);
      } else {
        foodDetail.buyNum = 1;
        this.buyFoods.set(foodDetail.id, foodDetail);
      }
    });
}
```

进行付款，并生成已完成订单，核心代码位于feature/feature_order/src/main/ets/pages/PageOrderPreview.ets：

```
.onClick(async () => {
  // Simulate payment
  this.enableLoading = true;

  setTimeout(() => {
    this.enableLoading = false;
    // Generate the order
    let key = Date.parse(new Date().toString()) + '';
    let value: OrderFoodItem[] = [];
    this.buyFoods.forEach((detail: FoodDetail) => {
      const item: OrderFoodItem = {
        id: detail.id,
        title: this.context.resourceManager.getStringSync(detail.title.id),
        desc: this.context.resourceManager.getStringSync(detail.desc.id),
        price: detail.price,
        pic: detail.pic,
        label: this.context.resourceManager.getStringSync(detail.label.id),
        buyNum: detail.buyNum
      };
      value.push(item);
    });
    Logger.info('key is :' + key);
    Logger.info('value is :' + JSON.stringify(value));

    let dataPreferences: preferences.Preferences | null =
      PreferenceUtil.getPreference(this.context, 'food.order');
    dataPreferences.putSync(key,
      JSON.stringify(new OrderDetail('FD' + key, this.choosePrice, this.orderType, this.chooseShop,
        this.chooseTakeOutAddr, key, OrderStatus.COMMITED, value)));
    dataPreferences.flush();

    // Clear the shopping cart
    this.choosePrice = 0;
    this.buyFoods.clear();

    // Navigate to the order page
    this.selectedIndex = 2;
    RouterModule.push({
      stackName: NavStackMap.MAIN_STACK,
      url: NavRouterMap.PAGE_MAIN,
      animateSwitch: AnimatedMap.ON,
    });

    PreferenceUtil.showToastMessage(ResourceUtil.getString('order_placed_success'), this.getUIContext());
  }, 2000);
});
```

#### 餐饮店地址选择

使用[Map Kit（地图服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/map-kit-guide)和[Location Kit（位置服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/location-kit)，加载地图，初始化请求附近的地点，匹配当前位置与最近的门店，核心代码位于feature/feature_map/src/main/ets/pages/PageShopList.ets：

```
aboutToAppear(): void {
  this.preChooseShop = this.chooseShop;

  // Initialize the request for nearby places
  this.shopList = getShopDetailList();
  let chooseShopDetail = getShopByName(this.chooseShop);
  this.latitude = chooseShopDetail ? chooseShopDetail.latitude : 0;
  this.longitude = chooseShopDetail ? chooseShopDetail.longitude : 0;
  let gcj02Position = MapUtil.convertToGcj02(this.latitude, this.longitude);

  // Map initialization parameters
  this.mapOptions = {
    position: {
      target: {
        latitude: gcj02Position.latitude,
        longitude: gcj02Position.longitude
      },
      zoom: 16,
    },
    myLocationControlsEnabled: true
  };

  this.callback = async (err, mapController) => {
    if (!err) {
      this.mapController = mapController;
      for (let i = 0; i < this.shopList.length; i++) {
        let gcj02Position = MapUtil.convertToGcj02(this.shopList[i].latitude, this.shopList[i].longitude);
        // Create a marker
        let markerOptions: mapCommon.MarkerOptions = {
          position: {
            latitude: gcj02Position.latitude,
            longitude: gcj02Position.longitude
          },
          rotation: 0,
          visible: true,
          zIndex: 0,
          alpha: 1,
          anchorU: 0.5,
          anchorV: 1,
          clickable: true,
          draggable: true,
          flat: false
        };
        this.mapController.addMarker(markerOptions);
      }
    }
  };
}
```

#### 示例代码

[在线点餐与订单管理应用案例示例代码](https://gitcode.com/scenario_samples/Food)
