---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-audio-record-overview
fileName: bpta-audio-record-overview
lang: en
section: "Best practices > Feature development > Media > Audio and Video > Audio Recording"
updated: "2026-11-23 13:49:04"
---
# Overview

Audio recording is a common scenario in media development. The system provides diverse audio recording methods based on different audio formats and service scenarios. To help you quickly understand audio recording capabilities and select appropriate solutions, five topics on audio recording development are provided, including the following:

- Recording PCM Audio Using AudioCapturer (ArkTS): AudioCapturer is an ArkTS API for audio recording. It supports only PCM format recording and requires basic knowledge of audio processing, making it suitable for more professional and flexible audio recording development scenarios. This topic describes how to use the AudioCapturer API to record PCM audio, mainly involving basic audio recording.
- Recording PCM Audio Using OHAudio (C++): On the C/C++ side, OHAudio provides audio module capabilities, including audio capture (OH_AudioCapturer), audio management, and audio playback. OH_AudioCapturer supports only PCM audio recording. It is applicable to scenarios where audio input is implemented at the C/C++ layer, and supports recording through both common and low-latency audio channels. This topic describes how to use the OHAudio API to record PCM audio on the C/C++ side.
- Recording Formatted Audio Using AVRecorder (ArkTS): AVRecorder integrates audio input recording, audio encoding, and media encapsulation. It can be used to record audio and output files in formats such as M4A and MP3. AVRecorder provides ArkTS APIs and native APIs to quickly implement audio recording. For example, you can directly access device hardware such as a microphone to record audio and generate an M4A file. This topic describes how to use the AVRecorder API to record formatted audio.
- Recording Formatted Audio Using AVRecorder (C++): This topic describes how to use the native APIs of AVRecorder to record formatted audio. For example, you can directly access device hardware such as a microphone to record audio and generate an M4A file.
- Recording Audio Using AVScreenCapture: AVScreenCapture is used for device screen recording and supports capturing both in-device audio and microphone audio. When recording audio files, only the M4A format is supported. This topic describes how to use the AVScreenCapture API to record formatted audio.

The following table compares the audio recording capabilities of these solutions.

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **Development Method** | **Recording File Format** | **Low Latency** | **Mute Interruption Mode** | **Echo Cancellation** | **Audio Amplitude Retrieval** |
| **AudioCapturer (ArkTS)** | Only the PCM format is supported. | Not supported. | Supported. You can call the **setWillMuteWhenInterrupted** API to set whether to enable the mute interruption mode. | Supported. You can set **SourceType** in **audio.AudioCapturerInfo** to **SOURCE_TYPE_VOICE_COMMUNICATION** or **SOURCE_TYPE_LIVE**. | Call the **getMaxAmplitudeForInputDevice** API in **AudioVolumeGroupManager** to obtain the maximum amplitude of the audio stream of the input device. |
| **OHAudio (C++)** | Only the PCM format is supported. | Supported. You can call the **OH_AudioStreamBuilder_SetLatencyMode()** API to set the low latency mode. | Supported. You can call the **OH_AudioStreamBuilder_SetCapturerWillMuteWhenInterrupted** API to set whether to enable the mute interruption mode. | Supported. You can set **OH_AudioStream_SourceType** to **AUDIOSTREAM_SOURCE_TYPE_VOICE_COMMUNICATION** or **AUDIOSTREAM_SOURCE_TYPE_LIVE**. | Calculate the maximum sampling value based on the sampling depth (sampling format), and normalize each sampling value against the maximum sampling value to obtain data similar to the amplitude. |
| **AVRecorder (ArkTS)** | Formatted audio file. | Not supported. | Supported. You can call the **setWillMuteWhenInterrupted** API to set whether to enable the mute interruption mode. | Supported. You can set **AudioSourceType** to **AUDIO_SOURCE_TYPE_VOICE_COMMUNICATION**. | Call the **getAudioCapturerMaxAmplitude** API to obtain the maximum amplitude of the current audio. |
| **AVRecorder (C++)** | Formatted audio file. | Not supported. | Supported. You can call the **OH_AVRecorder_SetWillMuteWhenInterrupted** API to set whether to enable the mute interruption mode. | Supported. You can set **OH_AVRecorder_AudioSourceType** to **AVRECORDER_VOICE_COMMUNICATION**. | Calculate the maximum sampling value based on the sampling depth (sampling format), and normalize each sampling value against the maximum sampling value to obtain data similar to the amplitude. |
| **AVScreenCapture (C++)** | Only the M4A format is supported. | Not supported. | Not supported. | Not supported. | Call the **getMaxAmplitudeForInputDevice** API in **AudioVolumeGroupManager** to obtain the maximum amplitude of the audio stream of the input device. |

- Apps must request the ohos.permission.MICROPHONE permission from the user before invoking the microphone to record audio. For details about how to use and manage the microphone, see Microphone Management.
- To implement continuous recording or background recording, you must request a continuous task to prevent the task from being suspended. For details, see Continuous Task. Recording must be started in the foreground, but can continue in the background once started. Starting recording in the background will fail.
- When recording audio, apps should use an appropriate recording stream type. For details, see Choosing the Right Recording Stream Type.
