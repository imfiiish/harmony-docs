---
title: "Does HarmonyOS restrict an application process from forking subprocesses? Does it allow executable files in applications to run (fork+exec) and read their own processes in ptrace mode? Will this method be restricted in the future?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ability-112
fileName: faqs-ability-112
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Framework > Ability"
updated: "2026-05-15 01:47:02"
---
# Does HarmonyOS restrict an application process from forking subprocesses? Does it allow executable files in applications to run (fork+exec) and read their own processes in ptrace mode? Will this method be restricted in the future?

**Solution**

The system restricts ordinary application from directly forking processes. On mobile devices, ordinary applications are not allowed to directly create processes.
