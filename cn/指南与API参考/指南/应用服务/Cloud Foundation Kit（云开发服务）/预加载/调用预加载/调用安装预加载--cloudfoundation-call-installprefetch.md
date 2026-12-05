---
title: "调用安装预加载"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-call-installprefetch
fileName: cloudfoundation-call-installprefetch
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Cloud Foundation Kit（云开发服务） > 预加载 > 调用预加载"
updated: "2026-11-30 07:09:08"
---
# 调用安装预加载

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
3. 在EntryAbility.ets文件的onCreate中调用预加载实现类[PrefetchWrapper](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-prefetch-implementation-class#prefetchwrapper)的doInstallPrefetch方法。方法内部会调用[getPrefetchResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/cloudfoundation-cloudresprefetch#getprefetchresult)获取安装预加载缓存数据。
  - 安装预加载缓存数据，仅允许调用一次，被调用后将被销毁。
  - 应用安装开始时，系统会拉取安装预加载云侧数据并缓存到本地。
  ```
  PrefetchWrapper.getInstance().doInstallPrefetch();
  ```
  调用安装预加载过程中，可参考[FAQ](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-faq-5)定位预加载问题。
