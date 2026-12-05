---
title: "跳转"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/develop-navigate-other-atomicservices
fileName: develop-navigate-other-atomicservices
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ASCF框架开发元服务 > 开发指南 > 开放能力"
updated: "2026-11-27 07:14:57"
---
# 跳转

#### 跳转到元服务

ASCF框架提供接口，允许ASCF框架下开发的元服务跳转到其他的元服务。详情请参考：[跳转](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/apis-navigate)。

示例：

```
has.navigateToAtomicService({
  appId: 'xxxx', // 目标元服务的AppID
  path: '',
  extraData: { data: 'extraData' },
  wantParam: { wantParam: 'wantParam' },
  success: () => {
    console.info('navigateToAtomicService success');
  },
  fail: (err) => {
    console.error('navigateToAtomicService fail', err);
  },
  complete: (res) => {
    console.info('navigateToAtomicService complete', res);
  }
});
```

#### 跳转到应用

元服务支持从元服务内跳转到应用。

可以使用[button](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/components-button)组件实现，步骤如下：

1. 设置属性open-type值为launchApp。
2. 根据需要打开的应用信息，设置属性app-bundle-name、app-module-name、app-ability-name、app-parameters。
3. 点击button组件。

即可从元服务跳转到指定应用。

当前元服务仅支持打开部分系统应用，否则会遭到系统生态管控拦截，提示应用无法打开。
