---
title: "How do I take a snapshot or obtain an album using the hdc command?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-performance-analysis-kit-49
fileName: faqs-performance-analysis-kit-49
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Quality > Technical Quality > O&M"
updated: "2026-05-15 01:46:56"
---
# How do I take a snapshot or obtain an album using the hdc command?

1. Take a snapshot:
  ```
  hdc shell snapshot_display -f /data/local/tmp/test111.jpeg # -f specifies the path of the image on the device. If this parameter is not specified, the default directory is displayed after the command is executed.
  hdc file recv /data/local/tmp/test111.jpeg /data/local/tmp
  ```
2. Obtain the system album:
  ```
  hdc file recv /storage/media/100/local/files/Photo # Obtain the album to the directory where the command is executed.
  ```
