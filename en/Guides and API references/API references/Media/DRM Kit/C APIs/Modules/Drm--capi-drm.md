---
title: "Drm"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm
fileName: capi-drm
lang: en
section: "Guides and API references > API references > Media > DRM Kit > C APIs > Modules"
updated: "2026-12-02 11:53:59"
---
# Drm

#### Overview

The Digital Rights Management (DRM) module provides APIs for digital rights protection.

You can refer to the development guide and samples based on your development requirements:

- DRM Development (C/C++)
- DRM Playback with AVCodec (C/C++)

**Since**: 11

#### Files

| Name | Description |
| --- | --- |
| [native_drm_common.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-drm-common-h) | Defines DRM data types, including core data structures such as media key request, content protection level, and certificate status, to support the development of DRM (Digital Rights Management) features and help applications play and manage copyright-protected multimedia content. |
| [native_drm_err.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-drm-err-h) | Defines DRM error codes, used to identify various exceptions that may occur during the operation of the DRM module. Developers can perform error handling and problem locating based on error codes to improve the stability and maintainability of DRM applications. This applies to scenarios where DRM feature exceptions need to be handled. |
| [native_mediakeysession.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-mediakeysession-h) | Defines the DRM MediaKeySession API. Provides the following functions: Generates media key requests, processes media key responses, listens for events, obtains the content protection level, checks the media key status, deletes media keys, and so on. |
| [native_mediakeysystem.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-mediakeysystem-h) | Defines the DRM MediaKeySystem API. Provides the following functions: Queries whether a specific DRM is supported, creates media key sessions, obtains and sets configurations, obtains statistics, obtains the content protection level, generates provisioning requests, processes provisioning responses, listens for events, manages offline media keys, and so on. |
