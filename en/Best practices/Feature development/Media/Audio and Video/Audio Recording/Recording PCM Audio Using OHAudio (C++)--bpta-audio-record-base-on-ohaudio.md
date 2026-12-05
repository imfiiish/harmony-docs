---
title: "Recording PCM Audio Using OHAudio (C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-audio-record-base-on-ohaudio
fileName: bpta-audio-record-base-on-ohaudio
lang: en
section: "Best practices > Feature development > Media > Audio and Video > Audio Recording"
updated: "2026-11-23 13:49:15"
---
# Recording PCM Audio Using OHAudio (C++)

#### Overview

On the C/C++ side, **OHAudio** provides audio module capabilities, including audio capture (**OH_AudioCapturer**), audio management, and audio playback. **OH_AudioCapturer** supports only the PCM format and can be used to record audio masters on the C/C++ side. This topic describes how to use **OHAudio** to record PCM audio in common scenarios of mainstream audio recording apps, and guides you to implement basic recording.

The following figure shows the effect of recording PCM audio using **OHAudio** (C++).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/DK5bvZQPR4aVRtfQyI9PtA/en-us_image_0000002795564532.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A43F1C8508DF44CF62A30997E0B4C2DB2C9671366F9223168AF6400C73DDF1D)

This topic covers the following content:

[Basic recording](#section20569101215108): describes how to start, pause, and stop PCM audio recording using **OHAudio**.

#### Basic Recording

#### How to Implement

**OH_AudioCapturer** supports only the PCM format and allows configuration of low-latency channels, mute interruption, and echo cancellation. It applies to scenarios where audio recording is implemented at the native layer. You can create an audio stream builder instance, configure audio capture parameters, register the capture callback to listen for various events, create a capturer instance, start/stop capture, and release resources. Event listening mainly includes audio input stream callbacks. After creating the instance, you can call relevant methods to switch the audio recording stream to the corresponding state.

**Figure 1**OHAudio-based audio recording status change

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/MSw58a1vQPOptax19nUk8Q/en-us_image_0000002823964589.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=06A5BC5B86C807AF941B9FAEA47F994833AAA8E66D0E485DD0DDDD3B68FF05AF)

#### How to Develop

1. Import dependencies.

- Link the dynamic libraries such as libohaudio.so and libnative_media_codecbase.so in the CMake script.

```
target_link_libraries(entry PUBLIC libace_napi.z.so libohaudio.so libhilog_ndk.z.so libnative_media_codecbase.so)
```

2. Create an audio capturer.

- Create an OH_AudioStreamBuilder object to configure the audio capturer.
- Set the environment configurations via OH_AudioStreamBuilder, including the sampling rate, number of sampling channels, and callback function. The OH_AudioCapturer_OnReadData callback is used to write captured audio data to the PCM file.
- Create an audio capturer by calling OH_AudioStreamBuilder_GenerateCapturer.

```
static int32_t AudioRendererOnWriteData(OH_AudioRenderer *renderer, void *userData, void *buffer, int32_t bufferLen) {
    if (g_file == nullptr) {
        return 0;
    }
    size_t readCount = fread(buffer, bufferLen, 1, g_file);
    if (!readCount) {
        // End of the file
        if (feof(g_file)) {
            // Seek start point
            fseek(g_file, 0, SEEK_SET);
        }
    }
    return 0;
}

static napi_value AudioCapturerLowLatencyInit(napi_env env, napi_callback_info info) {
    if (audioCapturer != nullptr) {
        OH_AudioCapturer_Release(audioCapturer);
        OH_AudioStreamBuilder_Destroy(builder);
        
        audioCapturer = nullptr;
        builder = nullptr;
    }
    if (g_file) {
        fclose(g_file);
        g_file = nullptr;
    }
    g_file = fopen(g_filePath.c_str(), "wb");
    // 1. create builder
    OH_AudioStream_Type type = AUDIOSTREAM_TYPE_CAPTURER;
    OH_AudioStreamBuilder_Create(&builder, type);
    // 2. set params and callbacks
    OH_AudioStreamBuilder_SetSamplingRate(builder, g_samplingRate); // Set SamplingRate 
    OH_AudioStreamBuilder_SetChannelCount(builder, g_channelCount); // Set ChannelCount
    OH_AudioStreamBuilder_SetLatencyMode(builder, AUDIOSTREAM_LATENCY_MODE_FAST); // Set LatencyMode
    OH_AudioStreamBuilder_SetEncodingType(builder, AUDIOSTREAM_ENCODING_TYPE_RAW); // Set EncodingType

    OH_AudioCapturer_Callbacks callbacks;
    callbacks.OH_AudioCapturer_OnReadData = AudioCapturerOnReadData; // Set ReadData Callback
    callbacks.OH_AudioCapturer_OnError = nullptr;
    callbacks.OH_AudioCapturer_OnInterruptEvent = nullptr;
    callbacks.OH_AudioCapturer_OnStreamEvent = nullptr;
    OH_AudioStreamBuilder_SetCapturerCallback(builder, callbacks, nullptr); // Set Capturer Callback

    // 3. create OH_AudioCapturer
    OH_AudioStreamBuilder_GenerateCapturer(builder, &audioCapturer); // Generate Capturer
    return nullptr;
}
```

3. Start audio recording.

```
static napi_value AudioCapturerStart(napi_env env, napi_callback_info info) {
    // start
    OH_AudioCapturer_Start(audioCapturer);
    return nullptr;
}
```

4. Pause audio recording.

```
static napi_value AudioCapturerPause(napi_env env, napi_callback_info info) {
    OH_AudioCapturer_Pause(audioCapturer);
    return nullptr;
}
```

5. Stop audio recording.

```
static napi_value AudioCapturerStop(napi_env env, napi_callback_info info) {
    OH_AudioCapturer_Stop(audioCapturer);
    return nullptr;
}
```

6. Release audio recording resources.

```
static napi_value AudioCapturerRelease(napi_env env, napi_callback_info info) {
    if (audioCapturer) {
        OH_AudioCapturer_Release(audioCapturer);
        OH_AudioStreamBuilder_Destroy(builder);
        audioCapturer = nullptr;
        builder = nullptr;
    }
    if (g_file) {
        fclose(g_file);
        g_file = nullptr;
    }
    return nullptr;
}
```

#### FAQs

#### How to set the mute interruption mode?

When creating an **AudioCapturer** instance, call [OH_AudioStreamBuilder_SetCapturerWillMuteWhenInterrupted()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostreambuilder-h#oh_audiostreambuilder_setcapturerwillmutewheninterrupted) to set whether to enable the mute interruption mode.

#### How to set echo cancellation?

Set [OH_AudioStream_SourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiostream_sourcetype) to **AUDIOSTREAM_SOURCE_TYPE_VOICE_COMMUNICATION** or **AUDIOSTREAM_SOURCE_TYPE_LIVE**.

#### How to set low latency for audio recording?

Call [OH_AudioStreamBuilder_SetLatencyMode()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostreambuilder-h#oh_audiostreambuilder_setlatencymode) to set the low latency mode.

#### Sample Code

- Recording Audio Using AudioCapturer (C++)
