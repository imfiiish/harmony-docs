---
title: "If an App Is Updated on AppGallery After On-Demand Loading Succeeds, Does On-Demand Loading Need to Be Triggered Again?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appgallery-faq-35
fileName: appgallery-faq-35
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > FAQs About AppGallery Kit"
updated: "2026-12-02 11:49:22"
---
# If an App Is Updated on AppGallery After On-Demand Loading Succeeds, Does On-Demand Loading Need to Be Triggered Again?

No.

When an app is updated on AppGallery, all installed modules of the app will be updated, including the basic module and the installed dynamic module. However, if a user manually uninstalls an app and downloads it again from AppGallery, only the basic module will be downloaded. The dynamic module still needs to be installed through on-demand loading.
