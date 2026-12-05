---
title: "What should I do if cpp crash is logged with error 'resolveBufferCallback get buffer failed' when multiple HSPs are loaded?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-package-structure-66
fileName: faqs-package-structure-66
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Package Structure"
updated: "2026-05-15 01:46:37"
---
# What should I do if cpp crash is logged with error "resolveBufferCallback get buffer failed" when multiple HSPs are loaded?

This issue is caused by a failure in parsing the HSP. Common causes include installation failures, lack of files, lack of permissions, and security memory check failures. Locate and resolve the issue based on the error information. Reinstalling the application often resolves this issue.

| **Error Log** | Suggestion |
| --- | --- |
| realHapPath is empty | Failed to obtain information about the installation package. You are advised to reinstall the application. |
| transform real path error: ERROR, pathName: PATH | Failed to parse the path using the **realpath()** function.**ERROR** indicates the error information, and **PATH** indicates the path of the HSP. You are advised to reinstall the application. |
| CreateFileMapper, mmap failed, errno ERROR. fileName: FILENAME | Failed to map the memory using the **mmap()** function. **ERROR** indicates the error information, and **FILENAME** indicates the file name. Common causes include insufficient system memory or unsigned files. |
