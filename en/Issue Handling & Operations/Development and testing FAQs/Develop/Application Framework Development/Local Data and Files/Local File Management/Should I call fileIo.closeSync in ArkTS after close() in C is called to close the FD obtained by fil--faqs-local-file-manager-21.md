---
title: "Should I call fileIo.closeSync in ArkTS after close() in C is called to close the FD obtained by fileIo.openSync?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-file-manager-21
fileName: faqs-local-file-manager-21
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local File Management"
updated: "2026-05-15 01:46:54"
---
# Should I call fileIo.closeSync in ArkTS after close() in C is called to close the FD obtained by fileIo.openSync?

Yes. After the FD (returned by **fileIo.openSync()**) passed from ArkTS to C is no longer required, you need to use **close()** to close the FD in C and use **fileIo.openSync()** to close the file in ArkTS. Since files passed across language boundaries require resource management from both sides, it is recommended to set the **null** value after closing the file to avoid repeated operations.
