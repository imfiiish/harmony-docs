---
title: "How do I adapt audio focus?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-audio-13
fileName: faqs-audio-13
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Media Development > Audio and Video > Audio"
updated: "2026-11-11 07:46:01"
---
# How do I adapt audio focus?

To provide a seamless audio focus experience, applications should consider the following:

(1) Before starting playback or recording, applications must correctly specify **StreamUsage** or **SourceType** based on the audio usage.

(2) Applications should listen for audio focus events and take appropriate actions when receiving an InterruptEvent.

(3) For more control over audio focus, applications can use the AudioSession APIs to manage audio focus proactively.

**Reference**

[Introduction to Audio Focus and Audio Session](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-playback-concurrency)

[Audio Playback Interaction](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-playback-concurrency)
