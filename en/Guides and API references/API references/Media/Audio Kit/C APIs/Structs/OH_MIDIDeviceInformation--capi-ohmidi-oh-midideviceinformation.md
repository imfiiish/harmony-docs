---
title: "OH_MIDIDeviceInformation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohmidi-oh-midideviceinformation
fileName: capi-ohmidi-oh-midideviceinformation
lang: en
section: "Guides and API references > API references > Media > Audio Kit > C APIs > Structs"
updated: "2026-12-02 11:54:43"
---
# OH_MIDIDeviceInformation

```
typedef struct {...} OH_MIDIDeviceInformation
```

#### Overview

Device information structure used to store detailed information about a MIDI device, including the unique device identifier, Device Type (such as USB and BLE), supported MIDI protocol, device name, vendor ID, product ID, and physical address. It is used to obtain and pass the complete attribute information of a device in scenarios such as MIDI device enumeration, identification, and connection management.

**Since**: 24

**Related module**: [OHMIDI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohmidi)

**Header file**: [native_midi_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-midi-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int64_t midiDeviceId | Unique ID of a MIDI device. **Since**: 24 |
| [OH_MIDIDeviceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-midi-base-h#oh_mididevicetype) deviceType | Device Type (USB or BLE). **Since Version:** 24 |
| [OH_MIDIProtocol](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-midi-base-h#oh_midiprotocol) nativeProtocol | MIDI protocol natively supported by the device. - OH_MIDI_PROTOCOL_1_0: The device is a legacy device or is currently configured for MIDI 1.0. - OH_MIDI_PROTOCOL_2_0: The device uses the MIDI 2.0 protocol. **Since Version:** 24 |
| char deviceName[256] | Device name. **Since**: 24 |
| uint64_t vendorId | Vendor ID. **Since**: 24 |
| uint64_t productId | Product ID. **Since**: 24 |
| char deviceAddress[64] | Physical address of the device, in the colon-separated hexadecimal MAC address format, for example, "00:11:22:33:44:55". This field is valid only for the BLE device type. **Since Version:** 24 |
