---
title: "Importing Mini Program Resources"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/convert-atomic-service-resources
fileName: convert-atomic-service-resources
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > Obtaining ASCF Development Tools > ASCF Plugin > ASCF DevEco Studio Plugin"
updated: "2026-11-19 02:50:18"
---
# Importing Mini Program Resources

You can import the resources from a mini program to convert it into an ASCF project.

1. On the top menu bar of DevEco Studio, choose **Tools** > **ASCF Devtools** > **ASCF Converter**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/O2xScb2ZSXuRhsmxUSgZew/en-us_image_0000002818195077.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=1317F4323726C4D16D3D4443DE8A965259C28C8365D153D40C38BD86A2476109)
2. Select the source code directory and output directory of the atomic service.
  Before conversion, ensure that the **ascf** directory is empty to prevent the existing code from being overwritten.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/8mVaT4q9QMGi3FFJA83LmA/en-us_image_0000002789035674.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAB84811E44B62EF73032363D9DBF7D80096C6FEE86EBE313D3737E42C9DDA48)
3. Configure the advanced settings.
  You can set the parameters to control the converter behavior. Currently, the following parameters are supported:
  - --logging=[level]
    Specifies the minimum log level, which can be **"debug"**, **"info"** (default), **"warn"**, or **"error"**.
  - --notaddtodo
    Ensures no TODO comments are added to the converted source code for unsupported APIs. You are advised to add this parameter to the compressed source code to prevent unnecessary comments.
4. Adapt to the atomic service.
  Make necessary adjustments to ensure that the features of your original mini program work seamlessly in your atomic service. For details, please refer to the [Development Guide](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/ascf-development-guide).
