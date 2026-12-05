---
title: "If the App Restarts After a Module Is Loaded, Does the Module Remain Loaded? Is It Necessary to Re-initiate an On-Demand Loading Request?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-faq-29
fileName: store-faq-29
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > FAQs About AppGallery Kit"
updated: "2026-12-02 11:49:22"
---
# If the App Restarts After a Module Is Loaded, Does the Module Remain Loaded? Is It Necessary to Re-initiate an On-Demand Loading Request?

In this case, there is no need to re-initiate an on-demand loading request. On-demand loading is divided into two parts: (1) on-demand loading and installation; (2) dynamic import. As long as a module is downloaded and installed, the on-demand loading process is complete. Then the app will search for that module when it is running.
