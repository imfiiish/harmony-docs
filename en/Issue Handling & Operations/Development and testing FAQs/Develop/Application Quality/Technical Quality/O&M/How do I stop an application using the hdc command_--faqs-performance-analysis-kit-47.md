---
title: "How do I stop an application using the hdc command?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-performance-analysis-kit-47
fileName: faqs-performance-analysis-kit-47
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Quality > Technical Quality > O&M"
updated: "2026-05-15 01:46:56"
---
# How do I stop an application using the hdc command?

Run the following command to stop an application:

```
hdc shell aa force-stop <bundleName>
```

If the message "force stop process successfully" is displayed, the application is stopped successfully.

Refer to the sample code below.

```
hdc shell aa force-stop com.example.myapplication
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/IhiOzeCBSJOn7GblUA8mCA/en-us_image_0000002194158796.png?HW-CC-KV=V1&HW-CC-Date=20261205T130702Z&HW-CC-Expire=31536000000&HW-CC-Sign=3197050D03A1F685CFB19D268323FCB2BB0CC0FF4C07AF4E6751362C629F9D43)

**Reference**

[Ability Assistant](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/aa-tool)
