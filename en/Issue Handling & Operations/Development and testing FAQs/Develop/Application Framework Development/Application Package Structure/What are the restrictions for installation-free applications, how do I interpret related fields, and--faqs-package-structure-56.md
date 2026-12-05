---
title: "What are the restrictions for installation-free applications, how do I interpret related fields, and how do I carry out a self-test?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-package-structure-56
fileName: faqs-package-structure-56
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Package Structure"
updated: "2026-05-15 01:46:37"
---
# What are the restrictions for installation-free applications, how do I interpret related fields, and how do I carry out a self-test?

- Restriction: The combined size of all HAPs in an installation-free application must not exceed 10 MB. The size of each HAP file must not exceed 2 MB.
- DeliveryWithInstall: whether the module is installed together with the application when the application is downloaded and installed from AppGallery. This field can be set to false for the entry module. If it is set to True, the HAP file is included in the 10 MB limit.
- InstallationFree: whether the module supports the installation-free feature. If the entry module has installationFree set to true, then all feature modules must also have installationFree set to true.
- Self-test: Implement a service center to simulate the processing of installation-free requests.

**Reference**

[module.json5 Configuration File](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file)
