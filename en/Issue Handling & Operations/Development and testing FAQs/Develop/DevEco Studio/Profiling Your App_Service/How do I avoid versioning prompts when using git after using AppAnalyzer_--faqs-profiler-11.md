---
title: "How do I avoid versioning prompts when using git after using AppAnalyzer?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-profiler-11
fileName: faqs-profiler-11
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Profiling Your App/Service"
updated: "2026-05-15 01:46:28"
---
# How do I avoid versioning prompts when using git after using AppAnalyzer?

**Symptom**

1. After performing quality assessment on applications/atomic services using AppAnalyzer, git prompts that versioning is required.
2. The files referenced in the prompt are located under the /.appanalyzer directory in the project root directory.

**Possible Causes**

After AppAnalyzer completes quality assessment, it generates data in the final report. The data is stored under the **/.appanalyzer** directory in the project root directory.

**Solution**

Add the following directories to the .gitignore file:

```
/.appanalyzer
```
