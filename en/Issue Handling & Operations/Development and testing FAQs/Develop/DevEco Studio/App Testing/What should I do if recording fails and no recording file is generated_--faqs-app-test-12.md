---
title: "What should I do if recording fails and no recording file is generated?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-test-12
fileName: faqs-app-test-12
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > App Testing"
updated: "2026-05-15 01:46:28"
---
# What should I do if recording fails and no recording file is generated?

**Possible Causes**

The **uitest** capability on which the recording capability depends is occupied by another program.

**Solution**

Restart the mobile phone or run the following command to kill the service:

```
hdc shell killall -9 uitest
```
