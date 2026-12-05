---
title: "Rcp_SessionListener"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___session_listener
fileName: _rcp___session_listener
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_SessionListener

#### Overview

Callback function for listening for session closing or cancellation events.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| void(* [onClosed](#onclosed) )(void) | Function called when [Rcp_Session](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_session) is closed. |
| void(* [onCanceled](#oncanceled) )(void) | Function called when [Rcp_Session](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_session) is canceled. |

#### Struct Member Variable Description

#### onCanceled

```
void(* Rcp_SessionListener::onCanceled) (void)
```

**Description**

Function called when [Rcp_Session](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_session) is canceled.

#### onClosed

```
void(* Rcp_SessionListener::onClosed) (void)
```

**Description**

Function called when [Rcp_Session](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview#rcp_session) is closed.
