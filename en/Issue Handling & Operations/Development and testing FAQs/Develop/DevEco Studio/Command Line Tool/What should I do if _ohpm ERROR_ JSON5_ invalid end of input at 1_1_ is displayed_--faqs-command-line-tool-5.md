---
title: "What should I do if 'ohpm ERROR: JSON5: invalid end of input at 1:1' is displayed?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-command-line-tool-5
fileName: faqs-command-line-tool-5
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Command Line Tool"
updated: "2026-05-15 01:46:23"
---
# What should I do if "ohpm ERROR: JSON5: invalid end of input at 1:1" is displayed?

**Symptom**

The computer is not connected to the network. After DevEco Studio is upgraded to 5.0.1.600, the error message "ohpm ERROR: JSON5: invalid end of input at 1:1" is displayed.

**Solution**

Delete the **oh-package-lock.json5** file in the project directory and run the **ohpm clean**, **ohpm cache clean**, and **ohpm install --all** command.
