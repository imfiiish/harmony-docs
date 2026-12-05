---
title: "How can I view the memory information of the TaskPool thread during Snapshot template recording?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-profiler-15
fileName: faqs-profiler-15
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Profiling Your App/Service"
updated: "2026-05-15 01:46:30"
---
# How can I view the memory information of the TaskPool thread during Snapshot template recording?

**Symptom**

When the Snapshot template is recorded, the memory information of the TaskPool thread cannot be viewed.

**Possible Causes**

The Snapshot template supports only the dump of the VM heap memory of the main thread.

**Solution**

You can run the **hidumper --mem-jsheap ${pid} -T ${tid}** command to obtain the VM heap memory of the specified JS thread in the specified process. After the file is generated, import the file to Profiler for viewing. For details, see [Querying VM Heap Memory](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hidumper#querying-vm-heap-memory).
