---
title: "What should I do if npm package installation fails?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-development-environment-8
fileName: faqs-development-environment-8
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Environment Setup"
updated: "2026-05-15 01:46:23"
---
# What should I do if npm package installation fails?

**Symptom**

Running the **npm install** command to install an npm package returns an error message.

**Solution**

Run the following command to set the URL of the npm repository and then try the installation again:

```
npm config set @ohos:registry=https://repo.harmonyos.com/npm/
```
