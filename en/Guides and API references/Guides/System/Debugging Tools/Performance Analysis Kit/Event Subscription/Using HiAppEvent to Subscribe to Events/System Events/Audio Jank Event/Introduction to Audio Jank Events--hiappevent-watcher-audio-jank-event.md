---
title: "Introduction to Audio Jank Events"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-audio-jank-event
fileName: hiappevent-watcher-audio-jank-event
lang: en
section: "Guides and API references > Guides > System > Debugging Tools > Performance Analysis Kit > Event Subscription > Using HiAppEvent to Subscribe to Events > System Events > Audio Jank Event"
updated: "2026-12-02 11:53:34"
---
# Introduction to Audio Jank Events

#### Introduction

From API version 21, the audio jank event can be subscribed to. The audio jank event refers to the audio playback stuttering caused by audio stream stuttering. The audio jank event can be caused by either an application process or system issues. When audio data is not received for a long time, the audio jank event is generated and a HiAppEvent log is generated for application developers to analyze. For details about how to use HiAppEvent to subscribe to the audio jank event, see the following documents:

- [Subscribing to Audio Jank Events (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-audio-jank-event-arkts)
- [Subscribing to Audio Jank Events (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-audio-jank-event-c)

Audio jank events cannot be subscribed to using HiAppEvent in [app clone](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-clone), [input method app](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/inputmethod-application-guide), or atomic service scenarios.

#### Detection Principle

- **Application stuttering**: The system checks whether the audio jank is caused by **an application process issue** by detecting whether the timeout exception occurs when the application writes audio data to the shared buffer of the audio engine. When the application does not pass audio data within 120 ms, the audio jank event is reported.
- **System stuttering**: The system checks whether the audio jank is caused by **a system process issue** by detecting whether the timeout exception occurs when the audio engine periodically processes data. When the audio engine processing duration reaches 200 ms, the audio jank event is reported.

#### params

| Name | Type | Description |
| --- | --- | --- |
| time | number | Time when the audio jank event is generated, in milliseconds. |
| bundle_version | string | Name of the audio jank app version. |
| bundle_name | string | Package name of the audio jank app. |
| max | number | Audio jank frame loss duration, in ms. |
| happen_time | number | Start time of audio jank frame loss, in ms. |
| fault_type | string | Fault type. "application" indicates application stuttering. "system" indicates system stuttering. |
