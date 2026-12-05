---
title: "Module Description"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm
fileName: arkts-apis-drm
lang: en
section: "Guides and API references > API references > Media > DRM Kit > ArkTS APIs > @ohos.multimedia.drm (Digital Rights Management)"
updated: "2026-12-02 11:53:59"
---
# Module Description

The DRM (Digital Rights Management) framework component adopts a plug-in architecture and connects to different DRM solutions through unified plug-in interfaces, supporting the development of digital rights management functions for audio and video media services. It applies to business scenarios that require copyright protection, such as online video playback, music applications, and e-books, effectively preventing content piracy and unauthorized access, protecting the rights and interests of content providers, and ensuring secure playback of audio and video content. Developers can call the DRM plug-ins provided by the system to implement the following functions:

- DRM certificate management: Generate certificate requests and set certificate responses to implement certificate Provision (download and installation). Use scenario: online video platforms, music applications, and other audio and video playback services that need to obtain licenses.
- DRM media key management: Generate media key requests, manage media key responses, and handle offline media keys.
- DRM content authorization: Support DRM plug-ins to authorize DRM content based on media keys.
- DRM content decryption: Support media playback decryption calls to decrypt DRM content.

The initial APIs of this module are supported since API version 11. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { drm } from '@kit.DrmKit';
```
