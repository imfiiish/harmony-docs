---
title: "SecurityAudit_Filter"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-structs-securityaudit-filter
fileName: devicesecurity-capi-structs-securityaudit-filter
lang: en
section: "Guides and API references > API references > System > Security > Device Security Kit > C API > Structs"
updated: "2026-12-02 12:02:18"
---
# SecurityAudit_Filter

#### Overview

This struct provides filters.

**Since:** 6.0.0(20)

**Related module:** [SecurityAudit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityaudit)

**Header file:** [security_audit.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-security-audit-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| bool [isInclude](#isinclude) | **TRUE**: Events that meet the filter are returned to the client. **FALSE**: Events that meet the filter are not returned to the client. |
| [SecurityAudit_FilterType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityaudit#securityaudit_filtertype) [type](#type) | Filter type. |
| const char ** [value](#value) | Event filter value. |
| uint64_t [valueCount](#valuecount) | Number of filter values. |

#### Struct Member Variable Description

#### isInclude

```
bool SecurityAudit_Filter::isInclude
```

**Description**

**TRUE**: Events that meet the filter are returned to the client. **FALSE**: Events that meet the filter are not returned to the client.

#### type

```
SecurityAudit_FilterType SecurityAudit_Filter::type
```

**Description**

Filter type.

#### value

```
const char** SecurityAudit_Filter::value
```

**Description**

Event filter value.

#### valueCount

```
uint64_t SecurityAudit_Filter::valueCount
```

**Description**

Number of filter values.
