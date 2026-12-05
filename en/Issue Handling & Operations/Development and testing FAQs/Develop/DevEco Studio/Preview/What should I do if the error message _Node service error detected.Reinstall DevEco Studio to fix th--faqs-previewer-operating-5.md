---
title: "What should I do if the error message 'Node service error detected.Reinstall DevEco Studio to fix the error.' is displayed during the Previewer startup?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-previewer-operating-5
fileName: faqs-previewer-operating-5
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Preview"
updated: "2026-05-15 01:46:22"
---
# What should I do if the error message "Node service error detected.Reinstall DevEco Studio to fix the error." is displayed during the Previewer startup?

**Symptom**

The attempt to launch the Previewer triggers the following error message in the PreviewerLog window: "Node service error detected.Reinstall DevEco Studio to fix the error."

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/0pHNlX25TAef-8EGuWojtw/en-us_image_0000002194318348.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=626AE336B36BA6D7A6D62BD3E4B8F7EDFAC5CB9FE017F7E193C32D4CDB8D8176)

**Solution**

- Solution 1: The built-in files of DevEco Studio may be damaged. Reinstall DevEco Studio.
- Solution 2: Make sure there is the 127.0.0.1 localhost configuration in the hosts file, whose path varies by platform:
  - Windows: C:\Windows\System32\drivers\etc\hosts
  - macOS: /private/etc/hosts
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/1sQkXqnlQp2XPEMwRIwUOw/en-us_image_0000002229758609.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=FEA555AAE2B5372AB17A3EC852A7DE187800039DDF03CF2C7E2599D7F46DBEAB)
- Solution 3: Restart the WinNAT service on Windows.
  Open the CLI or PowerShell as an administrator and run the following commands:
  1. Stop WinNAT.
    ```
    net stop winnat
    ```
  2. Start WinNAT.
    ```
    net start winnat
    ```
