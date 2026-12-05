---
title: "What should I do if sdkmgr fails to download the Linux SDK in the pipeline scenario?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-development-environment-11
fileName: faqs-development-environment-11
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Environment Setup"
updated: "2026-05-15 01:46:25"
---
# What should I do if sdkmgr fails to download the Linux SDK in the pipeline scenario?

**Symptom**

When sdkmgr is used on Linux, the following error is displayed: "Failed to request URL https://devecostudio-dre.op.hicloud.com/sdkmanager/v5/hos/getSdkList".

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/UnmWbgQ0TEq8_qer8IpKCQ/en-us_image_0000002194158336.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=134EF481E7408CBBA8E6A81F1FCFA66688859D319132C6EE9F78FA243918D885)

**Solution**

This issue occurs when the country code for Linux is not set to China.

1. Open the CLI and go to the directory where sdkmgr is located.
  ```
  cd ${root directory of sdkmgr}/sdkmanager/bin
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/VaW6X6bUQDqEYYmYXhhpfQ/en-us_image_0000002229603729.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=19D60BE219ED2BE34CB7AAF4EE60E1354909C2E2D7AFF20B8A0206EC02C80060)
2. Open the sdkmgr file.
  ```
  vim sdkmgr
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/m27dN0NaSKOVFhbjiRLbhw/en-us_image_0000002229758205.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=063F1861A9B73AAEB048C4AD082FFB6B5FE9BF467A755D9F6076AD44B41E3CEA)
3. Append the country code -Duser.country=CN to -Dfile.encoding=UTF-8 on the last line.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/nyiTXQcoTHmT6OSEYEdLmw/en-us_image_0000002194317952.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=14BF50DB0E2AFC4B1BAF9D626501E69A23361D405A3DBF21BA684FB1F7F0DECD)
4. Save the changes and run the sdkmgr-related commands again to download the Linux SDK.
