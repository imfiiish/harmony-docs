---
title: "Supported Devices"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-devicetype
fileName: ide-emulator-devicetype
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Running Your App on the Emulator > Overview"
updated: "2026-12-03 06:51:18"
---
# Supported Devices

The following table lists the device types supported by the Emulator in different operating systems.

| Operating System | Device Type | Product Type | Remarks |
| --- | --- | --- | --- |
| Windows (x86) macOS (ARM) | Phone | Bar phone | The function of emulating phones on Windows (x86) or macOS (ARM) is only available in the Chinese mainland. Since 6.1.0 (23), the Pura X Max device model has been added to the widescreen foldable phone category. Since version 26.0.1, the Mate XT2 model has been added to the tri-fold phone category. |
| Bi-fold phone |  |  |  |
| Widescreen foldable phone |  |  |  |
| Tri-fold phone |  |  |  |
| Tablet | Tablet | The function of emulating tablets on Windows (x86) or macOS (ARM) is only available in the Chinese mainland. |  |
| 2-in-1 device | 2-in-1 device | The function of emulating 2-in-1 devices on Windows (x86) or macOS (ARM) is only available in the Chinese mainland. |  |
| 2-in-1 foldable | The function of emulating 2-in-1 foldables on Windows (x86) or macOS (ARM) is only available in the Chinese mainland. Since version 26.0.1, the MateBook Fold S model has been added to the 2-in-1 foldable category. |  |  |
| Wearable | Wearable | - |  |
| WearableKid | - |  |  |
| TV | TV | The function of emulating TVs on Windows (x86) or macOS (ARM) is only available in the Chinese mainland. |  |
| Car | Car | Since version 26.0.0, the function of emulating telematics devices on Windows (x86) or macOS (ARM) is only available in the Chinese mainland. |  |

When the x86 Emulator is used, the C++ project and third-party library need to compile .so files of the x86_64 version. Add **x86_64** to the value of **externalNativeOptions/abiFilters** in the project-level or module-level **build-profile.json5** file. For details about the compilation configuration, see [externalNativeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-cpp#section0721057575).
