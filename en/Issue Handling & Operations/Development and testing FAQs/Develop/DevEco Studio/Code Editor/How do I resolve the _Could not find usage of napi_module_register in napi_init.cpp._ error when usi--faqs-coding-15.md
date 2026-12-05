---
title: "How do I resolve the 'Could not find usage of napi_module_register in napi_init.cpp.' error when using the Node-API generation feature?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-coding-15
fileName: faqs-coding-15
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Code Editor"
updated: "2026-05-15 01:46:28"
---
# How do I resolve the "Could not find usage of napi_module_register in napi_init.cpp." error when using the Node-API generation feature?

**Symptom**

An error occurs for generating glue code when you right-click a function and choose **Generate...** > **NAPI** from the shortcut menu.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/D4HqIX5WRtmtZX4TGmtsnA/en-us_image_0000002229758437.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=24E42E5AE0C955B3D3CB5364ECAE4530FF4A13E741B77E6BC62C05A0D1927A7B)

**Solution**

Make sure the **napi_module_register** function is correctly called within the **RegisterEntryModule** function in the **napi_init.cpp** file. The parameter type of **napi_module_register** is **napi_module**. The following figure shows the sample code for **napi_module** initialization. Then, generate the Node-API again.

The field meanings are as follows:

**nm_version**: Node-API module version.

**nm_flags**: module attribute flag.

**nm_filename**: file name of the Node-API module.

**nm_register_func**: registration function.

**nm_modname**: module name.

**nm_priv**: pointer to private data.

**reserved**: reserved field.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/QmyngK9GQNaVhiU3dmtrQg/en-us_image_0000002519864254.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=48F24A487136E375078A6B840ED18CA519558FAF3BD7BDD157818F93EC30D5B4)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/EUVqPmWvQfqZNoq72ASHRg/en-us_image_0000002229603969.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FFC72FA3719B61153D194EB612C1CB88EFF3EF19FE85488FCC5C6CCAE42545E)
