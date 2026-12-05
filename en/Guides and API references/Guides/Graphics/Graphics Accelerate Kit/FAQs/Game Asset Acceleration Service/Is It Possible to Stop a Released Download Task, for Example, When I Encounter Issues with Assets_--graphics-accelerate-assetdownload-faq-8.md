---
title: "Is It Possible to Stop a Released Download Task, for Example, When I Encounter Issues with Assets?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-faq-8
fileName: graphics-accelerate-assetdownload-faq-8
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > FAQs > Game Asset Acceleration Service"
updated: "2026-12-02 11:47:22"
---
# Is It Possible to Stop a Released Download Task, for Example, When I Encounter Issues with Assets?

Yes, of course.

If issues are discovered with assets after a download task is already released, you can stop the task in AppGallery Connect. For details, please refer to [Releasing a Download Task](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-assetdownload-release#releasing-a-download-task). For a stopped download task, the app's ExtensionAbility will not be started for background download after the game is installed, the major version is updated, or the device becomes idle.
