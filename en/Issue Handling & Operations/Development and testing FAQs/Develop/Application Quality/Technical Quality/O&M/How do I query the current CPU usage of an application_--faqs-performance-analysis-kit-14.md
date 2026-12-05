---
title: "How do I query the current CPU usage of an application?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-performance-analysis-kit-14
fileName: faqs-performance-analysis-kit-14
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Quality > Technical Quality > O&M"
updated: "2026-11-13 02:32:09"
---
# How do I query the current CPU usage of an application?

You can query the current CPU usage using either of the following methods:

In the code:

Use the **hidebug.getCpuUsage** API. The code snippet is as follows:

```
let cpuUsage: number = hidebug.getCpuUsage();
```

In the CLI:

- Complete Environment Setup for HarmonyOS Device Connector (hdc).
- Connect the devices properly.
  ```
  hidumper --cpuusage <pid>
  hidumper --cpuusage
  ```

**Reference**

[hidebug.getCpuUsage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hidebug#hidebuggetcpuusage9)

[hidumper](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hidumper)
