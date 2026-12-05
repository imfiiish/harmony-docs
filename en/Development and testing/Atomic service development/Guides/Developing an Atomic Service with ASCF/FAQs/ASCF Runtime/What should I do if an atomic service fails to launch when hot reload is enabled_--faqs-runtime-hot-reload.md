---
title: "What should I do if an atomic service fails to launch when hot reload is enabled?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/faqs-runtime-hot-reload
fileName: faqs-runtime-hot-reload
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > FAQs > ASCF Runtime"
updated: "2026-11-19 02:50:14"
---
# What should I do if an atomic service fails to launch when hot reload is enabled?

**Symptom**

An atomic service fails to launch when hot reload is enabled. The error message is as follows:

```
msg:error: failed to install bundle. code:9568305 error: Failed to install the HAP or HSP because the dependent module does not exist.
```

**Possible causes**

The ASCF runtime version is outdated and fails to satisfy the minimum dependency version requirement.

**Solution**

Upgrade the ASCF runtime version to 1.0.10 or later. For details, see [Upgrading the ASCF Runtime Version of an Existing Project](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/ascf-plugin#upgrading-the-ascf-runtime-version-of-an-existing-project).
