---
title: "What should I do if 'Property xxx does not exist on type 'typeof BuildProfile' is reported during compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-69
fileName: faqs-compiling-and-building-69
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:38"
---
# What should I do if "Property xxx does not exist on type 'typeof BuildProfile' is reported during compilation?

**Scenario 1:**

The custom parameter **BuildProfile** is used without exception occurring at compile time, but the build fails and "Property xxx does not exist on type 'typeof BuildProfile'" is reported.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/7XEfZYIVQgizLju5PVI5HQ/en-us_image_0000002194158752.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=4027A4A7126939C61AC825A5226F94F298967113BB25CCC7368A41EAE35697F3)

**Solution**

Check whether the key values of the custom parameters configured in **targets** > **buildProfileFields** in the **build-profile.json5** file of the current module are the same. If they are different, change them to the same.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/q2dj8WzWToGZc1aMMDggcQ/en-us_image_0000002229604129.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CB0D80C08B5A0C78206B522857228336FB1B8B1F8E2AB619190239106A6D0F7)

**Scenario 2:**

The external API provided by the local HSP module uses a custom parameter **buildProfileFields** which is not defined in the HAP, causing the compilation failure, with the message "Property '*XX*' does not exist on type 'typeof BuildProfile'".

**Solution**

You can use either of the following methods to solve this problem:

1. Configure the same custom parameter **BuildProfileFields** in the HAP as in the HSP.

2. Configure the same custom parameter **buildProfileFields** in the project-level **build-profile.json5** file. In this way, the custom parameter in the HSP takes effect globally.

**Scenario 3:**

The used custom parameter **BuildProfile** is marked in red by the compiler, causing the build failure, with the message "Property xxx does not exist on type 'ypeof BuildProfile'".

**Solution**

Ensure that the custom parameter is added to **buildProfileFields** in the **build-profile.json5** file of the current module.
