---
title: "使用productViewManager.loadProduct拉起的应用商店页如何在其他地方监听"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-appgallery-53
fileName: faqs-appgallery-53
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 应用市场服务（AppGallery Kit）"
updated: "2026-10-27 03:02:34"
---
# 使用productViewManager.loadProduct拉起的应用商店页如何在其他地方监听

#### 问题现象

使用productViewManager.loadProduct拉起的应用商店页，通过uiObserver监听、window监听、UIContext.uiObserver监听，均无法收到page变化回调、window变化回调等回调，如何实现监听？

#### 背景知识

- productViewManager (应用市场推荐)：提供展示应用/元服务详情页、应用内快捷方式加桌的能力。
- 使用Emitter进行线程间通信：Emitter是一种作用在进程内的事件处理机制，为应用程序提供订阅事件、发布事件、取消事件订阅的能力。

#### 解决方案

[productViewManager.loadProduct](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-productviewmanager#productviewmanagerloadproduct)接口用于展示应用详情页，下载安装目标应用。使用Callback回调，在加载应用详情页面时作为入参用于接收加载过程中的状态变化，包括以下三种状态：

- onError：回调函数，接收应用详情页加载失败的错误码；
- onAppear：回调函数，当应用详情页成功打开时回调该方法；
- onDisappear：回调函数，当应用详情页关闭时回调该方法。

当其他地方需要监听通过productViewManager.loadProduct接口拉起的应用详情页的状态变化时，可以[使用Emitter进行线程间通信](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/itc-with-emitter)配合实现。

- 例如，当通过productViewManager.loadProduct拉起应用详情页面，触发onAppear回调，在该回调中，调用emitter.emit发送指定的事件，在其他地方通过emitter.on监听获取到应用详情页面拉起的事件。
