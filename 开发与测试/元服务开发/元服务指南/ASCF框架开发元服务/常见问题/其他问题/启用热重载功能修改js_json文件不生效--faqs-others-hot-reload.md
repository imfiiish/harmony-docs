---
title: "启用热重载功能修改js/json文件不生效"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/faqs-others-hot-reload
fileName: faqs-others-hot-reload
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ASCF框架开发元服务 > 常见问题 > 其他问题"
updated: "2026-11-27 07:14:53"
---
# 启用热重载功能修改js/json文件不生效

**问题现象：**

修改js/json文件出现热重载功能不生效，日志报错：

```
BundleResourceLoader --> request -> fetch bundle resource from ascfDevServer failed, name: undefined, message: It is not allowed to access this domain
```

**可能原因：**

设备没有开启“开发中元服务豁免管控”选项。

**解决措施：**

在[开发者选项](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-developer-mode#section530763213432)中，开启“开发中元服务豁免管控”。

通过HiLog快速查看error日志方法：

1. 点击DevEco Studio底部的Log。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/v8bvQrpjQhmfRd-MxEgsow/zh-cn_image_0000002797159570.png?HW-CC-KV=V1&HW-CC-Date=20261205T121328Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC3D43A6D9E6F4051B427D460AB5E10CFBE9A3DBDD89C8DA6B102F3122F9A155)
2. 在搜索栏搜索“fetch bundle resource from ascfDevServer failed, name”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/DzzfAmpdSwi165VHhtdGwQ/zh-cn_image_0000002796999630.png?HW-CC-KV=V1&HW-CC-Date=20261205T121328Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8ADF5BBD18F685C57DA33BD0C62954017E9EC56D2CA4F1F2A586366830B3DD5)
