---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/input-overview
fileName: input-overview
lang: en
section: "Guides and API references > Guides > System > Basic Functions > Input Kit"
updated: "2026-12-02 11:52:40"
---
# About This Kit

#### Function Description

Input Kit provides services for a plurality of input devices, such as the touchpad, touchscreen, mouse, and keyboard. It normalizes various input events to ensure unified and smooth experience for users when interacting with different input devices.

In addition to the basic input event services, Input Kit provides APIs for you to implement functions such as obtaining the device list and changing the mouse pointer style.

#### How Input Kit Works

As a basic service provided by the system for applications, Input Kit fulfills input device management as well as input event management, receiving, preprocessing, and distribution, and reports the input events to applications through the inner SDK and JSkit. The operation mechanism is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/461KoAp5Q2-30X7Rk3a0hg/en-us_image_0000002828669721.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=85A6E3B0FDDCD05A18510C7AA14114E3144FD7CB835A99CE9FA1058613A9E64A)

#### Emulator Support

This Kit is supported on the Emulator, but there are some differences from physical devices:

- General differences: For details, please refer to Differences Between the Emulator and the Real Device.
- The Emulator does not support the settings of the mouse cursor attributes.
