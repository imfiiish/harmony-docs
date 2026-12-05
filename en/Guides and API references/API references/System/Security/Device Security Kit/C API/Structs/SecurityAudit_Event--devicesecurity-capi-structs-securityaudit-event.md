---
title: "SecurityAudit_Event"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-structs-securityaudit-event
fileName: devicesecurity-capi-structs-securityaudit-event
lang: en
section: "Guides and API references > API references > System > Security > Device Security Kit > C API > Structs"
updated: "2026-12-02 12:02:06"
---
# SecurityAudit_Event

#### Overview

This struct defines the audit event information.

**Since:** 6.0.0(20)

**Related module:** [SecurityAudit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityaudit)

**Header file:** [security_audit.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-security-audit-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int64_t [eventId](#eventid) | Audit event ID. |
| const char * [metadata](#metadata) | JSON string that contains the event version number, time when an event is received, device ID, and user ID. |
| const char * [content](#content) | Event content. |

#### Struct Member Variable Description

#### content

```
const char* SecurityAudit_Event::content
```

**Description**

Event content.

#### eventId

```
int64_t SecurityAudit_Event::eventId
```

**Description**

Audit event ID.

#### metadata

```
const char* SecurityAudit_Event::metadata
```

**Description**

JSON string that contains the event version number, time when an event is received, device ID, and user ID.
