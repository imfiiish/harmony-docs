---
title: "How do I query the PID of an application process?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ability-81
fileName: faqs-ability-81
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Framework > Ability"
updated: "2026-05-15 01:47:00"
---
# How do I query the PID of an application process?

You can obtain the information in either of the following ways:

- Method 1: Run shell commands.
  To view information about all running processes, run the **hdc shell** command to enter the CLI of the device, and then run the **ps -ef** command.
- Method 2: Call the process related API.
  ```
  import { process } from '@kit.ArkTS';
  
  let pid = process.pid;
  ```
