---
title: "OH_MIDIPortInformation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohmidi-oh-midiportinformation
fileName: capi-ohmidi-oh-midiportinformation
lang: en
section: "Guides and API references > API references > Media > Audio Kit > C APIs > Structs"
updated: "2026-12-02 11:54:44"
---
# OH_MIDIPortInformation

```
typedef struct {...} OH_MIDIPortInformation
```

#### Overview

Defines a port information structure used to enumerate and identify MIDI device ports. It contains key information such as the displayable port name, port index, owning device ID, and port direction (input or output), helping developers manage and operate each port in MIDI applications.

**Since**: 24

**Related module**: [OHMIDI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohmidi)

**Header file**: [native_midi_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-midi-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t portIndex | Index of a port in the device. **Since**: 24 |
| int64_t deviceId | ID of the MIDI device to which a port belongs. **Since**: 24 |
| [OH_MIDIPortDirection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-midi-base-h#oh_midiportdirection) direction | Port direction (input or output). **Since**: 24 |
| char name[64] | Port name. **Since**: 24 |
