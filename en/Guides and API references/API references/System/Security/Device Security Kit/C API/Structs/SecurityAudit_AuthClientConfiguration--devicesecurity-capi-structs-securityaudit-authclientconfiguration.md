---
title: "SecurityAudit_AuthClientConfiguration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-structs-securityaudit-authclientconfiguration
fileName: devicesecurity-capi-structs-securityaudit-authclientconfiguration
lang: en
section: "Guides and API references > API references > System > Security > Device Security Kit > C API > Structs"
updated: "2026-12-02 12:02:24"
---
# SecurityAudit_AuthClientConfiguration

#### Overview

This struct defines the default authentication policy that can be configured when an authentication client is created.

**Since:** 26.0.0

**Related module:** [SecurityAudit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityaudit)

**Header file:** [security_audit.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-security-audit-8h)

#### Summary

#### Member Variables

| Name | Type | Description |
| --- | --- | --- |
| timeoutAuthResult | [SecurityAudit_AuthResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityaudit#securityaudit_authresult) | Sets the default authentication result when an authentication event times out. - **SECURITY_AUDIT_AUTH_RESULT_ALLOW**: Allow upon timeout. - **SECURITY_AUDIT_AUTH_RESULT_DENY**: Deny upon timeout. |
