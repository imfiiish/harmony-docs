---
title: "孕育健康应用案例"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/practice-health-app-architecture-v1-0000001938172424
fileName: practice-health-app-architecture-v1-0000001938172424
lang: cn
section: "行业解决方案 > 行业分类 > 儿童类行业解决方案"
updated: "2026-11-17 07:08:18"
---
# 孕育健康应用案例

#### 简介

本示例为孕育健康类应用的架构设计实践，覆盖健康咨询问答、健康日历记录、消息中心、社交互动圈、发帖编辑、帖子详情、启动闪屏页与应用设置等业务。

#### 应用布局

|  |  |
| --- | --- |
| 应用采用[Navigation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navigation)和[NavDestination](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-navdestination)构建单栈路由：入口页分发启动闪屏页与各子页面，主页由[Tabs](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-tabs)承载四个标签页，底部导航依次为“主页”、“记录”、“社圈”、“我的”，与四个功能模块一一对应。 **主页**：上部为站内信、搜索框与发帖按钮，下方依次为卡片、状态按钮和社圈帖子信息流，帖子流通过[LazyForEach](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-rendering-control-lazyforeach)懒加载；进入发帖页后用[TextArea](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textarea)编辑内容，并通过[Media Library Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/photoaccesshelper-overview)、[Camera Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-overview)调用系统相册与系统相机添加图片。**记录**：以[GridRow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridrow)、[GridCol](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-gridcol)定制的健康日历为核心，记录经期、孕期、育儿中的经期、产检日、体重身高、宝宝疫苗等信息，日历下方为可跳转的记录列表。**社圈**：以Tabs嵌入广场、问答、经验、活动四个模块，提供帖子信息流及评、赞、收藏能力，问答模块使用[WaterFlow](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-waterflow)瀑布流展示专家问答卡片。**我的**：提供设置与个人信息入口，包含用户信息页、应用设置页等子页面。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/Tsom2k6ZQvGndh0Bjg90Dg/zh-cn_image_0000002784839686.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=E97EBBD3E20063BF0F965B869D349B1ED08AFF3DD9CC93289B7477DDDF793E7B) |

#### 应用架构设计

#### 模块划分

根据行业应用的功能，按照高内聚、低耦合的原则，常见孕育健康互动类应用功能以及职责划分模块如下，开发者在实际设计过程中，可以根据模块的复杂程度实际情况再进一步细分：

| 模块名称 | 功能点 |
| --- | --- |
| 主页 | 站内信息、搜索框、发帖、卡片、状态按钮、社圈帖子信息流列表 |
| 记录 | 经期、孕期、育儿的经期、产检时间、宝宝体重/身高、疫苗本等信息记录 |
| 社圈 | 帖子信息流、评/赞/收藏功能、问答功能、活动等 |
| 我的 | 设置、个人信息、账号、昵称、模式切换等 |

#### 软件视图设计

应用分层模块类型划分指导，参见[分层模块化实践](https://developer.huawei.com/consumer/cn/doc/architecture-guides/practice-common-app-layered-v1-0000001916033058)。

- 产品定制层：本实践涉及一个手机端，包含页面框架、导航、手机设备独有资源等。
- 基础特性层：将“首页推荐”、“健康日历记录”、“社圈”、“我的”等功能模块设计为HAR包，被上层引用。
- 公共能力层：本实践将“应用路由”、“DFX”等基础公共模块打包为HAR包被上层业务特性引用。

**图1**软件视图 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/fMaxfhTkSZ6UUNtuHYw_cA/zh-cn_image_0000002814119485.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=2DBF376FD96F6B1D04A7DB84CECD398AD333D05CCE749F6625AF1043858E8342)

#### 逻辑视图设计

根据本应用功能的模块以及依赖，分解对基础服务以及三方的依赖，逻辑视图如下：

**图2**逻辑视图 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/tuKiL-D_T-6QorE1iyKewg/zh-cn_image_0000002785000312.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=810F02A97F8C374A070A50E2B65DF8AA3EA9BB909C965A94AD6AA650DFAAB663)

