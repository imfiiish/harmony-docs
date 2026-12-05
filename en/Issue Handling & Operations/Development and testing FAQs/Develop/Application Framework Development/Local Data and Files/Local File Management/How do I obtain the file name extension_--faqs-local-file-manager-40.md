---
title: "How do I obtain the file name extension?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-file-manager-40
fileName: faqs-local-file-manager-40
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local File Management"
updated: "2026-05-15 01:46:58"
---
# How do I obtain the file name extension?

You can use **fileIo.listFile** to obtain a list of files in a folder. The return value is an array of file names. You can obtain the file name extensions by processing the file name string. For example, you can use the **lastIndexOf()** method of the string to locate the position of the last dot (.) and use **substring()** to obtain the file name extension.
