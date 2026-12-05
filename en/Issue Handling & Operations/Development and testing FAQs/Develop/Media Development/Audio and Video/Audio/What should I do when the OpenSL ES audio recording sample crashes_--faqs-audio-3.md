---
title: "What should I do when the OpenSL ES audio recording sample crashes?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-audio-3
fileName: faqs-audio-3
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Media Development > Audio and Video > Audio"
updated: "2026-05-15 01:46:48"
---
# What should I do when the OpenSL ES audio recording sample crashes?

**Symptom**

The OpenSL ES audio recording API fails to be called. Consequently, the program breaks down. The error log information is as follows:

08-06 00:39:20.042 5198-5219/? E C02b00/AudioFramework: [audio_service_client.cpp] Client doesn't have MICROPHONE permission

**Solution**

You must apply for the **ohos.permission.MICROPHONE** permission. For details, please refer to [Open user_grant Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all-user).
