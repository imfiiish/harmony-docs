---
title: "What is the difference between the files in el1 and el2?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-file-manager-14
fileName: faqs-local-file-manager-14
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local File Management"
updated: "2026-05-15 01:46:52"
---
# What is the difference between the files in **el1** and **el2**?

There are files of different encryption levels in **el1** and **el2**.

**el1** contains the data that can be accessed once the device starts.

**el2** contains the data that can be accessed only after at least one successful unlock operation (by PIN, fingerprint, or facial authentication, or password-free sign-in) upon the start of the device.

Unless otherwise required, application data is placed in the **el2** directory for security purposes. The data that needs to be accessed before the screen is unlocked (such as the clock, alarm, and wallpaper data) is placed in the **el1** directory.

For more information, see [Application Sandbox Directory and Application Sandbox Path](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory#application-sandbox-directory-and-application-sandbox-path).
