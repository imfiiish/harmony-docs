---
title: "Development on a Third-Party Platform"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/develop-third-party-development
fileName: develop-third-party-development
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > Development Guide > Platform Capability Adaptation"
updated: "2026-11-19 02:50:14"
---
# Development on a Third-Party Platform

ASCF may be supported by third-party platforms.

You can configure information in the **AppScope/ext.json** file. The third-party platform will automatically replace and package the configured parameters with different values, and generate the **ext** object into **ascf/ascf_src/extConfig.json**.

ASCF provides **has.getExtConfigSync** or **has.getExtConfig** (see [Third-Party Platform](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-third-party-platform)) to obtain the configuration information.

```
has.getExtConfig({
  success: (res) => {
    console.info('getExtConfig success', res);
  },
  fail: (err) => {
    console.error('getExtConfig fail', err);
  },
  complete: (res) => {
    console.info('getExtConfig complete', res);
  }
})
```
