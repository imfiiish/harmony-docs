---
title: "Environment Variable Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-env
fileName: errorcode-env
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > Error Codes > UI"
updated: "2026-12-02 11:58:51"
---
# Environment Variable Error Codes

This topic describes only module-specific error codes. For details about universal error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 140000 Invalid Key for @Env

**Error Message**

Invalid key for @Env

**Description**

This error code is reported when there is an invalid key for [@Env](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-env-system-property#env).

**Possible Causes**

A key not supported by **@Env** is used. **@Env** accepts only the predefined [SystemProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-env-system-property#systemproperties) and [SystemEnvKey<T>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-env-system-property#systemenvkeyt) type parameters. Passing a key outside the supported range triggers this error. For details, see [Supported Parameters](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-env-system-property#supported-parameters).

**Solution**

Ensure that the type of the parameter supported by **@Env** is [SystemProperties](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-env-system-property#systemproperties) | [SystemEnvKey<T>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-env-system-property#systemenvkeyt). For details, see [@Env: Environment Variable](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-env-system-property).
