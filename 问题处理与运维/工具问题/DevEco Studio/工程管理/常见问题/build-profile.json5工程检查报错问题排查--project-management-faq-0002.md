---
title: "build-profile.json5工程检查报错问题排查"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/project-management-faq-0002
fileName: project-management-faq-0002
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 工程管理 > 常见问题"
updated: "2026-10-27 03:15:18"
---
# build-profile.json5工程检查报错问题排查

**Q：工程检查报错，提示“Incorrect settings found in the build-profile.json5 file”。**

**A**：解决措施如下：

1. 工程级build-profile.json5文件配置可能存在错误，请根据以下规范检查并修改配置。特别注意compatibleSdkVersion、targetSdkVersion和runtimeOS的位置和填写格式。
  ```
      {
        "app": {
          "signingConfigs": [],
          "products": [
            {
              "name": "default",
              "signingConfig": "default",
              "compatibleSdkVersion": "5.0.0(12)", // Specify the minimum version compatible with HarmonyOS applications/services. The version number needs to be changed to "5.0.0 (12)", please use English carefully And ()
              "targetSdkVersion": "5.0.0(12)",     // Specify the target version for HarmonyOS applications/services. If not set, the default is compatibleSdkVersion
              "runtimeOS": "HarmonyOS",            // Designated as HarmonyOS/OpenHarmony
            }
          ],
          // ...
      }
  ```
2. 在工程级build-profile.json5的products下配置runtimeOS，请检查并删除模块级build-profile.json5文件中的runtimeOS字段。
