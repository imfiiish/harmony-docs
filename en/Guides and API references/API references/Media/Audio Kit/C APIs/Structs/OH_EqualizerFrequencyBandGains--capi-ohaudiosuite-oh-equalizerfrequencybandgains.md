---
title: "OH_EqualizerFrequencyBandGains"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudiosuite-oh-equalizerfrequencybandgains
fileName: capi-ohaudiosuite-oh-equalizerfrequencybandgains
lang: en
section: "Guides and API references > API references > Media > Audio Kit > C APIs > Structs"
updated: "2026-12-02 11:54:41"
---
# OH_EqualizerFrequencyBandGains

```
typedef struct OH_EqualizerFrequencyBandGains {...} OH_EqualizerFrequencyBandGains
```

#### Overview

The struct describes the configuration parameters for the equalizer effect node used in audio creation.

**Since**: 22

**Related module**: [OHAudioSuite](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudiosuite)

**Header file**: [native_audio_suite_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t gains[EQUALIZER_BAND_NUM] | Equalizer frequency band gain configuration. The array length EQUALIZER_BAND_NUM is 10, and the gain input range is [-10, 10], in dB (decibel). Frequency bands: 31Hz, 62Hz, 125Hz, 250Hz, 500Hz, 1kHz, 2kHz, 4kHz, 8kHz, 16kHz. **Since:** 22 |
