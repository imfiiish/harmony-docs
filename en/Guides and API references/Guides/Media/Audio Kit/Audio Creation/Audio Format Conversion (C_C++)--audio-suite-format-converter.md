---
title: "Audio Format Conversion (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-suite-format-converter
fileName: audio-suite-format-converter
lang: en
section: "Guides and API references > Guides > Media > Audio Kit > Audio Creation"
updated: "2026-12-02 11:47:40"
---
# Audio Format Conversion (C/C++)

Starting from API version 26.0.0, [OHAudioSuite](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudiosuite) provides PCM (Pulse Code Modulation) audio format conversion capabilities. In scenarios such as pure audio transcoding, you can use the format conversion APIs to convert PCM audio data from one format to another, including conversion of sample rate, channel layout, and sample format (bit depth).

#### How to Develop

To use the PCM audio format conversion capability provided by [OHAudioSuite](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudiosuite), include the corresponding header file.

#### Linking the Dynamic Library in the CMake Script

```
target_link_libraries(entry PUBLIC libohaudiosuite.so)
```

#### Including Header Files

Include the header file <[native_audio_converter.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-converter-h)> to use audio format conversion APIs.

```
#include <ohaudiosuite/native_audio_converter.h>
```

For return values of these APIs, see [OH_AudioConverter_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-converter-h#oh_audioconverter_result).

For detailed API descriptions, see [OHAudioSuite](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudiosuite).

**Features**

The core capabilities provided by the format converter are as follows:

- Sample rate conversion: Supports mutual conversion between 14 standard sample rates, including common rates from 8000 Hz to 192000 Hz.
- Channel layout conversion: Supports conversion between 32 channel layouts, covering various audio configurations from 1 to 8 channels, such as stereo to mono, 5.1 surround to 7.1 surround, and more.
- Sample format conversion: Supports mutual conversion between five PCM sample formats, including 8-bit unsigned, 16/24/32-bit signed, and 32-bit float formats.

**Constraints**

- Only PCM audio data is supported for conversion.
- Callback data size limit: A single callback can return a maximum of 400 KB of data. Data exceeding this limit must be returned in multiple callbacks.
- Output buffer capacity: The output buffer must be able to hold at least one complete audio frame (sample rate × number of channels × sample format byte size).
- End-of-stream handling: When the input callback function returns AUDIOCONVERTER_INPUT_DATA_FINISHED, indicating that all input data has been provided, you must continue calling [OH_AudioConverter_Process()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-converter-h#oh_audioconverter_process) until outputSize reaches 0 to ensure that all buffered converted data is output.
- Data pointer validity: The data pointer returned by the callback function must remain valid until [OH_AudioConverter_Process()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-converter-h#oh_audioconverter_process) returns. Do not release it immediately after the callback returns.

**Data Processing Flow**

The format converter uses a stream-based data processing model. The complete data processing flow is as follows:

1. Initialization phase:
  - Call [OH_AudioConverter_Create()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-converter-h#oh_audioconverter_create) to create a converter instance.
  - Call [OH_AudioConverter_SetInputCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-converter-h#oh_audioconverter_setinputcallback) to set the input data callback function.
2. Data input phase:
  - The converter internally maintains an input data buffer.
  - When the buffered data is insufficient, the converter automatically invokes the callback function to request more data.
  - The callback function returns data based on the current state:
    - AUDIOCONVERTER_INPUT_HAVE_DATA: Data is available. Returns the size of the data provided this time (must be greater than 0).
    - AUDIOCONVERTER_INPUT_NO_AVAILABLE_DATA: No data is available at the moment. Returns 0, and the converter stops the current processing.
    - AUDIOCONVERTER_INPUT_DATA_FINISHED: The data stream ends. Returns 0, and the converter continues processing the buffered data.
3. Data conversion phase:
  - The converter calculates the required amount of input data based on the input and output formats.
  - The converter performs operations such as resampling, channel conversion, and format conversion on the input data.
  - The converted data is stored in the output buffer.
4. Data output phase:
  - Call [OH_AudioConverter_Process()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-converter-h#oh_audioconverter_process) to obtain the converted data.
  - The outputSize returned by each call indicates the actual size of the output data.
  - Call [OH_AudioConverter_Process()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-converter-h#oh_audioconverter_process) in a loop to perform format conversion until outputSize is 0 and the input callback function returns the AUDIOCONVERTER_INPUT_DATA_FINISHED status, ensuring that all buffered conversion data is output.
5. Cleanup phase:
  - Call [OH_AudioConverter_Destroy()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-converter-h#oh_audioconverter_destroy) to destroy the converter instance.
  - Release all related resources.

**Supported Audio Formats**

The format conversion APIs support the following PCM audio formats:

- Sample rate: [SAMPLE_RATE_8000](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audio_samplerate), [SAMPLE_RATE_11025](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audio_samplerate), [SAMPLE_RATE_12000](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audio_samplerate), [SAMPLE_RATE_16000](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audio_samplerate), [SAMPLE_RATE_22050](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audio_samplerate), [SAMPLE_RATE_24000](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audio_samplerate), [SAMPLE_RATE_32000](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audio_samplerate), [SAMPLE_RATE_44100](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audio_samplerate), [SAMPLE_RATE_48000](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audio_samplerate), [SAMPLE_RATE_64000](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audio_samplerate), [SAMPLE_RATE_88200](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audio_samplerate), [SAMPLE_RATE_96000](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audio_samplerate), [SAMPLE_RATE_176400](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audio_samplerate), [SAMPLE_RATE_192000](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audio_samplerate)
- Channel layout: [CH_LAYOUT_MONO](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_STEREO](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_STEREO_DOWNMIX](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_2POINT1](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_3POINT0](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_SURROUND](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_3POINT1](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_4POINT0](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_QUAD_SIDE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_QUAD](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_2POINT0POINT2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_4POINT1](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_5POINT0](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_5POINT0_BACK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_2POINT1POINT2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_3POINT0POINT2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_5POINT1](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_5POINT1_BACK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_6POINT0](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_3POINT1POINT2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_6POINT0_FRONT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_HEXAGONAL](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_6POINT1](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_6POINT1_BACK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_6POINT1_FRONT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_7POINT0](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_7POINT0_FRONT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_7POINT1](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_OCTAGONAL](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_5POINT1POINT2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_7POINT1_WIDE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout), [CH_LAYOUT_7POINT1_WIDE_BACK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout)
- Sample format: [AUDIO_SAMPLE_U8](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audio_sampleformat), [AUDIO_SAMPLE_S16LE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audio_sampleformat), [AUDIO_SAMPLE_S24LE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audio_sampleformat), [AUDIO_SAMPLE_S32LE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audio_sampleformat), [AUDIO_SAMPLE_F32LE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audio_sampleformat)

#### Creating a Format Converter

```
// Set the input format based on the actual situation.
OH_AudioConverter_Format inputFormat = {
    .encodingType = OH_Audio_EncodingType::AUDIO_ENCODING_TYPE_RAW,
    .samplingRate = OH_Audio_SampleRate::SAMPLE_RATE_48000,
    .channelLayout = OH_AudioChannelLayout::CH_LAYOUT_STEREO,
    .sampleFormat = OH_Audio_SampleFormat::AUDIO_SAMPLE_S16LE
};

// Set the output format based on the actual situation.
OH_AudioConverter_Format outputFormat = {
    .encodingType = OH_Audio_EncodingType::AUDIO_ENCODING_TYPE_RAW,
    .samplingRate = OH_Audio_SampleRate::SAMPLE_RATE_192000,
    .channelLayout = OH_AudioChannelLayout::CH_LAYOUT_6POINT0_FRONT,
    .sampleFormat = OH_Audio_SampleFormat::AUDIO_SAMPLE_S24LE
};

// Create the converter.
OH_AudioConverter_Result result = OH_AudioConverter_Create(&inputFormat, &outputFormat, &converter);
if (result != AUDIOCONVERTER_SUCCESS) {
    OH_LOG_Print(LOG_APP, LOG_ERROR, GLOBAL_RESMGR, TAG, "Failed to create converter: %{public}d", result);
    return false;
}
```

#### Setting the Input Data Callback Function

Create the input data callback function RequestDataCallback of type [OH_AudioConverter_RequestDataCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-converter-h#oh_audioconverter_requestdatacallback), and call [OH_AudioConverter_SetInputCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-converter-h#oh_audioconverter_setinputcallback) to set the callback function.

Set the input data callback.

```
// Set the input data pointer.
// Note: The value of the data pointer does not necessarily have to come from userData; it can also be the address of a buffer that stores data.
// For example, read data from a file into a buffer, and then assign the buffer address to the output data pointer.
// Just ensure that the data pointer remains valid until OH_AudioConverter_Process() returns.
*outInputData = dataInfo->buffer + dataInfo->readDataOffset;

// Calculate the data size available this time (a single callback returns at most 400 KB).
// bufferSize: total number of bytes in the file.
// readDataOffset: byte offset of the data already read.
int32_t remainingSize = dataInfo->bufferSize - dataInfo->readDataOffset;
if (remainingSize < 0) {
    return -1;
}
int32_t actualDataSize = (remainingSize < MAX_DATA_SIZE) ? remainingSize : MAX_DATA_SIZE;

// Update the read position.
dataInfo->readDataOffset += actualDataSize;

// Set the input data status.
if (dataInfo->readDataOffset >= dataInfo->bufferSize) {
    *outStatus = OH_AudioConverter_InputStatus::AUDIOCONVERTER_INPUT_DATA_FINISHED;
    dataInfo->readDataFinish = true;
} else {
    *outStatus = OH_AudioConverter_InputStatus::AUDIOCONVERTER_INPUT_HAVE_DATA;
}
```

Set the input data callback.

```
// Set the input callback.
result = OH_AudioConverter_SetInputCallback(converter, AudioConverterRequestDataCallback, dataInfo);
if (result != AUDIOCONVERTER_SUCCESS) {
    OH_LOG_Print(LOG_APP, LOG_ERROR, GLOBAL_RESMGR, TAG, "Failed to set input callback: %{public}d", result);
    OH_AudioConverter_Destroy(converter);
    return false;
}
```

#### Executing Format Conversion

Call [OH_AudioConverter_Process()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-converter-h#oh_audioconverter_process) to perform format conversion.

- To determine whether data processing is complete, all three of the following conditions must be met simultaneously:
  - OH_AudioConverter_Process() returns AUDIOCONVERTER_SUCCESS.
  - outputSize is 0.
  - All input data has ended (the callback function has returned AUDIOCONVERTER_INPUT_DATA_FINISHED).
- In the AUDIOCONVERTER_INPUT_NO_AVAILABLE_DATA and AUDIOCONVERTER_INPUT_DATA_FINISHED states, OH_AudioConverter_Process() returns AUDIOCONVERTER_SUCCESS and outputSize = 0. Therefore, you cannot determine that data processing is complete based solely on outputSize = 0 or result = AUDIOCONVERTER_SUCCESS. The caller must also ensure that all data input has ended.

```
// Allocate the processing buffer.
const int32_t processBufferSize = 4096 * 4; // 16 KB.
uint8_t *processBuffer = new uint8_t[processBufferSize];
int32_t outputSize = 0;
int32_t totalOutputSize = 0;
OH_AudioConverter_Result result;

do {
    result = OH_AudioConverter_Process(converter, processBuffer, processBufferSize, &outputSize);
    if (result != AUDIOCONVERTER_SUCCESS) {
        OH_LOG_Print(LOG_APP, LOG_ERROR, GLOBAL_RESMGR, TAG, "Audio data processing failed: %{public}d", result);
        delete[] processBuffer;
        SafeCloseConverterFile(outputFile, outputFilePath);
        return false;
    }
        
    if (outputSize > 0) {
        // You can perform corresponding processing based on your own business requirements.
        size_t written = fwrite(processBuffer, 1, outputSize, outputFile);
        if (written != static_cast<size_t>(outputSize)) {
            OH_LOG_Print(LOG_APP, LOG_ERROR, GLOBAL_RESMGR, TAG, "Failed to write output data");
            delete[] processBuffer;
            SafeCloseConverterFile(outputFile, outputFilePath);
            return false;
        }
        totalOutputSize += outputSize;
    }
    // outputSize returns 0, and the user has finished writing data.
} while (outputSize > 0 || !dataInfo->readDataFinish);

delete[] processBuffer;
processBuffer = nullptr;
SafeCloseConverterFile(outputFile, outputFilePath);
```

#### Destroying the Format Converter

```
OH_AudioConverter_Destroy(converter);
```

#### Complete Sample Code

- Sample Code for Audio Creation
