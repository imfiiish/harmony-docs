---
title: "How do I check whether an application is a system application?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-performance-analysis-kit-18
fileName: faqs-performance-analysis-kit-18
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Quality > Technical Quality > O&M"
updated: "2026-05-15 01:46:51"
---
# How do I check whether an application is a system application?

1. Connect the device.
2. Run the following command to print logs (for details about how to obtain the bundle name, see bundleManager.getBundleInfoForSelf):
  ```
  hdc shell bm dump -n <Bundle Name>
  ```
3. If the value of isSystemApp is true, the current application is a system application.
  The following figures show part of the log:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/7682finVTwu-2nu7FrjEgA/en-us_image_0000002244305208.png?HW-CC-KV=V1&HW-CC-Date=20261205T130702Z&HW-CC-Expire=31536000000&HW-CC-Sign=73184026EB926021CA08368CFA789000AF7B2CA568EE7A3E9EC948DFC9CE7419)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/pZ6pJqSjQH6YT9NHrbSoHw/en-us_image_0000002279264169.png?HW-CC-KV=V1&HW-CC-Date=20261205T130702Z&HW-CC-Expire=31536000000&HW-CC-Sign=D664DC09A42A217DF23F66EEE94551274C851265048526F8BEFE1507C86A1D36)
