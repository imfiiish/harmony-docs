---
title: "Why does playing a local video source immediately after adding it to the Video component fail?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-media-6
fileName: faqs-media-6
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Media Development > Audio and Video > Media"
updated: "2026-05-15 01:46:50"
---
# Why does playing a local video source immediately after adding it to the Video component fail?

There is a delay between loading the resource into the **Video** component and the video playing, as loading takes time. You are advised to write the logic to start playing into the **Video** component's **onPrepared** callback function, so that the video resource plays automatically once prepared.
