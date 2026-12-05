---
title: "In the On-Demand Loading Scenario, Can a User Uninstall a Specified Module That Has Been Loaded and Initiate a Request Again?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-faq-30
fileName: store-faq-30
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > FAQs About AppGallery Kit"
updated: "2026-12-02 11:49:22"
---
# In the On-Demand Loading Scenario, Can a User Uninstall a Specified Module That Has Been Loaded and Initiate a Request Again?

Yes, the user can uninstall a specified module, and the app can call the [fetchModules](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-moduleinstallmanager#moduleinstallmanagerfetchmodules) API again to initiate another on-demand loading request.

After uninstalling the specified module of the specified app using the **hdc** command, for example, **hdc shell bm uninstall -n com.xxxx.instantdownloaddemo -m modulelibName**, the user can re-initiate a request.
