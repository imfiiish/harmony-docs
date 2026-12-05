---
title: "Error Codes for Dynamic Attribute Configuration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-attributemodifier
fileName: errorcode-attributemodifier
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > Error Codes > UI"
updated: "2026-12-02 11:58:37"
---
# Error Codes for Dynamic Attribute Configuration

This topic describes only module-specific error codes. For details about universal error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 100201 attributeModifier Not Supported by Some APIs

**Error Message**

Something not supported in attributeModifier scenario.

**Description**

This error code is reported when some APIs do not support the configuration of [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier). For details, see [attributeModifier Support for Attributes and Events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-user-defined-extension-attributemodifier#attributemodifier-support-for-attributes-and-events).

**Possible Causes**

Some APIs do not support the configuration of **attributeModifier**.

**Solution**

Stop using these APIs based on the error code information. For details, see [Using AttributeModifier to Set Component Dynamic Attributes Causes JS Crash](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-attribute-modifier-faq#using-attributemodifier-to-set-component-dynamic-attributes-causes-js-crash).