#### 公共关键技术方案

介绍行业应用通用的公共关键技术，详见[公共关键技术方案](https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/practice-common-app-architecture-v1_1-0000002317481234)。

#### 行业关键技术方案

#### 图文帖子信息流技术方案

**功能设计**

图文帖子信息流是孕育健康类行业常用的模块。常见页面路径：主页推荐->帖子。

**方案设计**

- 使用LazyForEach按需渲染帖子列表。
- 参考长列表加载性能优化最佳实践保障滑动加载性能，参考指导优化长列表加载慢丢帧问题。

**代码参考**

代码详情参见[图文帖子信息流代码实现](#section16402455175717)。

#### 健康记录日历技术方案

**功能设计**

健康记录日历是孕育健康类行业常用的模块。常见页面路径：主页->记录。

**方案设计**

- 使用GridRow、GridCol栅格组件绘制日历。
- 使用List与ListItem组合记录列表。

**代码参考**

代码详情参见[健康记录日历代码实现](#section13137143955811)。

#### 图文发帖技术方案

**功能设计**

图文发帖是孕育健康类行业社交常用的模块。常见页面路径：主页推荐->发帖。

**方案设计**

- 使用TextArea文本输入框编辑正文。
- 通过Media Library Kit的PhotoPickerComponent组件呈现系统相册图片，通过Camera Kit的cameraPicker调用系统相机。

**代码参考**

代码详情参见[图文发帖代码实现](#section9874164185915)。

#### 应用框架代码

本篇代码非应用的全量代码，只包括应用的部分框架代码。

**框架代码中帖子内容是本地数据，开发者根据应用的业务自行替换相应部分为端云交互数据**。

#### 代码运行环境

软件要求

- DevEco Studio版本：DevEco Studio 6.1.1 Release及以上。
- HarmonyOS SDK版本：HarmonyOS 6.1.1 Release SDK及以上。

硬件要求

- 设备类型：华为手机。
- HarmonyOS系统：HarmonyOS 6.1.1 Release及以上。

环境搭建

- 安装DevEco Studio，详情请参考工具概述。

#### 代码结构解读

工程由4个模块组成，模块设计与前文一致。

```
├── common/src/main/ets                         // 公共模块
│   ├── components
│   │   ├── ModelItem.ets                       // 模式卡片数据模型
│   │   ├── NavItem.ets                         // 可跳转列表项
│   │   ├── PageHeaderComp.ets                  // 子页面标题栏
│   │   ├── SerachInputComp.ets                 // 搜索框组件
│   │   ├── ToggleComp.ets                      // 是否切换开关
│   │   ├── TopicLabelComp.ets                  // 话题标签组件
│   │   └── TopicListItem.ets                   // 帖子列表项
│   ├── constants                               // 公共组件常量
│   │   └── CommonConstants.ets
│   ├── model
│   │   ├── CommentModel.ets                    // 评论数据模型
│   │   ├── FriendCircleModel.ets               // 帖子数据模型
│   │   └── LazyDataSource.ets                  // 懒加载数据源
│   ├── pages
│   │   └── FriendCircleDetailPage.ets          // 帖子详情页
│   └── utils
│       ├── BreakPointUtil.ets                  // 断点工具
│       ├── DropPostingPageUtil.ets             // 发帖权限与跳转工具
│       └── LoggerUtil.ets                      // 日志工具
├── entry/src/main/ets
│   ├── constants
│   │   └── Constants.ets
│   ├── entryability                            // 应用入口能力
│   │   └── EntryAbility.ets
│   └── pages
│       ├── EntryPage.ets                       // 入口页
│       ├── FlashScreenPage.ets                 // 启动闪屏页
│       └── TabPage.ets                         // 主Tab页
└── features
    ├── cloudCircle/src/main/ets                // 社圈
    │   ├── components
    │   │   ├── Activity.ets                    // 社圈活动
    │   │   ├── Experience.ets                  // 社圈经验
    │   │   ├── QAndA.ets                       // 社圈问答
    │   │   └── Square.ets                      // 社圈广场
    │   ├── constants                           // 社圈常量
    │   │   └── Constants.ets
    │   ├── model
    │   │   ├── ActivityModel.ets               // 活动数据模型
    │   │   └── QAndAModel.ets                  // 问答数据模型
    │   └── pages
    │       └── CloudCircle.ets                 // 社圈页
    ├── mine/src/main/ets                       // 我的/应用设置
    │   ├── constants                           // 我的/应用设置/常量
    │   │   └── Constants.ets
    │   ├── model
    │   │   └── UserModel.ets                   // 用户数据模型
    │   └── pages
    │       ├── MinePage.ets                    // 我的页
    │       ├── SettingPage.ets                 // 应用设置页
    │       └── UserInfoPage.ets                // 用户信息页
    ├── recommend/src/main/ets                  // 推荐
    │   ├── constants                           // 推荐/常量
    │   │   └── Constants.ets
    │   └── pages
    │       ├── MessagePage.ets                 // 消息中心页
    │       ├── PostingPage.ets                 // 发帖页
    │       └── RecommendPage.ets               // 推荐页
    └── record/src/main/ets                     // 健康日历记录
        ├── components
        │   └── CalendarComp.ets                // 定制日历组件
        ├── constants                           // 健康日历记录常量
        │   └── Constants.ets
        ├── model
        │   ├── CalendarModel.ets               // 日历数据模型
        │   ├── NavModel.ets                    // 记录列表数据模型
        │   └── SpecialDayModel.ets             // 特殊日期图例模型
        └── pages
            └── RecordPage.ets                  // 健康日历记录页
```

#### 图文帖子信息流代码实现

**实现流程**

帖子流按数据、容器、列表项三层实现：

- 数据层实现IDataSource接口，实现LazyDataSource类，数据变更时通过DataChangeListener通知框架刷新对应位置。
- 容器层用Scroll包裹Column，列表项交给LazyForEach渲染，进入可视区才创建、划出后回收。
- 列表项由TopicListItemComp绘制正文、图片以及评论、收藏等数据。

点赞、收藏等交互只修改@Observed数据对象的字段，由数据源触发局部刷新，不重建整个列表。

**核心代码**

```
LazyForEach(this.friendCircleList, (item: FriendCircleObj) => {
  Row() {
    TopicListItemComp({
      itemData: item,
      isTime: false,
      isCircle: true
    });
  }
  .backgroundColor(CommonConstants.WHITE_COLOR)
  .borderRadius(CommonConstants.FILLET);
});
```

#### 健康记录日历代码实现

**实现流程**

日历按数据、布局、样式三部分实现：

- 数据：getDayData按当前年月生成当月的CalendarData数组，并按经期、孕期、育儿分别标记经期、预测经期、排卵期、孕早中晚期与产后状态。
- 布局：GridRow列数取星期表长度，GridCol用offset补齐每月1日之前的空列，使日期与星期对齐。
- 样式：getFontColor按状态返回文字颜色，单元格背景与边框区分经期、预测经期与当前选中日期，PanGesture监听左右滑动切换月份。

**核心代码**

```
getDayData(year: number, month: number) {
  const currPattern = this.currPattern;
  // Assume that both the pregnancy date and the delivery date are the current date
  const nowDay = new Date(`${this.nowYear}-${this.nowMonth}-${this.nowDate}`).getTime();
  this.dayData = [];
  const dayNum = new Date(year, month, 0).getDate();
  for (let i = 1; i <= dayNum; i++) {
    const obj: CalendarData = {
      isMenes: false,
      isForecastMenes: false,
      isOvulation: false,
      isEarlyPregnancy: false,
      isMidPregnancy: false,
      isLatePregnancy: false,
      isParenting: false,
      date: i
    };
    if (currPattern === Constants.MENSES_NAME) { // Menstruation
      obj.isMenes = (this.nowYear === this.currYear && this.nowMonth === this.currMonth) ?
        Constants.MENSES_DATE.includes(i) : false;
      obj.isForecastMenes = Constants.FORECAST_MENSES_DATE.includes(i);
      obj.isOvulation = Constants.OVULATION_DATE.includes(i);
    }
    if (currPattern === Constants.PREGNANT_NAME) { // Pregnancy
      const thirteenTime = 13 * 7 * 24 * 60 * 60 * 1000; // 13 weeks in milliseconds
      const twentySevenTime = 27 * 7 * 24 * 60 * 60 * 1000; // 27 weeks in milliseconds
      const fortyTime = 40 * 7 * 24 * 60 * 60 * 1000; // 40 weeks in milliseconds
      const dValue = new Date(`${this.currYear}-${this.currMonth}-${i}`).getTime() - nowDay; // Difference
      if (dValue > 0 && dValue <= thirteenTime) { // Early pregnancy
        obj.isEarlyPregnancy = true;
      }
      if (dValue > thirteenTime && dValue <= twentySevenTime) { // Middle pregnancy
        obj.isMidPregnancy = true;
      }
      if (dValue > twentySevenTime && dValue <= fortyTime) { // Late pregnancy
        obj.isLatePregnancy = true;
      }
    }
    if (currPattern === Constants.PARENTING_NAME) { // Parenting
      obj.isParenting = new Date(`${this.currYear}-${this.currMonth}-${i}`).getTime() > nowDay;
    }
    this.dayData.push(obj);
  }
}
```

```
GridRow({
  columns: this.weeksList.length,
  gutter: CommonConstants.PADDING / 2
}) {
  ForEach(this.dayData, (item: CalendarData, index: number) => {
    GridCol({
      offset: index === 0 ? this.getOffsetColumn(new Date(`${this.currYear}-${this.currMonth}-01`)) : 0
    }) {
      // ...
    };
  });
}
```

#### 图文发帖代码实现

**实现流程**

发帖流程直接进入发帖页，正文与图片均在发帖页内编辑：

- 点击发帖按钮直接跳转发帖页，相册图片由PhotoPickerComponent呈现，无需申请媒体读权限。
- PhotoPickerComponent通过onSelect、onDeselect回调维护已选图片，选中结果在上方网格中预览，可单独移除。
- 点击组件相机图标，触发onItemClicked回调，执行pullCamera函数，通过cameraPicker调起系统相机，拍摄结果加入已选图片列表。

**核心代码**

```
PhotoPickerComponent({
  pickerOptions: this.pickerOptions,
  pickerController: this.pickerController,
  onSelect: (uri: string) => {
    this.addCheckedPicture(uri);
  },
  onDeselect: (uri: string) => {
    this.removeCheckedPicture(uri);
  },
  onItemClicked: (itemInfo: ItemInfo, clickType: ClickType): boolean => {
    if (itemInfo.itemType === ItemType.CAMERA && clickType === ClickType.SELECTED) {
      this.pullCamera();
      return true;
    }
    // Tap the thumbnail to select or deselect it, and update the check box of the picker in time
    if (itemInfo.itemType === ItemType.THUMBNAIL && itemInfo.uri) {
      if (clickType === ClickType.DESELECTED) {
        this.removeCheckedPicture(itemInfo.uri);
        return true;
      }
      if (this.checkedUri.length >= MAX_PICTURE_COUNT) {
        this.getUIContext().getPromptAction().showToast({
          message: $r('app.string.posting_picture_limit', MAX_PICTURE_COUNT)
        });
        return true;
      }
      this.addCheckedPicture(itemInfo.uri);
      this.syncCheckedPictures();
      return true;
    }
    return false;
  }
})
  .width(CommonConstants.FULL_WIDTH)
  .layoutWeight(1);
```

#### 示例代码

[孕育健康应用案例示例代码](https://gitcode.com/scenario_samples/MYDemo)
