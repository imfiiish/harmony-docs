---
title: "Can I Only Access the Download ExtensionAbility Without Rewriting the Download Logic or Middleware in the Game Engine?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-faq-6
fileName: graphics-accelerate-assetdownload-faq-6
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > FAQs > Game Asset Acceleration Service"
updated: "2026-12-02 11:47:21"
---
# Can I Only Access the Download ExtensionAbility Without Rewriting the Download Logic or Middleware in the Game Engine?

Yes. Only accessing the download ExtensionAbility is allowed.

However, it is recommended that you use [removeAllAssetDownloadTasks](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-assetdownloadmanager#assetdownloadmanagerremoveallassetdownloadtasks) to remove all download tasks from the system when the app starts running in the foreground. Download tasks that have been completed can be reused to avoid repeated download. For unfinished download tasks, you are advised to use the app's own downloader for redownload.
