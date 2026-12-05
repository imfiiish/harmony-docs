---
title: "What should I do if a cppcrash is reported during the test run because the ohosTest file references the method of the entry module?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-test-8
fileName: faqs-app-test-8
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > App Testing"
updated: "2026-05-15 01:46:25"
---
# What should I do if a cppcrash is reported during the test run because the ohosTest file references the method of the entry module?

**Symptom**

If the **ohosTest** file references the method of the **entry** module, which contains worker loading in common mode (for example, **"entry/ets/workers/Worker.ets"**), cppcrash is reported during the test run.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/I6WUm_xmSfuaYJYkI-cV2w/en-us_image_0000002194318400.png?HW-CC-KV=V1&HW-CC-Date=20261205T130725Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE0498EE63B0826797C4C7AEE67E494269A306110556FF24FE0677789727B082)

**Solution**

Change the path mode of the instantiated worker in **entry** to the path loading mode with @ or relative path loading mode. Then, run the test again.

- Path loading mode with @ ("@entry/ets/workers/Worker.ets"):
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/xiIWCAjPRtm51aPH9HGEug/en-us_image_0000002194158792.png?HW-CC-KV=V1&HW-CC-Date=20261205T130725Z&HW-CC-Expire=31536000000&HW-CC-Sign=1ADB25AE3837F0FA6C971CDFE2F7DCA9AD0E87E82BE19F3D8B98B495A351C1DC)
- Relative path loading mode ("../workers/Worker.ets"):
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/YHn83hdYRS-XnNbjrmK3Fg/en-us_image_0000002229758665.png?HW-CC-KV=V1&HW-CC-Date=20261205T130725Z&HW-CC-Expire=31536000000&HW-CC-Sign=47F0A7CE173F4120D63837A11FD23A7566142964873AFC2C42966D03F4507DED)
