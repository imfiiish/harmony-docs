---
title: "How do I start a UIAbility using the hdc command?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-performance-analysis-kit-45
fileName: faqs-performance-analysis-kit-45
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Quality > Technical Quality > O&M"
updated: "2026-05-15 01:46:55"
---
# How do I start a UIAbility using the hdc command?

Run the following command to start the specified UIAbility:

```
hdc shell aa start -a <UIAbility Name> -b <Bundle Name>
```

If the ability is started, "start ability successfully." is returned; otherwise, the error message "error: failed to start ability." and the corresponding error information are returned.

Refer to the sample code below.

```
hdc shell aa start -a EntryAbility -b com.example.myapplication
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/pb6jYNLhTKe0_d9Frf2NSw/en-us_image_0000002229758597.png?HW-CC-KV=V1&HW-CC-Date=20261205T130702Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F95CD9758DAC57A6900FDE81B84C86EFE0A0B304D31BEEC63E6C30CB4EC5B90)

**Reference**

[Ability Assistant](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/aa-tool)
