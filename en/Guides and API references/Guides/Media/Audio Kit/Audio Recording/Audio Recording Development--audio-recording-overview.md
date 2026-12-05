---
title: "Audio Recording Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-recording-overview
fileName: audio-recording-overview
lang: en
section: "Guides and API references > Guides > Media > Audio Kit > Audio Recording"
updated: "2026-12-02 11:47:29"
---
# Audio Recording Development

#### Selecting an Audio Recording Development Mode

The system provides a variety of APIs for you to develop audio recording applications. You can select them based on the recording output formats, audio usage scenarios, and even the programming language you use. Selecting a suitable class helps you reduce development workload and your application deliver a better effect.

- [AudioCapturer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-audiocapturer-for-recording): an ArkTS/JS API for audio input. It only supports PCM format and requires the app to continuously read audio data to work. You can add data processing after audio capture, which requires basic knowledge of audio processing. It is suitable for developing more professional and diverse media recording apps.
- [Using OHAudio for Audio Recording](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-ohaudio-for-recording): provides a set of native APIs for audio input. These APIs are normalized in design and support both common and low-latency audio channels. They support the PCM format only. They are suitable for applications that implement audio input at the native layer.

If you need to capture audio played by the device, refer to [Implementing System Audio Recording](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/implement-system-audio-recording).

In addition to the preceding classes, you can also use **AVRecorder** in Media Kit to implement audio recording.

- AVRecorder: an ArkTS/JS API for audio recording. It integrates audio capture, audio encoding, and media encapsulation. You can directly call device hardware such as the microphone to record audio and generate m4a audio files.

#### Precautions for Developing Audio Recording Applications

- The application must request the **ohos.permission.MICROPHONE** permission from the user before invoking the microphone to record audio. For details, see [Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/request-user-authorization).
  For details on how to manage the microphone mute state, refer to [Managing Microphone Mute State](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mic-management).
- If continuous recording or background recording is required, the application must request a continuous task to prevent it from being suspended. For details, see [Continuous Task (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/continuous-task).
- The application must start recording when it runs in the foreground. It can switch to the background after the recording is started. Recording cannot be started in the background.
- When recording audio, the app must use an appropriate recording stream type. For details, refer to [Choosing the Right Recording Stream Type](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-right-sourcetype-for-recording).
- To check whether the microphone is occupied, refer to [Determining Whether the Microphone Is Occupied](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-recording-stream-management#determining-whether-the-microphone-is-occupied).
- If the application is required to record the screen, refer to [Using AVScreenCaptureRecorder to Record Screens and Write Them to Files (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-avscreencapture-arkts) and [Using AVScreenCapture to Capture Screens and Write Them to Files (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-avscreencapture-for-file).
