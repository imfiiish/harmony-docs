---
title: "What should I do when the error message 'INSTALL_FAILED_APP_SOURCE_NOT_TRUSTED' is displayed while the hdc command is used to install a release HAP package on the device?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-package-structure-51
fileName: faqs-package-structure-51
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Package Structure"
updated: "2026-05-15 01:46:37"
---
# What should I do when the error message "INSTALL_FAILED_APP_SOURCE_NOT_TRUSTED" is displayed while the hdc command is used to install a release HAP package on the device?

**Symptom**

When the hdc command is used to install a release HAP package on the mobile phone, the error message "INSTALL_FAILED_APP_SOURCE_NOT_TRUSTED" is displayed.

**Solution**

The signing certificate issued by AppGallery Connect is intended only for application distribution and release, not for local installation. In addition, the signature center only issues profiles for pre-installed applications, and these profiles do not support local debugging or installation.

**Reference**

[Debugging Overview](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-debug-device)
