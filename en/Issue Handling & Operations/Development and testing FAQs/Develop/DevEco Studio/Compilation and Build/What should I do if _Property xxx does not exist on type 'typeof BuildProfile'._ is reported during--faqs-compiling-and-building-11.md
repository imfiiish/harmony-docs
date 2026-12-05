---
title: "What should I do if 'Property xxx does not exist on type 'typeof BuildProfile'.' is reported during compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-11
fileName: faqs-compiling-and-building-11
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:25"
---
# What should I do if "Property xxx does not exist on type 'typeof BuildProfile'." is reported during compilation?

**Symptom 1**

The custom parameter **BuildProfile** is used without exception occurring at compile time, but the build fails and "Property xxx does not exist on type 'typeof BuildProfile'" is reported.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/Lu0PUmuPSlOXJ35QNhrBHA/en-us_image_0000002229604165.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF01E0399013E117D33A20AD1BC6BF583F75EE8C050853B18DB426B78249A30B)

**Solution**

Check whether the key values of the custom parameters configured under **targets** > **buildProfileFields** in **build-profile.json5** of the current module are the same. If not, set the same key values for all **buildProfileFields** in **targets**.

The following example shows an incorrect configuration that causes the compilation error:

```
"targets": [
  {
    "name": "default",
    "config": {
      "buildOption": {
        "arkOptions": {
          "buildProfileFields": {
            "targetName": "default"
          }
        }
      }
    }
  },
  {
    "name": "default1",
    "config": {
      "buildOption": {
        "arkOptions": {
          "buildProfileFields": {
            "targetName1": "default1"
          }
        }
      }
    }
  }
]
```

Change the key values of all **buildProfileFields** in **targets** to the same. For example, change the key values to **targetName**.

**Symptom 2**

The custom parameter **BuildProfile** used is marked red by the compiler, and the build fails with "Property xxx does not exist on type 'typeof BuildProfile'." reported.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/UjSJwMSUTZuQINiMULZURA/en-us_image_0000002194318396.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC7B93AFDDDD0990E28427BB66E58DB14DDD947F1AE8D8CDB13558CB1AF6E212)

**Solution**

Check the **build-profile.json5** file of the current module and ensure that the custom parameters have been added to **buildProfileFields**.
