---
title: "How do I resolve the 'proxy data is duplicated' build error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-112
fileName: faqs-compiling-and-building-112
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:40"
---
# How do I resolve the "proxy data is duplicated" build error?

**Symptom**

When an App Pack is packaged, the message "uri datashareproxy://bundleName/** in proxy data is duplicated" is displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/XjujEUBKRKuZglGv3R-WBA/en-us_image_0000002229758777.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A278B6CB7BB08109285BC67E0FFD6DEEE4413DA1003B5CFFA728FBB3CE785FD)

**Solution**

The **proxyData** field lists the data proxies provided by the module and is only allowed to be configured in **entry** and **feature** modules. The URIs configured in different **proxyData** configurations must be unique. In light of this, if the preceding issue occurs, make sure there are no duplicate URIs across different modules.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/k_QeK-hER3aHluKHEcM1Mg/en-us_image_0000002194158904.png?HW-CC-KV=V1&HW-CC-Date=20261205T130722Z&HW-CC-Expire=31536000000&HW-CC-Sign=33F31A8F79252E62FB23A5B39BA8B947A007A58D50352426BD524425677A3EAF)
