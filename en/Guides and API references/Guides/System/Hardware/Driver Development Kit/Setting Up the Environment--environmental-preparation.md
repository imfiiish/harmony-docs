---
title: "Setting Up the Environment"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/environmental-preparation
fileName: environmental-preparation
lang: en
section: "Guides and API references > Guides > System > Hardware > Driver Development Kit"
updated: "2026-12-02 11:52:43"
---
# Setting Up the Environment

#### Development Tool and Configuration

DevEco Studio is a required tool for driver development. You can use it to develop, debug, and package drivers.

Download and install [DevEco Studio](https://developer.huawei.com/consumer/en/download/) using your HUAWEI ID. Then, follow the instructions in [Creating a Project](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-create-new-project) in the [tool overview](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-tools-overview) to perform basic verification and ensure that DevEco Studio runs properly.

#### SDK Version Configuration

The ArkTS APIs provided by the extended peripheral management module are applicable only when the SDK is of API version 10 or later.

The following table lists the SDK versions required to develop dedicated peripheral drivers or enhanced peripheral drivers based on the DDK.

| NDK API | SDK Version |
| --- | --- |
| [UsbDdk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usbddk) | API version 10 or later |
| [HidDdk](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidddk) | API version 11 or later |
| [USBSerialDDK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-serialddk) | API version 18 or later |
| [ScsiPeripheralDDK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-scsiperipheralddk) | API version 18 or later |

#### Verifying the Environment

Check whether DevEco Studio is connected to an HarmonyOS device.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/b825BBj9Ri6hAah8xgCPJQ/en-us_image_0000002828549811.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAEF93E4F4B4F9F2A94FBFED2E034B4BFC07005D868E53D75A4406B0B4BAC514)

#### HDC Configuration

HarmonyOS Device Connector (hdc) is a command-line debugging tool. It enables interaction with real devices or emulators on Windows, Linux, and Mac systems. For details, see [hdc](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hdc).

Configuring the environment variable **hdc_server_port** and global environment variables is mandatory.

#### Development Device

- Currently, PC is used as the device for development, debugging, and verification.
- When developing an peripheral driver client or peripheral driver, you need an external USB device for debugging. Currently, only external devices connected over the USB bus are supported.
- The product ID and vendor ID of the USB device are required for defining drivers and implementing IPC.
