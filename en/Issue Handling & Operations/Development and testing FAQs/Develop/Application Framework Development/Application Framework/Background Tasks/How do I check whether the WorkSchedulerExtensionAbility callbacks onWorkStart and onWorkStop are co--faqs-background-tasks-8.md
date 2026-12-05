---
title: "How do I check whether the WorkSchedulerExtensionAbility callbacks onWorkStart and onWorkStop are correctly implemented?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-background-tasks-8
fileName: faqs-background-tasks-8
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Framework > Background Tasks"
updated: "2026-05-15 01:46:49"
---
# How do I check whether the WorkSchedulerExtensionAbility callbacks onWorkStart and onWorkStop are correctly implemented?

After the deferred task is requested, its callback can be triggered only when the required conditions are met. To quickly perform the verification, trigger the callback manually using the following hidumper command.

```
hdc shell hidumper -s 1904 -a '-t com.hmos.workschedulerdemo MyWorkSchedulerExtensionAbility'
```

Replace **com.hmos.workschedulerdemo** and **MyWorkSchedulerExtensionAbility** with the actual bundle name and ability name of the application.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/Lh3BaHOMRwWi2MDMCFiPLA/en-us_image_0000002194317960.png?HW-CC-KV=V1&HW-CC-Date=20261205T130704Z&HW-CC-Expire=31536000000&HW-CC-Sign=53597DFA9C451CC852F37971391D990A63F28DA784D86333EF046A445AB15ED3)
