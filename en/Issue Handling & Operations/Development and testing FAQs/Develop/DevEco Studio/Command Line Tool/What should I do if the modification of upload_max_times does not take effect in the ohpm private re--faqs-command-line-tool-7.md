---
title: "What should I do if the modification of upload_max_times does not take effect in the ohpm private repository?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-command-line-tool-7
fileName: faqs-command-line-tool-7
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Command Line Tool"
updated: "2026-05-15 01:46:25"
---
# What should I do if the modification of **upload_max_times** does not take effect in the ohpm private repository?

**Symptom**

The default value is 100. After the value is modified to 9999, the limit remains at 100.

**Solution**

[2024-03-05T19:17:41.123] [INFO] default - "deploy_root" environment variables: "OHPM_REPO_DEPLOY_ROOT = C:\Users\uhamc\AppData\Roaming\Huawei\ohpm-repo". PS C:\Users\uhamc> ohpm-repo start

[2024-03-05T19:18:10.555] [INFO] default - config file path: "C:\Users\uhamc\AppData\Roaming\Huawei\ohpm-repo\conf\config.yaml".

When ohpm-repo is started, it will print the configuration file path. Modify the configuration file and restart the service for changes to take effect.

**Reference**

[Setting the Configuration File](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration)
