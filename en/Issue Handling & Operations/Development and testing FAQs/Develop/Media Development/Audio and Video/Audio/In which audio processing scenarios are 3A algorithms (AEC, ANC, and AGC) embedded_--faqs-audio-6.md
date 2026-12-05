---
title: "In which audio processing scenarios are 3A algorithms (AEC, ANC, and AGC) embedded?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-audio-6
fileName: faqs-audio-6
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Media Development > Audio and Video > Audio"
updated: "2026-05-15 01:46:50"
---
# In which audio processing scenarios are 3A algorithms (AEC, ANC, and AGC) embedded?

The 3A algorithm refers to three audio processing algorithms: Acoustic Echo Cancellation (AEC), Active Noise Control (ANC), and Automatic Gain Control (AGC).

The 3A processing is automatically enabled for the audio stream with the **STREAM_USAGE_VOICE_COMMUNICATION** configuration. In common recording scenarios, 3A is not enabled. It is enabled only for VoIP calls. You need to configure the corresponding **StreamUsage** type when playing audio streams.

**Reference**

[AudioCapturer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiocapturer)
