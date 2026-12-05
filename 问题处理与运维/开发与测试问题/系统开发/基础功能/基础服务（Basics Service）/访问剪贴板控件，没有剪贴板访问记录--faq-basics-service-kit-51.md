---
title: "访问剪贴板控件，没有剪贴板访问记录"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faq-basics-service-kit-51
fileName: faq-basics-service-kit-51
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 基础功能 > 基础服务（Basics Service）"
updated: "2026-10-27 03:22:27"
---
# 访问剪贴板控件，没有剪贴板访问记录

#### 问题现象

在系统设置->隐私和安全->剪贴板->访问记录，没有问题应用的剪贴板访问记录。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/askljKZoRUOV4HPC1N4_tw/zh-cn_image_0000002658973157.png?HW-CC-KV=V1&HW-CC-Date=20261205T121441Z&HW-CC-Expire=31536000000&HW-CC-Sign=B764C89B30345D44458BCFA989618826937EF9DB81AFED58EABA06C7C5E144BA)

#### 背景知识

- ohos.permission.READ_PASTEBOARD：应用剪贴板权限，可允许应用读取剪贴板。
- 使用粘贴控件：允许应用在用户的授权下无提示地读取剪贴板数据。

#### 问题定位

hilog搜索accesstoken_service/Permission关键字，得到有如下的日志信息：

```
11-10 16:09:04.497  1559  1559 I C05A01/accesstoken_service/PermissionManager: [GetPermissionFlag:386]GetPermissionFlag called, tokenID: 537306917, permissionName: ohos.permission.READ_PASTEBOARD
11-10 16:09:04.497  1559  1559 E C05A01/accesstoken_service/PermissionPolicySet: [QueryPermissionFlag:329]Invalid params!
```

由日志可知，获取ohos.permission.READ_PASTEBOARD剪贴板权限异常。

#### 分析结论

获取剪贴板权限异常导致无法对剪贴板进行访问，从而没有访问记录。

#### 修改建议

1. 剪贴板属于受限开放权限，申请场景参考ohos.permission.READ_PASTEBOARD。在满足条件的基础上，可通过申请应用权限获取权限，进行剪贴操作。
2. 对于其他应用，读取剪贴板优先使用粘贴控件。
