---
title: "Render State Listening Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-node-render-monitor
fileName: errorcode-node-render-monitor
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > Error Codes > UI"
updated: "2026-12-02 11:58:25"
---
# Render State Listening Error Codes

This topic describes only module-specific error codes. For details about universal error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 161001 Number of Nodes Listening for Render State Exceeds the Limit

**Error Message**

The count of nodes monitoring render state is over the limitation.

**Description**

This error code is reported when the number of nodes registered to listen for render state exceeds the system limit.

**Possible Causes**

When the [on('nodeRenderState')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uiobserver#onnoderenderstate20) API is called to register a listener for the render state of nodes, the number of nodes registered for listening in a single UI instance exceeds the limit.

**Solution**

Ensure that no more than 64 nodes are registered to listen for the render state in a single UI instance.
