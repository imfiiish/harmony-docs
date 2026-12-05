---
title: "Failure to Launch a Third-Party App"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-faq-2
fileName: scenario-fusion-faq-2
lang: en
section: "Guides and API references > Guides > Application Services > Scenario Fusion Kit > Scenario Fusion Kit FAQs"
updated: "2026-12-02 11:48:47"
---
# Failure to Launch a Third-Party App

**Symptom**

Error log example:

```
startAbility failed, code is 16000018, message is The application is not allow jumping to other applications when api version is above 11.
```

**Solution**

Run the following command to enable app launch.

```
hdc shell param set persist.sys.abilityms.support.start_other_app true
```
