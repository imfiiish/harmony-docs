---
title: "OHMIDI"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohmidi
fileName: capi-ohmidi
lang: en
section: "Guides and API references > API references > Media > Audio Kit > C APIs > Modules"
updated: "2026-12-02 11:54:02"
---
# OHMIDI

#### Overview

Provides the C API definitions of the Musical Instrument Digital Interface (MIDI) module for MIDI device management and data transmission. It supports MIDI device discovery and connection, device hot-swap status monitoring, port capability query and switching, and data sending and receiving in the Universal MIDI Packet (UMP) format. It applies to scenarios where applications need to connect to peripherals such as electronic musical instruments and MIDI controllers and exchange MIDI data.

**Since:** 24

#### Files

| Name | Description |
| --- | --- |
| [native_midi.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-midi-h) | Declares MIDI-related APIs. MIDI is a technical standard for communication between electronic musical instruments, computers, and other devices. The APIs in this file are used for MIDI device management, MIDI message sending and receiving, device status monitoring, and so on. The typical process of using OHMIDI to connect to a MIDI device is as follows: 1. **Create a client**: Initialize the MIDI client context, and register the device hot swap callback and the service exception callback. 2. **Discover devices and ports**: Obtain the list of currently connected devices, and query the port capabilities of the devices. 3. **Open a device**: Establish a device connection session. 4. **Open a port**: Open the port based on its direction (input/output). 5. **Data exchange**: * **Receive**: Receive MIDI data in UMP (Universal MIDI Packet) format through the callback function. * **Send**: Construct a UMP (Universal MIDI Packet) and send it through the output port. 6. **Release resources**: Close the port and device, and destroy the client after use. |
| [native_midi_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-midi-base-h) | Declares the basic data structure of the MIDI module. The file defines the basic types, enumerations, structs, and callback functions of the MIDI APIs. |
