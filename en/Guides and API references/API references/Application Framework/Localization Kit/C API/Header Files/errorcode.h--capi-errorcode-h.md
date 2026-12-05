---
title: "errorcode.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-errorcode-h
fileName: capi-errorcode-h
lang: en
section: "Guides and API references > API references > Application Framework > Localization Kit > C API > Header Files"
updated: "2026-12-02 11:57:45"
---
# errorcode.h

#### Overview

Provides the error codes returned by internationalization APIs.

**References**: <i18n/errorcode.h>

**Library**: libohi18n.so

**System capability**: SystemCapability.Global.I18n

**Since**: 22

**Related module**: [i18n](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-i18n)

#### Summary

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [I18n_ErrorCode](#i18n_errorcode) | I18n_ErrorCode | Internationalization error code. |

#### Enum Description

#### I18n_ErrorCode

```
enum I18n_ErrorCode
```

**Description**

Internationalization error code.

**System capability**: SystemCapability.Global.I18n

**Since**: 22

| Value | Description |
| --- | --- |
| SUCCESS = 0 | Success. |
| ERROR_INVALID_PARAMETER = 8900001 | Invalid input parameter. |
| UNEXPECTED_ERROR = 8900050 | Unexpected error, for example, memory error. |
