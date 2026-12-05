---
title: "FAQ"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-userguide-faq
fileName: ide-userguide-faq
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup"
updated: "2026-12-03 06:50:21"
---
# FAQ

#### What Should I Do If "Unable to Load External Compile_commands.json" Is Displayed During Project Synchronization After Batch Import and Batch Removal of .so Libraries?

**Symptom**

After the external project source code is imported, an "invalid JSON" error message is displayed during project synchronization.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/Y86cbc2iTiOawbL6oA0QNw/en-us_image_0000002793022712.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=2BD7A14E30219870095DF70B821B1991D0245AAD839C928C2A6056C8224AE6B7)

**Possible Causes**

The content format of the **compile_commands.json** file is incorrect. The file is not a valid JSON file.

**Solution**

Check the **compile_commands.json** file in the **build_ohos** directory and ensure that its content complies with the JSON array format.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/G4j5Uat7TSKSrxkvOpLysg/en-us_image_0000002821822655.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=38E3C447456146EAE15F6F9099444E79D51D2BB5BD65D06738D8A4F56C7DE961)
