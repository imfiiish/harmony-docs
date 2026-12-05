---
title: "Media Development at a Glance"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/multimedia-development-overview
fileName: multimedia-development-overview
lang: en
section: "Guides and API references > Guides > Media"
updated: "2026-12-02 11:47:24"
---
# Media Development at a Glance

HarmonyOS offers a comprehensive suite of open media capabilities, enabling you to efficiently develop popular media applications for everyday use cases, with excellent performance.

#### Media Subsystem Architecture

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/FoTDTuNiR7-i8Wo057VLHA/en-us_image_0000002828549875.png?HW-CC-KV=V1&HW-CC-Date=20261205T130445Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE760D961BA5B4A3DC7F95525009A06766CAFB1F11A31A77E7FF3421963CC8F4)

The media subsystem provides the capability of processing users' visual and auditory information. For example, it can be used to collect, encode, store, decode, and play audio and video information. Based on the type of media information to process, the media subsystem is usually divided into different modules, including audio, video, and image modules.

For application development, the media subsystem provides APIs for developing audio/video, gallery, and camera applications. For device development, it offers adaptation and acceleration features to support various hardware chips. At the core, it provides essential media features and management mechanisms in the form of services.

- Audio Kit: provides scenario-specific audio playback and recording APIs, helping you quickly implement high-definition audio capture and immersive playback.
- AVCodec Kit: provides fundamental capabilities such as audio/video encoding and decoding, media file multiplexing and demultiplexing, and media data input.
- AVSession Kit: delivers system-level control for audio and video, managing all media-related activities across the system.
- Camera Kit: provides scenario-specific camera control APIs to implement features such as image preview, photo capture, and video recording.
- DRM Kit: supports decryption of DRM-protected audio and video content, and offers device certificate management, license handling, and content decryption.
- Image Kit: delivers comprehensive image processing capabilities, including decoding, encoding, editing, metadata processing, and image receiving.
- Media Kit: provides features such as end-to-end playback of raw media resources, audio and video recording, screen capture, metadata and thumbnail extraction, and video transcoding.
- Media Library Kit: provides the capability of managing albums and media files, including images and videos.
- Ringtone Kit: provides the ringtone setting feature, offering users a simple, consistent, secure, and high-quality ringtone setting experience.
- Scan Kit: offers system-level scanning capabilities for barcodes and QR codes.

#### Media Application Development Overview

#### Camera Preview

Camera preview refers to the real-time display of images after the camera is activated, typically used before capturing photos or recording videos.

**Guide**

