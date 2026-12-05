---
title: "What should I do if 'The reason and usedScene attributes are mandatory for user_grant permissions' is reported during compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-38
fileName: faqs-compiling-and-building-38
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:35"
---
# What should I do if "The reason and usedScene attributes are mandatory for user_grant permissions" is reported during compilation?

**Symptom**

DevEco Studio compilation fails and "The reason and usedScene attributes are mandatory for user_grant permissions" is reported.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/i3C8bQNNQ1Cfbk1DINf6WQ/en-us_image_0000002194158568.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=D02BDEEFC07A66AFA23BF9BEAD54E24283EBB023BE8674809EFE6591E1486550)

**Possible Causes**

In DevEco Studio NEXT Developer Preview2 and later versions, the following rule is added: In an application package, the permission list **requestPermissions** under the module of all **Entry.hap** and **Feature.hap** must be specified. (**requestPermissions** can be left empty. If it is not empty, the **name** field is mandatory. For the **user_grant** permissions, the **reason** and **usedScene** fields are mandatory.)

**Solution**

Open the corresponding **module.json5** file and supplement the **reason** and **usedScene** fields under **requestPermissions**. Example:

```
"requestPermissions": [
  {
    "name": "ohos.permission.READ_IMAGEVIDEO",
    "reason": "$string:module_desc",
    "usedScene": {
      "abilities": [
        "EntryAbility"
      ],
      "when": "inuse"
    }
  }
],
```
