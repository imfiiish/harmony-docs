---
title: "How do I resolve the 'Failed to generate NAPI, check the napi_init.cpp file and try again.' error when using the Node-API generation feature?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-coding-14
fileName: faqs-coding-14
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Code Editor"
updated: "2026-05-15 01:46:27"
---
# How do I resolve the "Failed to generate NAPI, check the napi_init.cpp file and try again." error when using the Node-API generation feature?

**Symptom**

An error occurs for generating glue code when you right-click a function and choose **Generate...** > **NAPI** from the shortcut menu.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/NQr6oJwzQoye3ma0xTbqwg/en-us_image_0000002229604349.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=11931485694513FFA81753E6C251258A57BCD4F7B5344C2E5EEAC308C4D80D4F)

**Solution**

Make sure the **napi_property_descriptor** variable is properly initialized in the **Init** function of the **napi_init.cpp** file. If the variable is not initialized, add **napi_property_descriptor desc[] = {};** and generate the Node-API again.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/rlR3Yaq9SjKRIqdjZHD6aQ/en-us_image_0000002194318564.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D90965DB5705B65335C2A6F1BB67BCD674D1902425EE39173919EAEE101E5E5)
