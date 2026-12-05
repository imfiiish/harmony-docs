---
title: "Audio/Video Casting"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avcastpicker
fileName: avcastpicker
lang: en
section: "Guides and API references > Guides > Media > AVSession Kit > Accessing Playback Control Self-Check > Checklist for Accessing Playback Control"
updated: "2026-12-02 11:48:03"
---
# Audio/Video Casting

For audio and video applications, the media controller provides a system-level entry to select a device for switching and casting, along with a unified projection component (named **AVCastPicker**) for audio and video output devices. By integrating this component, your application can cast audio and video resources to a remote device using either the Cast+ or DLNA protocol, both within the application itself and through the media controller. To ensure smooth integration with the component, the application must integrate the [basic playback control](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/basic-playback-control) capabilities based on the self-check requirements.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/DG0G-z75TnKCzdDJhaUhwQ/en-us_image_0000002828669857.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B4AD2A07ECA17EE01F633F005A7230B21C685002852EB6F0C4D79942EA438DC) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/6Zvl-g7HQtmRsydykaJN9w/en-us_image_0000002800269972.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=648043537BFD1759CEC5D0CFE8EF0CBB90909861E20FC331729AD291BCB66C89)

#### Basic Casting Capabilities

#### Cast+/DLNA Audio and Video Casting

**Self-verification focus**: Play audio and video resources that can be projected, and cast them to TV of a version later than 3.1 or DLNA-compatible devices. Check whether the casting process is normal and whether the remote playback can be controlled from the application and the media controller.

1. Check whether the picker is correctly displayed.
  If not, review the integration of the [basic playback control](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/basic-playback-control) capabilities based on the self-check requirements.
2. Once both devices are online, check whether the list of castable devices is displayed in the application and media controller.
  If no, check whether **setExtras({requireAbilityList: ['url-cast']})** is set. For details, see [AVCastPicker Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/distributed-playback-guide).
3. Check whether the target device plays the content correctly.
  If the peer device displays a black screen or does not display the playback content, the application checks whether the resource link is correctly set and correctly calls the **prepare** and **start** APIs. For details, see [AVCastPicker Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/distributed-playback-guide).
4. After casting, check whether the remote playback actions like play/pause, previous/next, progress control, and volume adjustment can be controlled in the media controller.
  The application registers necessary control instructions based on the actual features and the self-check table. For example, **on(type: 'playbackStateChange')** is used to listen to the playback pause instructions of the medial controller and remote devices. For details about the development of control instructions, see [AVCastPicker Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/distributed-playback-guide).

#### DRM Video Casting

**Self-check focus**: Play a DRM-protected video that can be cast to TV of a version later than 3.1 or a large-screen device that supports DRM hardware decoding, and check whether the casting process is normal.

#### Enhanced Casting Capabilities

#### Automatic Switching to Resource Casting

**Self-check focus**: After initiating wireless projection in Control Panel, play audio and video resources that can be cast in the application and check whether the application automatically transitions to resource casting mode (either via the Cast+ protocol or DLNA protocol).

Turn on wireless projection to cast mobile phones to large screens. After you open a video application on the mobile phones, the application should seamlessly switch to resource casting. For details, see [Automatic Switching to Resource Casting](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/distributed-playback-guide#automatic-switching-to-resource-casting).
