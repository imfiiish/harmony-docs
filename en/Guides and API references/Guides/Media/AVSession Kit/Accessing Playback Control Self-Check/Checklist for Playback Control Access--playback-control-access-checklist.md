---
title: "Checklist for Playback Control Access"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/playback-control-access-checklist
fileName: playback-control-access-checklist
lang: en
section: "Guides and API references > Guides > Media > AVSession Kit > Accessing Playback Control Self-Check"
updated: "2026-12-02 11:47:31"
---
# Checklist for Playback Control Access

To access AVSession, adhere to the table below based on your application's specific use case, and conduct a self-check prior to application release to ensure a solid user experience.

If your application needs to play audio in the background or when the screen is locked, you need to [access AVSession](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avsession-access-scene). If your application only needs to play audio and video in the foreground, you can choose not to access AVSession.

#### Basic Playback Control: Playback Information

Applications are classified by type and must access to all mandatory items (marked with "√"). For optional items (marked with "-"), applications can access them as required.

For mandatory items, the application determines whether to access them based on the actual functions. Access is required if the application has a specific function; otherwise, it is unnecessary.

| Function | Music/Audiobook | Video | Live Streaming | Browser | News | VoIP |
| --- | --- | --- | --- | --- | --- | --- |
| [Media cover](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/basic-playback-control#media-cover) | √ | √ | √ | √ | √ | - |
| [Main title](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/basic-playback-control#main-title) | √ | √ | √ | √ | √ | - |
| [Progress and time](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/basic-playback-control#progress-and-time) | √ | √ | - | √ | √ | - |
| [Subtitle](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/basic-playback-control#subtitle) | √ | √ | √ | √ | √ | - |
| [Lyrics](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/basic-playback-control#lyrics) | √ | - | - | - | - | - |
| [Special media source ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/basic-playback-control#special-media-source-id) | - | - | - | - | - | - |

#### Basic Playback Control: Playback Control

Applications are classified by type and must access to all mandatory items (marked with "√"). For optional items (marked with "-"), applications can access them as required.

For mandatory items, the application determines whether to access them based on the actual functions. Access is required if the application has a specific function; otherwise, it is unnecessary.

| Function | Music/Audiobook | Video | Live Streaming | Browser | News | VoIP |
| --- | --- | --- | --- | --- | --- | --- |
| [Play/Pause](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/basic-playback-control#playpause) | √ | √ | √ | √ | √ | - |
| [Previous/Next](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/basic-playback-control#previousnext) | √ | √ | - | - | - | - |
| [Disabled button state](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/basic-playback-control#disabled-button-state) | √ | √ | √ | √ | √ | - |
| [Redirection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/basic-playback-control#redirection) | √ | √ | √ | √ | √ | - |
| [Favorites](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/basic-playback-control#favorites) | √ | - | - | - | - | - |
| [Loop mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/basic-playback-control#loop-mode) | √ | - | - | - | - | - |
| [Fast-forward/rewind](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/basic-playback-control#fast-forwardrewind) | - | √ | - | - | - | - |

#### Audio and Video Casting

Applications are classified by type and must access to all mandatory items (marked with "√"). For optional items (marked with "-"), applications can access them as required.

For mandatory items, the application determines whether to access them based on the actual functions. Access is required if the application has a specific function; otherwise, it is unnecessary.

| Function | Music/Audiobook | Video | Live Streaming | Browser | News | VoIP |
| --- | --- | --- | --- | --- | --- | --- |
| [Using the call device switching component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-switch-call-devices) | - | - | - | - | - | √ |
| [Cast+ audio and video casting](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avcastpicker#cast+dlna-audio-and-video-casting) | √ | √ | - | - | - | - |
| [DRM video projection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avcastpicker#drm-video-casting) | - | - | - | - | - | - |
| [DLNA audio and video casting](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avcastpicker#cast+dlna-audio-and-video-casting) | √ | √ | - | - | - | - |
| [Automatic switching to resource casting](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avcastpicker#automatic-switching-to-resource-casting) | - | - | - | - | - | - |
| [AVCastPicker development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/distributed-playback-guide) (sheet) | √ | √ | - | - | - | - |

#### Enhanced Playback Control

Applications are classified by type and must access to all mandatory items (marked with "√"). For optional items (marked with "-"), applications can access them as required.

For mandatory items, the application determines whether to access them based on the actual functions. Access is required if the application has a specific function; otherwise, it is unnecessary.

| Function | Music/Audiobook | Video | Live Streaming | Browser | News | VoIP |
| --- | --- | --- | --- | --- | --- | --- |
| [Instant cold start playback](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/quick-playback#instant-cold-start-playback) | √ | - | - | - | - | - |
| [Historical playlists](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/quick-playback#historicalrecommended-playlists) | √ | - | - | - | - | - |
| [Playlist recommendation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/quick-playback#historicalrecommended-playlists) | √ | - | - | - | - | - |
| [Unified volume component](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-avvolumepanel) | - | √ | - | - | - | - |

#### Sample Code

- [Basic Playback Control and Playback Control Enhancement](https://gitcode.com/HarmonyOS_Samples/media-provider) (sample project)
- [Call Device Switching Component](https://gitcode.com/HarmonyOS_Samples/avcastpicker-for-call) (sample project)
