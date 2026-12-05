---
title: "调用全部预加载"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-call-install-and-periodic-prefetch
fileName: cloudfoundation-call-install-and-periodic-prefetch
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Cloud Foundation Kit（云开发服务） > 预加载 > 调用预加载"
updated: "2026-11-30 07:09:22"
---
# 调用全部预加载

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
3. 在EntryAbility.ets文件的onCreate中调用预加载实现类[PrefetchWrapper](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-prefetch-implementation-class#prefetchwrapper)的doPrefetch方法。应用安装后首次打开时，跳转应用详情页调用跳链安装预加载，跳转首页调用安装预加载；应用安装后非首次打开时，则调用周期性预加载。
  ```
  PrefetchWrapper.getInstance().doPrefetch();
  ```
