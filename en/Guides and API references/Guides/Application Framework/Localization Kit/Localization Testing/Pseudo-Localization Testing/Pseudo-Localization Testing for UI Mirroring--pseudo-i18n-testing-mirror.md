---
title: "Pseudo-Localization Testing for UI Mirroring"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/pseudo-i18n-testing-mirror
fileName: pseudo-i18n-testing-mirror
lang: en
section: "Guides and API references > Guides > Application Framework > Localization Kit > Localization Testing > Pseudo-Localization Testing"
updated: "2026-12-02 11:50:47"
---
# Pseudo-Localization Testing for UI Mirroring

#### Application Scenario

The pseudo-localization testing for UI mirroring aims to check whether the text reading direction is correct. In some languages, the text is not read from left to right. For example, in Arabic, text is read from right to left.

#### Test Process

1. Switch to the target locale for pseudo-localization testing, for example, **ar-XB**.
  The **setSystemLanguage** API is a system API and needs to be called by the system applications. Once the target locale is successfully set, non-system applications can then perform pseudo-localization testing.
2. Traverse the applications to be tested.

#### **Test Item**

1. Check whether the UI layout, text direction, and control logic comply with the reading habit of the target locale. For details, see [UI Mirroring](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/i18n-ui-design#ui-mirroring).
2. Check whether related functions are normal.
