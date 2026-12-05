---
title: "调用跳链安装预加载"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-call-chain-install-prefetch
fileName: cloudfoundation-call-chain-install-prefetch
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Cloud Foundation Kit（云开发服务） > 预加载 > 调用预加载"
updated: "2026-11-30 07:09:20"
---
# 调用跳链安装预加载

1. 导入相关模块。
  ```
  import { GlobalContext } from '../common/GlobalContext';
  import { AbilityConstant, UIAbility, Want } from '@kit.AbilityKit';
  import { PrefetchWrapper } from '../PrefetchUtil/PrefetchWrapper';
  ```
2. 初始化全局上下文。
  ```
  // 初始化全局上下文
  GlobalContext.initContext(this.context);
  ```
3. 在EntryAbility.ets文件的onCreate中调用预加载实现类[PrefetchWrapper](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-prefetch-implementation-class#prefetchwrapper)的doLinkPrefetch方法。方法内部会先调用[popDeferredLink](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/applinking-deferredlink-api#popdeferredlink)接口获取延迟链接，再调用[getPrefetchResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/cloudfoundation-cloudresprefetch#getprefetchresult)获取跳链安装预加载缓存数据。
  跳链安装预加载缓存的是应用详情页数据，仅允许调用一次，被调用后将被销毁。
  ```
  PrefetchWrapper.getInstance().doLinkPrefetch();
  ```
