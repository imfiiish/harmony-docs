---
title: "What should I do if 'please check deviceType or distroFilter/distributionFilter of the module' is reported during compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-20
fileName: faqs-compiling-and-building-20
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:32"
---
# What should I do if "please check deviceType or distroFilter/distributionFilter of the module" is reported during compilation?

**Symptom**

One of the following errors is reported during compilation in HarmonyOS DevEco Studio:

- Module: (xxx) and Module: (xxx) are entry, please check deviceType or distroFilter of the module.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/BQHIiKUkR_2Ln00h9CVoHw/en-us_image_0000002229604261.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA78DB0F0A6D4D20FBF03DA54EC7EF92FA3F468B6FA7DBA24C2E0E3B389BC578)
- Module: (xxx) and Module: (xxx) have the same moduleName, please check deviceType or distroFilter of the module.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/oo3-Ae0USzOVG9hLrV8YyQ/en-us_image_0000002194158880.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=DCD46DCAF072D2ADC78C9E6F4CB0368AABF908C0F470B6CA1215A73C0A9E4D85)
- Module: (xxx) and Module: (xxx) have the same packageName, please check deviceType or distroFilter of the module.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/15NHF1r1Tj2lTRS7fNnffg/en-us_image_0000002194318488.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=3780892A96684A05E30840731C4E134CC949DEE581F50A610FBB7BB79D832927)
- Module: (xxx) and Module: (xxx) have the same ability name.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/QJxLAdaiR4mjldFnt42PqQ/en-us_image_0000002194318492.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1B5ECD1BE8AE1B2ABFDBD1CF100C421B9B3B4FDFB6AE361E35FC9271B62F455)

**Solution**

- Modify the project configuration by referring to Logic for Checking HAP Uniqueness to ensure that the project meets the logic for checking HAP uniqueness during packaging.
- If only one device type exists in the project, ensure that the products corresponding to applyToProducts of different targets of the same module in the project-level build-profile.json5 file are different.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/p3es6SJtTLSjgiITm7olhQ/en-us_image_0000002194158884.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5EC9C5A14E1B1E09E5FB4C0E4D35DB42308A98261F50E2462422148835FD00C)
