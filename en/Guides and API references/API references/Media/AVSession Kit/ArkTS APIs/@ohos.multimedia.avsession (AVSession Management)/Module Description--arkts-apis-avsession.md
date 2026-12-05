---
title: "Module Description"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession
fileName: arkts-apis-avsession
lang: en
section: "Guides and API references > API references > Media > AVSession Kit > ArkTS APIs > @ohos.multimedia.avsession (AVSession Management)"
updated: "2026-12-02 11:53:59"
---
# Module Description

The AVSession module provides APIs for media playback control so that applications can access the system's Media Controller.

This module provides the following typical features related to media sessions:

- AVSession: used to set session metadata, playback state information, and more.
- AVSessionController: used to obtain session IDs, send commands and events to sessions, and obtain the session metadata and playback state information.
- AVCastController: used to control playback, listen for remote playback state changes, and obtain the remote playback state in casting scenarios.

The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { avSession } from '@kit.AVSessionKit';
```
