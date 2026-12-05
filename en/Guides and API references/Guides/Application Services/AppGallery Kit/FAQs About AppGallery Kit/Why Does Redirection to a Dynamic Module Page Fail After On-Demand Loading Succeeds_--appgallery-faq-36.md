---
title: "Why Does Redirection to a Dynamic Module Page Fail After On-Demand Loading Succeeds?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appgallery-faq-36
fileName: appgallery-faq-36
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > FAQs About AppGallery Kit"
updated: "2026-12-02 11:49:22"
---
# Why Does Redirection to a Dynamic Module Page Fail After On-Demand Loading Succeeds?

**Problem**

After on-demand loading succeeds, the service logic needs to navigate to a page in the dynamic module. However, when Navigation is used for cross-package routing, error code 100005 is returned.

**Possible causes**

Versions 6.0.2(22) and earlier do not support using Navigation for cross-package routing. Starting from version 6.1.0(23), [Navigation supports cross-package routing to pages in dynamically installed HSPs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-cross-package#system-routing-table). You are advised to check and upgrade the HarmonyOS version.
