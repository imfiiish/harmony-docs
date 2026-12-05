---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-intro
fileName: mdm-kit-intro
lang: en
section: "Guides and API references > Guides > System > Basic Functions > MDM Kit"
updated: "2026-12-02 11:52:40"
---
# About This Kit

#### Introduction

MDM Kit provides APIs for enterprise-level Mobile Device Management (MDM) applications to manage and protect data and applications on enterprise devices. [MDM applications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-term#mdm-app) ensure device and data security and stability through centralized management, remote configuration, and monitoring. They are widely used in enterprises and government agencies to ensure efficient management and secure use of devices and data.

#### Scenarios

- Corporate-Owned, Personally Enabled (COPE): Enterprises centrally purchase and deploy devices such as laptops, tablets, and smartphones for employees. These devices are corporate-owned and subject to unified enterprise management.
- Bring Your Own Device (BYOD): Some enterprises allow employees to bring their own tablets or smartphones to the workplace and connect these devices to the office environment. This strategy applies to enterprise workplace scenarios, including those where external visitors access facilities such as factories and laboratories using their own devices.

#### Working Principles

The framework and service layers provide the **enterprise_device_management** and **enterprise_device_management_ext** components. The **enterprise_device_management** component provides the device management app framework and basic device management capabilities, while the **enterprise_device_management_ext** component provides extended enterprise device management capabilities for HarmonyOS NEXT devices. The device administrator application uses an [EnterpriseAdminExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-admin) to call APIs in MDM Kit to manage devices.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/oWL7OxOqSRqBpIJGL9zPQg/en-us_image_0000002800269836.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=599C775B61C12C71BB6094BEF88F21130CFF8926EFBE612B92FA8373D2E2416D)

#### Constraints

- The SDK version must be 5.0.0 (API version 12) or later.
- Only the stage model is supported.
- Only HarmonyOS NEXT devices are supported.

#### Supported Emulators

This kit is supported on the Emulator.

There are some general differences between the Emulator and real devices. For details, please refer to [Differences Between the Emulator and the Real Device](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-specification#section1227613205203).
