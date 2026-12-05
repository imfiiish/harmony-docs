---
title: "How do I determine whether the current application is a debug package or a release package?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-package-structure-61
fileName: faqs-package-structure-61
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Package Structure"
updated: "2026-05-15 01:46:37"
---
# How do I determine whether the current application is a debug package or a release package?

During build, Hvigor generates the **BuildProfile** class, which can be used to obtain build parameters at runtime. **BuildProfile.BUILD_MODE_NAME** indicates the build mode, that is, a debug package. If the build mode is **debug**, the package is a debug package. If the build mode is **release**, the package is a release package.

**Reference**

[Obtaining Custom Build Parameters](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-get-build-profile-para-guide)
