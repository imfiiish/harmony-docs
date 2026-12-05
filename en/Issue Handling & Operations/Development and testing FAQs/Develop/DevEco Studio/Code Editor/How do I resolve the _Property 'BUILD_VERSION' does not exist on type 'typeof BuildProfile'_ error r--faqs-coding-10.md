---
title: "How do I resolve the 'Property 'BUILD_VERSION' does not exist on type 'typeof BuildProfile'' error reported regarding BuildProfile during custom field building?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-coding-10
fileName: faqs-coding-10
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Code Editor"
updated: "2026-05-15 01:46:24"
---
# How do I resolve the "Property 'BUILD_VERSION' does not exist on type 'typeof BuildProfile'" error reported regarding BuildProfile during custom field building?

**Symptom**

The following error message is displayed regarding **BuildProfile** during project builds:

```
Property 'BUILD_VERSION' does not exist on type 'typeof BuildProfile'
```

**Solution**

After obtaining the build parameters and generating the **BuildProfile** class file, import the file in the HSP as follows:

```
import BuildProfile from '${packageName}/BuildProfile';
```

For details, see [Obtaining Build Parameters from Code](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-get-build-profile-para-guide#section195881502412).
