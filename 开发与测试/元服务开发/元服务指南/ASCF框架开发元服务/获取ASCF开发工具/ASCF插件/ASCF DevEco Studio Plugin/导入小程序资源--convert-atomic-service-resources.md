---
title: "导入小程序资源"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/convert-atomic-service-resources
fileName: convert-atomic-service-resources
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ASCF框架开发元服务 > 获取ASCF开发工具 > ASCF插件 > ASCF DevEco Studio Plugin"
updated: "2026-11-27 07:15:02"
---
# 导入小程序资源

开发者可以通过导入小程序的资源，来构建元服务。

1. 在DevEco Studio顶部菜单栏中选择“**Tools**> **ASCF Devtools** > **ASCF Converter**”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/VE4erkbRSEW0U6jOAKGV7w/zh-cn_image_0000002797159468.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=10EB75BDDEAC8BEC3D4CDFD8DE90C7843E216500C2C8F00CBB23828AD5658E25)
2. 选择元服务源码目录和输出目录。
  在转换之前，请确保ascf目录为空，避免覆盖已有的代码。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/LWQm5x-jTAKvxj8uRSMvJg/zh-cn_image_0000002796999528.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=46574FB1E3C79B114F09AB7A6216C9559F15CC4CB85E052DBE404357D40B712C)
3. 配置高级设置。
  可以通过填写对应参数控制转换器行为。当前支持以下参数：
  - --logging=[level]
    用于控制日志最低打印级别，level可取值为["debug" | "info" | "warn" | "error"]，默认级别为"info"。
  - --notaddtodo
    用于控制在转换后的源码中，不支持的接口处不添加注释。建议在压缩后的源码中添加此参数以防止不必要的注释干扰。
4. 适配元服务。
  转换完成后，部分元服务的业务实现方式可能与原小程序存在差异。请参考[开发指南](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/ascf-development-guide)，对相关功能和要求进行适配调整。
