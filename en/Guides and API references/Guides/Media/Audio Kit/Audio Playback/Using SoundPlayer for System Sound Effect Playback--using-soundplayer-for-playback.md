---
title: "Using SoundPlayer for System Sound Effect Playback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-soundplayer-for-playback
fileName: using-soundplayer-for-playback
lang: en
section: "Guides and API references > Guides > Media > Audio Kit > Audio Playback"
updated: "2026-12-02 11:47:46"
---
# Using SoundPlayer for System Sound Effect Playback

Starting from API version 23, system sound effect playback is supported.

**SoundPlayer** provides system sound effect playback functionality, which is suitable for camera prompt sounds, such as playing prompt sounds when starting to take a photo, starting to record a video, or ending a video recording.

#### Supported Sound Effect Types

The following table describes the supported [sound effect types](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-systemsoundmanager#systemsoundtype). Specific types like **systemSoundManager.SystemSoundType.PHOTO_SHUTTER** can be used as input parameters for the [load](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-multimedia-systemsoundplayer#load), [play](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-multimedia-systemsoundplayer#play), or [unload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-multimedia-systemsoundplayer#unload) methods.

| Sound Effect Type | Value | Description |
| --- | --- | --- |
| PHOTO_SHUTTER | 0 | Camera shutter sound. |
| VIDEO_RECORDING_BEGIN | 1 | Video recording start sound. |
| VIDEO_RECORDING_END | 2 | Video recording end sound. |

#### How to Develop

The examples in the following steps are code snippets. You can click the link at the bottom right of each to get the [complete sample](https://gitcode.com/openharmony/applications_app_samples/tree/master/code/DocsSample/Media/Audio/SystemSoundPlayer).

1. Before calling any of the **SystemSoundPlayer** APIs, you need to create an instance through [createSystemSoundPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-systemsoundmanager#systemsoundmanagercreatesystemsoundplayer).
  ```
  import { systemSoundManager } from '@kit.AudioKit';
  // ...
  
  // SystemSoundPlayer object
  let systemSoundPlayer: systemSoundManager.SystemSoundPlayer | null = null;
  
  // ...
    systemSoundManager.createSystemSoundPlayer().then((systemSoundPlayerInstance) => {
      console.info('Succeeded in creating the system sound player.');
      systemSoundPlayer = systemSoundPlayerInstance;
    }).catch((err: BusinessError) => {
      console.error(`Failed to create the system sound player. Code: ${err.code}, message: ${err.message}`);
    });
  ```
2. Call the [load](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-multimedia-systemsoundplayer#load) API to load the sound effect resource of a specified type.
  ```
  import { systemSoundManager } from '@kit.AudioKit';
  // ...
  
  // Sound effect type
  let systemSoundType: systemSoundManager.SystemSoundType = systemSoundManager.SystemSoundType.PHOTO_SHUTTER;
  
  // ...
    systemSoundPlayer?.load(systemSoundType).then(() => {
      console.info('Succeeded in calling the load method.');
    }).catch((err: BusinessError) => {
      console.error(`Failed to call the load method. Code: ${err.code}, message: ${err.message}`);
    });
  ```
3. Call the [play](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-multimedia-systemsoundplayer#play) API to play the loaded sound effect resource.
  ```
  import { systemSoundManager } from '@kit.AudioKit';
  // ...
  
  // Sound effect type
  let systemSoundType: systemSoundManager.SystemSoundType = systemSoundManager.SystemSoundType.PHOTO_SHUTTER;
  
  // ...
    systemSoundPlayer?.play(systemSoundType).then(() => {
      console.info('Succeeded in calling the play method.');
    }).catch((err: BusinessError) => {
      console.error(`Failed to call the play method. Code: ${err.code}, message: ${err.message}`);
    });
  ```
4. Call the [unload](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-multimedia-systemsoundplayer#unload) API to unload the sound effect resource.
  ```
  import { systemSoundManager } from '@kit.AudioKit';
  // ...
  
  // Sound effect type
  let systemSoundType: systemSoundManager.SystemSoundType = systemSoundManager.SystemSoundType.PHOTO_SHUTTER;
  
  // ...
    systemSoundPlayer?.unload(systemSoundType).then(() => {
      console.info('Succeeded in calling the unload method.');
    }).catch((err: BusinessError) => {
      console.error(`Failed to call the unload method. Code: ${err.code}, message: ${err.message}`);
    });
  ```
5. Call the [release](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-multimedia-systemsoundplayer#release) API to release the system sound effect player.
  ```
  systemSoundPlayer?.release().then(() => {
    console.info('Succeeded in calling the release method.');
  }).catch((err: BusinessError) => {
    console.error(`Failed to call the release method. Code: ${err.code}, message: ${err.message}`);
  });
  ```
