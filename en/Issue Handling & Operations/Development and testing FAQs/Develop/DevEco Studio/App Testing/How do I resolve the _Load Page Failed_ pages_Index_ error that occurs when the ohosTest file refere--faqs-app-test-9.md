---
title: "How do I resolve the 'Load Page Failed: pages/Index' error that occurs when the ohosTest file references the exported method of the startup page?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-test-9
fileName: faqs-app-test-9
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > App Testing"
updated: "2026-05-15 01:46:26"
---
# How do I resolve the "Load Page Failed: pages/Index" error that occurs when the ohosTest file references the exported method of the startup page?

**Symptom**

When the ohosTest file references the exported method from the launch page and an attempt is made to launch the ability that contains the startup page, a JS crash occurs with the "Load Page Failed: pages/Index" error message during the test execution.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/k0WmfT7kQwC4EpPArFPS9g/en-us_image_0000002229604273.png?HW-CC-KV=V1&HW-CC-Date=20261205T130725Z&HW-CC-Expire=31536000000&HW-CC-Sign=8CB1FD9AFF6C5C55DAFDA518E10139C211CF8288B70DDA9B4461FA2487DB465F)**Solution**

When launching the ability that contains the startup page, explicitly specify the name of the current module. Run the test again.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/8_MPfXm1QgOZSaLg4-FT4w/en-us_image_0000002194158896.png?HW-CC-KV=V1&HW-CC-Date=20261205T130725Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB17D121A0D61729FC086C16F91A6675FAB96F3C4B362F1E2431600EA5112D11)
