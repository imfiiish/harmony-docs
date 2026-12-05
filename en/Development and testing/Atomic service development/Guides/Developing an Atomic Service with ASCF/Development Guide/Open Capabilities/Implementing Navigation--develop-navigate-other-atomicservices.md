---
title: "Implementing Navigation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/develop-navigate-other-atomicservices
fileName: develop-navigate-other-atomicservices
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > Development Guide > Open Capabilities"
updated: "2026-11-19 02:50:15"
---
# Implementing Navigation

#### Navigating to an Atomic Service

You can use APIs provided by ASCF to navigate from an atomic service developed under ASCF to another atomic service. For details, please refer to [Navigation](https://developer.huawei.com/consumer/en/doc/atomic-ascf/apis-navigate).

Example:

```
has.navigateToAtomicService({
  appId: 'xxxx', // App ID of the target atomic service.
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
