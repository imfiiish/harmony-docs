---
title: "USB Service Development Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/usbhost-overview
fileName: usbhost-overview
lang: en
section: "Guides and API references > Guides > System > Basic Functions > Basic Services Kit > USB Service > Developing USB Services"
updated: "2026-12-02 11:53:24"
---
# USB Service Development Overview

#### Basic Concepts

The USB service is an abstraction of underlying hardware-based USB devices. It is classified into a host and a device.

In a host, with the APIs provided by the USB service, you can obtain the list of connected USB devices, manage device access permissions, and perform data transfer or control transfer with the connected devices. In addition, for transfer modes, synchronous transfer and asynchronous transfer are available; for transfer types, interrupt transfer, isochronous transfer, and bulk transfer are supported. Before data transfer, you need to obtain the device list, verify the device access permission, enable or connect to the device, and declare the device APIs.

#### Working Principles

The USB subsystem logically consists of three parts: USB API, USB Service, and USB HAL. The following figure shows how the USB service is implemented.

**Figure 1** Implementation of the USB service

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/Ve2K8x_BTfOmK75u-tJoTg/en-us_image_0000002828669707.png?HW-CC-KV=V1&HW-CC-Date=20261205T130440Z&HW-CC-Expire=31536000000&HW-CC-Sign=EEC219439CD6ABF3AEEFC201CC81C73AF9565DE3879657E4C5E6274D81F59636)

- USB API: provides USB APIs that implement various basic functions, for example, query of the USB device list, bulk data transfer, control transfer, and permission control.
- USB Service: receives, parses, and distributes Hardware Abstraction Layer (HAL) data, and manages devices.
- USB HAL: provides driver capability APIs that can be directly called in user mode.
