---
title: "What should I do if 'decrypt data failed. error: Unsupported state or unable to authenticate data' is displayed when ohpm-repo uses the mysqlDB plugin to connect to MySQL?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-command-line-tool-4
fileName: faqs-command-line-tool-4
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Command Line Tool"
updated: "2026-05-15 01:46:22"
---
# What should I do if "decrypt data failed. error: Unsupported state or unable to authenticate data" is displayed when ohpm-repo uses the mysqlDB plugin to connect to MySQL?

Delete the **.deploy_root** file in the root directory of the ohpm-repo private repository, specify the encryption component, and execute the **start** command again.

**Reference**

[ohpm-repo start](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-start)
