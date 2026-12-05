---
title: "What should I do if modifications to JS or JSON files do not take effect on hot reload?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/faqs-others-hot-reload
fileName: faqs-others-hot-reload
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > FAQs > Other"
updated: "2026-11-19 02:50:14"
---
# What should I do if modifications to JS or JSON files do not take effect on hot reload?

**Symptom**

The modifications to JS or JSON files do not take effect on hot reload. The log outputs this error as follows:

```
BundleResourceLoader --> request -> fetch bundle resource from ascfDevServer failed, name: undefined, message: It is not allowed to access this domain
```

**Possible causes**

The option **Waive restrictions for services under development** is disabled.

**Solution**

In [Developer options](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-developer-mode#section530763213432), enable **Waive restrictions for services under development**.

To quickly view error logs using HiLog:

1. Click **Log** at the bottom of DevEco Studio.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/6QRZabA8S8KFCfcYoBhJYw/en-us_image_0000002818195131.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=53121825A304DAE0927FB12AB302E154843385F4119E1DE5CDE02BC5EAB70EE8)
2. Search for **fetch bundle resource from ascfDevServer failed, name** in the search box.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/UHbYPyLCS6mmP7qP03c7Dg/en-us_image_0000002789035730.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B06C4A0387A8C078A682C0AED3728FD2BC027AF87D650FC4C47DE109C2194A8)
