---
title: "What should I do if historical data fails to be imported?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-profiler-2
fileName: faqs-profiler-2
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Profiling Your App/Service"
updated: "2026-05-15 01:46:19"
---
# What should I do if historical data fails to be imported?

**Symptom**

When the Profiler **.insight** file exported from DevEco Studio of another version is used, any of the following exceptions occurs:

- Import failed.
- The lane is not displayed after import.
- No data is found after import.

**Solution**

The version of DevEco Studio used to import the file must be the same as that used to export the file.

You can determine the DevEco Studio version based on the **devEcoStudioBuildVersion** field in **manifest.json** in the **.insight** file.

The **.insight** file can be opened using common decompression software.
