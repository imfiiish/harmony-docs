---
title: "Audio Vivid Playback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audiovivid-audiorenderer
fileName: audiovivid-audiorenderer
lang: en
section: "Guides and API references > Guides > Media > AVCodec Kit > Audio and Video Codecs > Audio Vivid Capabilities"
updated: "2026-12-02 11:48:05"
---
# Audio Vivid Playback

After obtaining the decoded PCM data and metadata, call the related playback APIs of **OHAudio** to render and play the audio source in the Audio Vivid format. For details about the APIs, see [OHAudio API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio).

#### Linking the Dynamic Library in the CMake Script

```
target_link_libraries(sample PUBLIC libohaudio.so)
```

#### Adding Header Files

```
#include <ohaudio/native_audiorenderer.h>
#include <ohaudio/native_audiostreambuilder.h>
```

#### How to Develop

The following walks you through how to implement simple playback.

1. Create an audio stream builder.
  **OHAudio** provides the **OH_AudioStreamBuilder** class, which complies with the builder design pattern and is used to build audio streams. In the Audio Vivid playback scenario, set **OH_AudioStream_Type** to **AUDIOSTREAM_TYPE_RENDERER** to create an audio stream builder of the rendering playback type.
  ```
  OH_AudioStreamBuilder* builder;
  OH_AudioStreamBuilder_Create(&builder, AUDIOSTREAM_TYPE_RENDERER);
  ```
2. Set audio stream parameters.
  After creating the builder for audio playback, set the parameters required.
  The Audio Vivid audio source works with the system spatial audio rendering algorithms to provide an optimal playback effect and experience. The system selects the corresponding spatial audio rendering effect based on the working scenario (specified by **OH_AudioStream_Usage**) of the output audio stream. Currently, the supported working scenarios include music, movie, and audiobook.
  ```
  // Set the audio sampling rate to 48000 Hz.
  OH_AudioStreamBuilder_SetSamplingRate(builder, 48000);
  // Set the audio channel to 10. (Assume that the input Audio Vivid audio source is in the format of 5.1.2 sound bed + 2 objects.)
  OH_AudioStreamBuilder_SetChannelCount(builder, 10);
  // Set the audio channel layout to 5.1.2. (Only the sound bed is considered for the audio channel layout. To use the default audio channel layout, pass in CH_LAYOUT_UNKNOWN.)
  OH_AudioStreamBuilder_SetChannelLayout(builder, CH_LAYOUT_5POINT1POINT2);
  // Set the audio sampling format.
  OH_AudioStreamBuilder_SetSampleFormat(builder, AUDIOSTREAM_SAMPLE_S16LE);
  // Set the encoding type of the audio stream to Audio Vivid.
  OH_AudioStreamBuilder_SetEncodingType(builder, AUDIOSTREAM_ENCODING_TYPE_AUDIOVIVID);
  // Set the working scenario of the output audio stream. Select the music, movie, or audiobook type based on the actual working scenario.
  OH_AudioStreamBuilder_SetRendererInfo(builder, AUDIOSTREAM_USAGE_MUSIC);
  ```
3. Set the callback functions.
  **OHAudio** uses the callback mode to write audio stream data and report audio events. Your application can select the audio events to listen for as required.
  ```
  // Customize an audio stream event function.
  int32_t MyOnStreamEvent(
      OH_AudioRenderer* renderer,
      void* userData,
      OH_AudioStream_Event event)
  {
      // Update the renderer status and UI based on the audio stream event information indicated by the event.
      return 0;
  }
  // Customize an audio interruption event function.
  int32_t MyOnInterruptEvent(
      OH_AudioRenderer* renderer,
      void* userData,
      OH_AudioInterrupt_ForceType type,
      OH_AudioInterrupt_Hint hint)
  {
      // Update the renderer status and UI based on the audio interruption information indicated by type and hint.
      return 0;
  }
  // Customize an exception callback function.
  int32_t MyOnError(
      OH_AudioRenderer* renderer,
      void* userData,
      OH_AudioStream_Result error)
  {
      // Perform operations based on the audio exception information indicated by error.
      return 0;
  }
  // Customize a callback function for simultaneously writing PCM data and metadata.
  int32_t MyOnWriteDataWithMetadata(
      OH_AudioRenderer* renderer,
      void* userData,
      void* audioData,
      int32_t audioDataSize,
      void* metadata,
      int32_t metadataSize)
  {
     // Write the PCM data and metadata to be played to the buffer by audioDataSize and metadataSize, respectively.
      return 0;
  }
  ```
  Call the registration API of the system to configure the callback functions defined above.
  To avoid unexpected behavior, ensure that every callback in **OH_AudioRenderer_Callbacks** is initialized by a custom callback method or a null pointer when setting the audio callback functions.
  In the Audio Vivid playback scenario, **OH_AudioRenderer_WriteDataWithMetadataCallback** must be used to write PCM data and metadata.
  ```
  // Set the callbacks.
  OH_AudioRenderer_Callbacks callbacks;
  // During Audio Vivid playback, this callback function can be left empty and data can be written in metadata callback mode.
  callbacks.OH_AudioRenderer_OnWriteData = nullptr;
  // Listen for the audio stream event. If the event is not required, it can be assigned with nullptr.
  callbacks.OH_AudioRenderer_OnStreamEvent = MyOnStreamEvent;
  // Listen for the audio interruption event. If the event is not required, it can be assigned with nullptr.
  callbacks.OH_AudioRenderer_OnInterruptEvent = MyOnInterruptEvent;
  // Listen for the audio exception event. If the event is not required, it can be assigned with nullptr.
  callbacks.OH_AudioRenderer_OnError = MyOnError;
  
  // Set callbacks for the audio renderer.
  OH_AudioStreamBuilder_SetRendererCallback(builder, callbacks, nullptr);
  
  // Set the callbacks.
  OH_AudioRenderer_WriteDataWithMetadataCallback metadataCallback = MyOnWriteDataWithMetadata;
  // Set the callback function for writing both PCM data and metadata.
  OH_AudioStreamBuilder_SetWriteDataWithMetadataCallback(builder, metadataCallback, nullptr);
  ```
4. Use the configured builder to construct an audio stream to be played.
  ```
  OH_AudioRenderer* audioRenderer;
  OH_AudioStreamBuilder_GenerateRenderer(builder, &audioRenderer);
  ```
5. Use the audio stream.
  You can use the following APIs to control the audio stream and perform basic operations such as starting, pausing, and stopping playback, and clearing the buffer.
  When the audio stream is no longer used, the renderer instance can be released to better manage the memory.
  | API | Description |
  | --- | --- |
  | OH_AudioRenderer_Start | Starts playback. |
  | OH_AudioRenderer_Pause | Pauses playback. |
  | OH_AudioRenderer_Stop | Stops playback. |
  | OH_AudioRenderer_Flush | Flushes obtained audio data. |
  | OH_AudioRenderer_Release | Releases the audio renderer instance. |
6. Destroy the audio stream builder.
  When the builder is no longer needed, release related resources.
  ```
  OH_AudioStreamBuilder_Destroy(builder);
  ```
