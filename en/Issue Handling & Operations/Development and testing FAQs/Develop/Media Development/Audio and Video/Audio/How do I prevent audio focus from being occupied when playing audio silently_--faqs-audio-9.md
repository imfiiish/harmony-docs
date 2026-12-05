---
title: "How do I prevent audio focus from being occupied when playing audio silently?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-audio-9
fileName: faqs-audio-9
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Media Development > Audio and Video > Audio"
updated: "2026-05-15 01:46:51"
---
# How do I prevent audio focus from being occupied when playing audio silently?

If an application plays audio (or video) in silent mode and wants to ensure that this does not interfere with other audio streams, it can delay requesting audio focus until the silent mode is turned off. To achieve this, you can use the following approaches depending on the audio playback development mode:

- For audio playback using AVPlayer (ArkTS), call the setMediaMuted function.
- For audio playback using AudioRenderer, call the setSilentModeAndMixWithOthers function.
- For audio playback using WebView, set the audio stream volume to 0 before playback. This allows the system to play the audio concurrently with other streams. Audio focus will be requested only when the audio stream is unmuted.
