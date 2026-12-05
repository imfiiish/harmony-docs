---
title: "@ohos.net.sharing (Network Sharing)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-sharing
fileName: js-apis-net-sharing
lang: en
section: "Guides and API references > API references > System > Network > Network Kit > ArkTS APIs"
updated: "2026-12-02 12:01:52"
---
# @ohos.net.sharing (Network Sharing)

This module allows you to share your device's network connectivity with other connected devices.

The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { sharing } from '@kit.NetworkKit';
```

#### NetHandle

type NetHandle = connection.NetHandle

Defines the handle of the data network. Before calling the **NetHandle** function, call the **getNetHandle** function to obtain a **NetHandle** object.

**System capability**: SystemCapability.Communication.NetManager.Core

| Type | Description |
| --- | --- |
| [connection.NetHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-connection#nethandle) | Network connection information. |
