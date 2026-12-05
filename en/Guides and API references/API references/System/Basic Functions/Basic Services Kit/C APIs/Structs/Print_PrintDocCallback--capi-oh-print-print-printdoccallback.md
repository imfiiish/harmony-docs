---
title: "Print_PrintDocCallback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print-print-printdoccallback
fileName: capi-oh-print-print-printdoccallback
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# Print_PrintDocCallback

```
typedef struct {...} Print_PrintDocCallback
```

#### Overview

Represents a callback for the printed document. This API can be used by native apps written in C or C++ to provide file generation and task status receiving capabilities for the print framework.

**Since**: 13

**Related module**: [OH_Print](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-print)

**Header file**: [ohprint.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Print_OnStartLayoutWrite](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h#print_onstartlayoutwrite) startLayoutWriteCb | Callback invoked when the file write-back starts. When the file write-back starts, the system calls this callback to instruct the app to write the content to be printed. |
| [Print_OnJobStateChanged](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohprint-h#print_onjobstatechanged) jobStateChangedCb | Callback invoked when the print job state changes. When the print job state changes, the system invokes this callback to notify the app of the change. |
