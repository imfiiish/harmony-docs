---
title: "OH_MIDICallbacks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohmidi-oh-midicallbacks
fileName: capi-ohmidi-oh-midicallbacks
lang: en
section: "Guides and API references > API references > Media > Audio Kit > C APIs > Structs"
updated: "2026-12-02 11:54:44"
---
# OH_MIDICallbacks

```
typedef struct {...} OH_MIDICallbacks
```

#### Overview

Client callback struct used to listen for hot-plug events of MIDI devices and critical service errors. It contains callback function pointers for device hot-plug and error handling, and is suitable for scenarios where an application needs to perceive MIDI device state changes in real time and handle exceptions.

**Since:** 24

**Related module**: [OHMIDI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohmidi)

**Header file**: [native_midi_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-midi-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_MIDICallback_OnDeviceChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-midi-base-h#oh_midicallback_ondevicechange) onDeviceChange | Pointer to the callback invoked to handle device hot-swap events. **Since:** 24 |
| [OH_MIDICallback_OnError](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-midi-base-h#oh_midicallback_onerror) onError | Callback function pointer for handling critical errors that occur during service running. **Since:** 24 |
