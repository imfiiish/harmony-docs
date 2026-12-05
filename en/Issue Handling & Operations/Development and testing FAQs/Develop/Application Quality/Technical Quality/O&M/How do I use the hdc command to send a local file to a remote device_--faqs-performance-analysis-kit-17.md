---
title: "How do I use the hdc command to send a local file to a remote device?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-performance-analysis-kit-17
fileName: faqs-performance-analysis-kit-17
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Quality > Technical Quality > O&M"
updated: "2026-05-15 01:46:50"
---
# How do I use the hdc command to send a local file to a remote device?

To send a local file to a remote device, run the following command:

```
hdc file send local remote
```

In this command, *local* specifies the path of the local file, and **remote** specifies the path in the remote device.

Example:

```
hdc file send E:\example.txt /data/local/tmp/example.txt
```

**Reference**

[hdc](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hdc#transferring-files)