- [Preview (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-preview)
- [Dual-Channel Preview (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-dual-channel-preview)
- [Dynamically Adjusting the Preview Frame Rate (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-framerate)
- [Adjusting Camera Rotation Angles (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-rotation-angle-adaptation)
- [Preview (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native-camera-preview)
- [Secondary Processing of Preview Streams (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native-camera-preview-imagereceiver)
- [Dynamically Adjusting the Preview Frame Rate (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-setframerate-native)

**API Reference**

- ArkTS APIs: [camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-camera)
- C APIs: [OH_Camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera)

**Best Practices**

- Solution to Screen Artifacts During Camera Preview

#### Photo Capture

Photo capture is one of the most essential functions of a camera. Camera Kit supports multiple shooting modes, allowing you to directly launch the system camera to take photos, use preconfigured settings to simplify application development, or build a professional camera application using open APIs.

**Guide**

- [Using the System Camera to Take Photos and Record Videos (CameraPicker)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-picker)
- [Photo Capture (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-shooting)
- [Deferred Photo Delivery (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-deferred-capture)
- [Moving Photos (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-moving-photo)
- [Using Camera Preconfiguration (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-preconfig)
- [HDR Vivid Photo Capture (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-hdr-shooting)
- [Adjusting Camera Rotation Angles (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-rotation-angle-adaptation)
- [Photo Capture (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native-camera-shooting)
- [Deferred Photo Delivery (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native-camera-deferred-capture)
- [Using Camera Preconfiguration (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-preconfig-native)

**API Reference**

- ArkTS APIs: [camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-camera)
- ArkTS components: [cameraPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-camerapicker)
- C APIs: [OH_Camera](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-camera)

**Best Practices**

- Optimizing Deferred Photo Delivery

**Samples**

- [Starting the System Camera](https://gitcode.com/HarmonyOS_Samples/camera-picker)
- [Collecting and Saving Camera Data](https://gitcode.com/HarmonyOS_Samples/camera)
- [Collecting and Saving Camera Data (C++)](https://gitcode.com/HarmonyOS_Samples/camera-data-collection)

#### Video Playback

AVPlayer provides integrated playback capabilities and supports a wide range of audio and video formats and streaming protocols. With AVPlayer, applications can perform basic playback controls and deliver an enhanced audiovisual experience through features such as subtitle support, picture-in-picture mode, custom UI components, and content copyright protection.

**Guide**

- [Introduction to AVPlayer (Including Supported Formats and Protocols)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/media-kit-intro#avplayer)
- [Using AVPlayer to Play Videos (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-playback)
- [Using AVPlayer to Set Playback URLs (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/playback-url-setting-method)
- [Using AVPlayer to Play Streaming Media (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/streaming-media-playback-development-guide)
- [Using AVPlayer to Add External Subtitles to Videos (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-subtitle)
- [Using AVPlayer to Play Videos (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-ndk-avplayer-for-video-playback)
- [HDR Vivid Video Playback](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hdr-vivid-video-player)
- [Accessing Background Tasks Kit for Background Playback](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/continuous-task)
- [Accessing AVSession](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avsession-access-scene)
- [Using AVPlayer to Play DRM Content (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/drm-avplayer-arkts-integration)
- [Video Transcoding (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/media-transcoder-arkts)
- [Using PiP in Applications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/window-pipwindow)

**API Reference**

- ArkTS APIs: [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer)
- C APIs: [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer)

**Best Practices**

- [Minimizing Stuttering in Online Video Playback](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/online-video-playback-lags-optimize)
- [A/V Synchronization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-video-synchronization)
- [Obtaining Video Thumbnails Using System Capabilities](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-thumbnail-system)

**Samples**

- [Video Playback Using AVPlayer](https://gitcode.com/HarmonyOS_Samples/video-play)
- [Playing While Caching](https://gitcode.com/HarmonyOS_Samples/video-cache)
- [Video Player](https://gitcode.com/HarmonyOS_Samples/video-player)
- [Obtaining Video Thumbnails Using System Capabilities](https://gitcode.com/HarmonyOS_Samples/VideoThumbnail)
- [Smooth Switching of Short Videos](https://gitcode.com/HarmonyOS_Samples/SmoothSwitchShortVideos)
- [Synchronous Audio and Video Playback](https://gitcode.com/HarmonyOS_Samples/AudioToVideoSync)

**Design Experience**

- [Audio Control Panel](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/broadcasting-control-0000001957017133)
- [PiP](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/pip-0000001927422624)

#### Video Recording

AVRecorder enables audio and video recording, whereas AVScreenCapture supports screen capture with multi-source input and flexible configuration options, helping you easily implement recording functionality.

**Guide**

- [Introduction to AVRecorder (Including Formats Supported)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/media-kit-intro#avrecorder)
- [Using AVRecorder to Record Videos (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-recording)
- [Introduction to AVScreenCapture (Including Formats Supported)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/media-kit-intro#avscreencapture)
- [Using AVScreenCaptureRecorder to Record Screens and Save Them to Files (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-avscreencapture-arkts)
- [Using AVScreenCapture to Capture Screens and Obtain Streams (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-avscreencapture-for-buffer)
- [Using AVScreenCapture to Capture Screens and Write Them to Files (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-avscreencapture-for-file)
- [HDR Vivid Camera Recording](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-hdr-recording)
- [HDR Vivid Video Recording](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hdr-vivid-video-recorder)
- [Using Camera Kit for Video Recording (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-recording)

**API Reference**

- ArkTS APIs: [AVRecorder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder)
- C APIs: [AVRecorder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avrecorder)
- ArkTS APIs: [AVScreenCaptureRecorder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avscreencapturerecorder)
- C APIs: [AVScreenCapture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture)

**Samples**

- Video Recording Using Camera Kit and AVRecorder

#### Video Casting

With the media controller, users can seamlessly cast audio and video to other HarmonyOS devices. For example, they can continue playback on a 2-in-1 device after starting it on a smartphone.

**Guide**

- [Using the Call Device Switching Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-switch-call-devices)
- [AVCastPicker Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/distributed-playback-guide)
- [Extended Screen Casting Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avsession-extended-screen)

**API Reference**

- ArkTS APIs: [avsession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-avsession)
- ArkTS components: [AVCastPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-avcastpicker)

**Samples**

- Video Casting

#### Audio Playback

You can use AVPlayer to play media resources, such as MP4, MP3, MKV, and MPEG-TS files, or use AudioRenderer to play raw PCM audio data.

**AVPlayer Guide**

- [Using AVPlayer to Play Audio (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-avplayer-for-playback)
- [Using AVPlayer to Set Playback URLs (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/playback-url-setting-method)
- [Using AVPlayer to Play Streaming Media (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/streaming-media-playback-development-guide)
- [Using SoundPool to Play Short Sounds (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-soundpool-for-playback)
- [Using AVPlayer to Play Audio (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-ndk-avplayer-for-playback)

**AVPlayer API Reference**

- ArkTS APIs: [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer)
- C APIs: [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer)

**AudioRenderer Guide**

- [Using AudioRenderer for Audio Playback](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-audiorenderer-for-playback)
- [Responding to Audio Output Device Changes](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-output-device-change)
- [Using OHAudio for Audio Playback (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-ohaudio-for-playback)
- [Using AudioHaptic for Audio-Haptic Playback](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-audiohaptic-for-playback)

**AudioRenderer API Reference**

- ArkTS APIs: [AudioRenderer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer)
- ArkTS APIs: [audioHaptic](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-audiohaptic)
- C APIs: [OHAudio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio)

**General Guide**

- [Accessing Background Tasks Kit for Background Playback](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/continuous-task)
- [Accessing AVSession](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avsession-access-scene)
- [Accessing Playback Control Self-Check](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/playback-control-access-selfcheck)
- [Choosing the Right Playback Stream Type](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-right-streamusage-for-playback)
- [Introduction to Audio Focus and Audio Sessions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-playback-concurrency)
- [Using AudioSession to Manage Audio Focus (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-session-management)
- [Using AudioSession to Manage Audio Focus (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-ohaudio-for-session)

**Best Practices**

- Audio Focus Management

**Samples**

- [AVSession Provider](https://gitcode.com/HarmonyOS_Samples/media-provider)
- [Low-Latency Audio Recording and Playback](https://gitcode.com/HarmonyOS_Samples/audio-native)

**Design Experience**

- Audio Control Panel

#### Audio Capture

AudioCapture provides audio capture capabilities, enabling you to obtain raw PCM data.

**Guide**

- [Using AudioCapturer for Audio Recording](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-audiocapturer-for-recording)
- [Using OHAudio for Audio Recording (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-ohaudio-for-recording)

**API Reference**

- ArkTS APIs: [AudioCapturer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiocapturer)
- C APIs: [OHAudio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio)

**Samples**

- Low-Latency Audio Recording and Playback

#### Audio Recording

AVRecorder provides the audio recording capability to help you record pure audio files.

**Guide**

- Using AVRecorder to Record Audio (ArkTS)

**API Reference**

- ArkTS APIs: [AVRecorder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder)
- C APIs: [AVRecorder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avrecorder)

#### Media Resource Selection and Saving

**Guide**

- [Selecting Media Assets Using Picker](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-photoviewpicker)
- [Accessing Images/Videos Using PhotoPickerComponent](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/component-guidelines-photoviewpicker)
- [Saving Media Assets](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-savebutton)

**API Reference**

- ArkTS APIs: [photoAccessHelper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-photoaccesshelper)
- ArkTS components: [AlbumPickerComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-albumpickercomponent)
- ArkTS components: [PhotoPickerComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-photopickercomponent)
- ArkTS components: [RecentPhotoComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-recentphotocomponent)

**Best Practices**

- Obtaining and Storing Images

**Samples**

- [Obtaining and Saving an Image](https://gitcode.com/HarmonyOS_Samples/ImageGetAndSave)
- [Implementing Image Recommendation with PhotoPicker](https://gitcode.com/HarmonyOS_Samples/SmartPhotoPicker)

#### Privacy and Security

During media application development, access to personal data (such as photos, videos, and audio files) and device resources (like the camera or microphone) is often required. These resources are protected by the system. To use them, applications must either use **Picker** or request corresponding permissions.

**Accessing Personal Data**

- [Selecting Media Assets Using Picker](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-photoviewpicker)
- [Saving Media Assets](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-savebutton)
- [Selecting Audio Clips](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/select-user-file#selecting-audio-clips)
- [Saving Audio Clips](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/save-user-file#saving-audio-clips)

If an application needs to clone, back up, or synchronize image or video files, it may [request restricted permissions to read from and write to the media library](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-preparation#requesting-permissions).

**Accessing Device Data**

ohos.permission.MICROPHONE, ohos.permission.CAMERA, and ohos.permission.MEDIA_LOCATION are all user-granted permissions. For details on how to apply for them, see [Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/request-user-authorization).

#### More Resources

**Audio Kit**

| Category | Resource Link |
| --- | --- |
| Audio focus | - Guide: [Choosing the Right Playback Stream Type](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-right-streamusage-for-playback) - Guide: [Introduction to Audio Focus and Audio Sessions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-playback-concurrency) - ArkTS API reference: [AudioSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiosessionmanager) - ArkTS API reference: [StreamUsage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#streamusage) |
| Audio call | - Guide: [Using AudioRenderer to Play the Peer Voice](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-call-development#using-audiorenderer-to-play-the-peer-voice) - Guide: [Using AudioCapturer to Record the Local Voice](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-call-development#using-audiocapturer-to-record-the-local-voice) |
| More | [Audio Kit Development Guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-kit) [Audio Kit API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/audio-api) |

**AVCodec Kit**

| Category | Resource Link |
| --- | --- |
| Audio codec | - Guide: [Audio Encoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-encoding) - Guide: [Audio Decoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-decoding) - Samples: [AudioEncoder](https://gitcode.com/HarmonyOS_Samples/AVCodecVideo/blob/master/entry/src/main/cpp/capbilities/AudioEncoder.cpp) - Samples: [AudioDecoder](https://gitcode.com/HarmonyOS_Samples/AVCodecVideo/blob/master/entry/src/main/cpp/capbilities/AudioDecoder.cpp) - C API reference: [AudioCodec](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-audiocodec-h) |
| Video codec | - Guide: [Video Encoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-encoding) - Samples: [VideoEncoder](https://gitcode.com/openharmony/applications_app_samples/blob/master/code/BasicFeature/Media/AVCodec/entry/src/main/cpp/capbilities/video_encoder.cpp) - C API reference: [VideoEncoder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-videoencoder-h) - Guide: [Video Decoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-decoding) - Samples: [VideoDecoder](https://gitcode.com/openharmony/applications_app_samples/blob/master/code/BasicFeature/Media/AVCodec/entry/src/main/cpp/capbilities/video_decoder.cpp) - C API reference: [VideoDecoder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-videodecoder-h) |
| More | [AVCodec Kit Development Guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avcodec-kit) [AVCodec Kit API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/avcodec-api) |

**AVSession Kit**

| Category | Resource Link |
| --- | --- |
| Local AVSession | - ArkTS API reference: [AVSession Management](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-avsession) - Guide: [Accessing AVSession](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avsession-access-scene) - Samples: [AVSession Provider](https://gitcode.com/HarmonyOS_Samples/media-provider) |
| More | [AVSession Kit Development Guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avsession-kit) [AVSession Kit API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/avsession-api) |

**Camera Kit**

| Category | Resource Link |
| --- | --- |
| Video recording | - ArkTS API reference: [Camera Management](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-camera) - Guide: [Video Recording (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-recording) - Guide: [Video Recording (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native-camera-recording) - Practices: [Video Recording Practices (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-recording-case) |
| Secure mode camera | - ArkTS API reference: [SecureSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-securesession) - Guide: [Secure Mode Camera (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-secure-photo) |
| More | [Camera Kit Development Guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-kit) [Camera Kit API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/camera-api) |

**DRM Kit**

| Category | Resource Link |
| --- | --- |
| Using AVPlayer to play DRM content | - ArkTS API reference: [DRM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-drm) - Guide: [DRM Development (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/drm-arkts-dev-guide) - Practices: [Using AVPlayer to Play DRM Content (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/drm-avplayer-arkts-integration) |
| Using AVCodec to play DRM content | - C API reference: [Drm (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm) - Guide: [DRM Development (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/drm-c-dev-guide) - Practices: [Using AVCodec to Play DRM Content (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/drm-avcodec-integration) |
| More | [DRM Kit Development Guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/drm-kit) [DRM Kit API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/drm-api) |

**Image Kit**

| Category | Resource Link |
| --- | --- |
| Image decoding | Decodes images in HEIF, JPEG, PNG, WebP, GIF, BMP, SVG, ICO, and DNG formats. - ArkTS guide: [Using ImageSource to Decode Images](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-decoding) - C/C++ guide: [Using Image_NativeModule to Decode Images](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-source-c) Allocates memory for decoding images, optimizing the decoding efficiency. - ArkTS guide: [Allocating Memory for Image Decoding (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-allocator-type) - C/C++ guide: [Allocating Memory for Image Decoding (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-allocator-type-c) |
| Image encoding | Encodes images in HEIF, JPEG, PNG, WebP, and GIF formats. - ArkTS guide: [Using ImagePacker to Encode Images](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-encoding) - C/C++ guide: [Using Image_NativeModule to Encode Images](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-packer-c) |
| Image receiving | Receives and processes images as a consumer. - ArkTS guide: [Using ImageReceiver to Receive Images](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-receiver) - C/C++ guide: [Using Image_NativeModule to Receive Images](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-receiver-c) |
| Image editing and processing | Supports image transformations such as cropping, scaling, translation, rotation, flipping, and opacity setting, and PixelMap operations such as pixel data writing to specific regions of an image. - ArkTS guide: [Using PixelMap to Transform Images](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-transformation) - ArkTS guide: [Using PixelMap for PixelMap Operations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-pixelmap-operation) - C/C++ guide: [Using Image_NativeModule for PixelMap Operations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/pixelmap-c) Reads and edits EXIF information of images. - ArkTS guide: [Editing EXIF Data](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-tool) - C/C++ guide: [Using Image_NativeModule to Edit EXIF Data](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-tool-c) Adds personalized filters to images. - C/C++: [Using ImageEffect to Edit Images](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-effect-guidelines) Enhances image clarity, converts color spaces, and converts HDR effects. - C/C++ guide: [Scaling Images](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-scaling) - C/C++ guide: [Color Space Conversion for Images](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-csc) - C/C++ guide: [Dynamic Metadata Generation for Images](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-dynamic-metadata-generation) - C/C++ guide: [Converting HDR Images from Single-Layer to Dual-Layer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hdr-single-to-dual) - C/C++ guide: [Converting HDR Images from Dual-Layer to Single-Layer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hdr-dual-to-single) |
| More | [Image Kit Development Guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-kit) [Image Kit API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/image-api) |

**Media Kit**

| Category | Resource Link |
| --- | --- |
| Video transcoding | - ArkTS API reference: [AVTranscoder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avtranscoder) - Guide: [Using AVTranscoder to Transcode Videos (ArkTS)](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/using-avtranscoder-for-transcodering) - Guide: [Creating an Asynchronous Thread for AVTranscoder Video Transcoding (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avtranscoder-practice) |
| Metadata | - ArkTS API reference: [AVMetadataExtractor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avmetadataextractor) - C API reference: [AVMetadataExtractor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadataextractor) - Guide: [Using AVMetadataExtractor to Extract Audio and Video Metadata (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avmetadataextractor) - Guide: [Using AVMetadataExtractor to Obtain Metadata (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-ndk-avmetadataextractor-for-media) |
| Thumbnail | - ArkTS API reference: [AVImageGenerator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avimagegenerator) - C API reference: [AVImageGenerator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avimagegenerator) - Guide: [Using AVImageGenerator to Extract Video Images at a Specified Time (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avimagegenerator) - Guide: [Using AVImageGenerator to Obtain Video Frames (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-ndk-avimagegenerator-for-video) - Best practices: [Obtaining Video Thumbnails Using System Capabilities](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-thumbnail-system) |
| More | [Media Kit Development Guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/media-kit) [Media Kit API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/media-api) |

**Media Library Kit**

| Category | Resource Link |
| --- | --- |
| Moving photos | - Guide: [Accessing and Managing Moving Photos](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-movingphoto) - Guide: [Playing Moving Photos with MovingPhotoView](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/movingphotoview-guidelines) |
| More | [Media Library Kit Development Guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/medialibrary-kit) [Media Library Kit API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/media-library-api) |

**Ringtone Kit**

| Category | Resource Link |
| --- | --- |
| Ringtone setting | - ArkTS API reference: [Ringtone Service](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ringtone-ringtone) - Guide: [Setting a Ringtone](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ringtone-preparations) |

**Scan Kit**

| Category | Resource Link |
| --- | --- |
| Barcode scan by default UI | - ArkTS API reference: [Scanning Barcodes Using the Default UI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-scanbarcode-api) - Guide: [Barcode Scanning by Default UI](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scan-scanbarcode) |
| Barcode scan by custom UI | - ArkTS API reference: [Scanning Barcodes Using the Custom UI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-customscan-api) - Guide: [Barcode Scanning by Custom UI](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scan-customscan) |
| Image recognition | - ArkTS API reference: [Recognizing Barcodes in an Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-imagedecode) - Guide: [Scanning Barcodes in a Saved Image](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scan-detectbarcode) - Guide: [Recognizing Barcodes in Image Data](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scan-decodeimage) |
| Barcode image generation | - ArkTS API reference: [Generating a Barcode Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-generatebarcode) - Guide: [Generating a Barcode Image from Text](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scan-barcodegenerate) - Guide: [Generating a Barcode Image from a Byte Array](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scan-generatearray) |
