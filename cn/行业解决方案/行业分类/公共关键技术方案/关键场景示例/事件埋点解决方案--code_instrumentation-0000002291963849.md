---
title: "事件埋点解决方案"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/code_instrumentation-0000002291963849
fileName: code_instrumentation-0000002291963849
lang: cn
section: "行业解决方案 > 行业分类 > 公共关键技术方案 > 关键场景示例"
updated: "2026-11-06 04:34:27"
---
# 事件埋点解决方案

#### 场景介绍

统计加载时间及次数常见于开发者（网站管理员）需要监控应用内各页面加载情况，提升网站性能。

本示例通过AOP代码插桩方法[Aspect](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-util#aspect11)实现对新闻图片加载时间和次数的统计，同时基于[@ohos.arkui.observer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-observer)实现对页面访问次数及页面访问时间的无感监听统计。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/xQmvOe2ESnutrFW1qoa8RQ/zh-cn_image_0000002809456017.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=E89FEF6581F8979FFFC587C834F85F5A60CEFD3FB898C47DC25C5582B594E8D3)

#### 实现思路

#### 图片加载统计（AOP插桩）

1. 功能页面aboutToAppear中通过实例方法instanceMethod加载图片，方法内部执行downloadNetworkImage发起网络请求，业务代码无感知。
  ```
  new DownloadImage().instanceMethod(this.url).then(async (pixelMap: image.PixelMap | undefined) => {
  // ...
  });
  ```
2. 通过addBefore对instanceMethod进行执行前插桩，记录调用前时间。
3. 通过addAfter对instanceMethod进行执行后插桩，记录执行后时间，累加单次耗时并统计调用次数，最后对目标类完成织入注册。
  ```
  function addTimePrinter(targetClass: Object, methodName: string, isStatic: boolean) {
    util.Aspect.addBefore(targetClass, methodName, isStatic, () => {
      begin = new Date().getTime();
    });
    util.Aspect.addAfter(targetClass, methodName, isStatic, (instance: Object, ret: number) => {
      count = 1;
      end = new Date().getTime();
      required = end - begin + required;
      return ret;
    });
  }
  
  addTimePrinter(DownloadImage, 'instanceMethod', false);
  ```

#### 页面访问埋点（无感监听）

EntryAbility创建窗口处调用PageTracingManager.getInstance().initPageTracing(uiContext)初始化无感监听，通过[@ohos.arkui.observer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkui-observer)监听navDestinationSwitch、navDestinationUpdate、routerPageUpdate事件，在页面Appear、Disappear、Shown、Hidden四个状态下处理页面访问次数增加及页面访问时间更新操作。

#### 数据持久化与展示

图片加载统计数据通过首选项（Preferences）持久化；页面访问统计数据以JSON快照形式异步持久化，应用重启后自动恢复。数据监测页（TracingResultPage）以卡片列表形式统一展现各页面的图片加载次数与耗时、访问次数与停留时长，进入页面时自动读取最新数据。

#### 环境准备

- 本示例基于DevEco Studio 26.0.0 Release版本进行编译运行。
- 本示例基于API Version 26 Release版本进行开发与验证。

#### 权限说明

获取网络权限：[ohos.permission.INTERNET](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/permissions-for-all#ohospermissioninternet)。

#### 工程目录

```
├──entry/src/main/ets                         // 代码区
│  ├──common
│  │  ├──CommonConstant.ets                   // 数据统计常量类
│  │  └──Constants.ets                        // 首页卡片、页签及图片地址常量
│  ├──component
│  │  ├──CommonComponent.ets                  // 通用新闻内容组件
│  │  └──ReUsePage.ets                        // 功能页面文章列表组件
│  ├──entryability
│  │  └──EntryAbility.ets                     // 程序入口类（初始化页面埋点监听）
│  ├──entrybackupability
│  │  └──EntryBackupAbility.ets
│  ├──model
│  │  ├──ArticleInfo.ets                      // 文章数据模型
│  │  ├──CardInfo.ets                         // 卡片数据模型
│  │  ├──ListOptionUtils.ets                  // 首选项键常量
│  │  ├──PageTracingModel.ets                 // 页面埋点数据模型
│  │  └──Tab.ets                              // 页签数据模型
│  ├──pages
│  │  ├──HeadlinePage.ets                     // 头条要闻
│  │  ├──HotTopicPage.ets                     // 热点专题
│  │  ├──MainPage.ets                         // 新闻主页
│  │  ├──NewsDetailPage.ets                   // 新闻详情页（页面埋点）
│  │  ├──PhotoNewsPage.ets                    // 图片新闻
│  │  ├──TracingResultPage.ets                // 数据监测页
│  │  └──VideoNewsPage.ets                    // 视频资讯
│  └──utils
│     ├──CustomInfoUtil.ets                   // 路由信息工具类
│     ├──DownloadUtils.ets                    // 图片加载
│     ├──GlobalContext.ets                    // 单例
│     ├──Logger.ets                           // 日志工具
│     ├──PageTracingManager.ets               // 页面埋点工具
│     ├──PhotoUtil.ets                        // 图片工具
│     └──PreferenceUtils.ets                  // 首选项
└──entry/src/main/resources                   // 应用资源目录
```

#### 参考文档

[@ohos.util（util工具函数）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-util)

[应用切面编程设计](https://developer.huawei.com/consumer/cn/doc/doccenter-architecture/bpta-application-aspect-programming-design)

#### 示例代码

[事件埋点解决方案示例代码](https://gitcode.com/scenario_samples/CodeInstrumentation)
