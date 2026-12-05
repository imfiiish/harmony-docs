---
title: "开发准备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/dataguard-preparations
fileName: dataguard-preparations
lang: cn
section: "指南与API参考 > 指南 > 系统 > 安全 > Enterprise Data Guard Kit（企业数据保护服务）"
updated: "2026-11-30 07:13:57"
---
# 开发准备

#### 环境准备

- HarmonyOS系统：HarmonyOS NEXT Developer Beta1及以上。
- DevEco Studio版本：DevEco Studio NEXT Developer Beta1及以上。
- HarmonyOS SDK版本：HarmonyOS NEXT Developer Beta1 SDK及以上。

#### 申请资质

在开发应用前，需要在AppGallery Connect中配置项目和应用信息。包括：

- [注册账号](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-registration-0000002723008096)和[企业开发者实名认证](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-edrna-0000002752527889)。
- [创建项目](https://developer.huawei.com/consumer/cn/doc/app/agc-help-createproject-0000001100334664)和[创建HarmonyOS应用](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506)。
- [申请企业MDM应用发布证书](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-enterprise-mdm-cert-0000002283256801)和[申请企业MDM应用发布Profile](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-enterprise-mdm-profile-0000002248341094)。

#### 申请权限

在申请权限前，请确保符合[权限使用的基本原则](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-permission-mgmt-overview#权限使用的基本原则)。然后在工程模块对应的[module.json5配置文件](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file)中"requestPermissions"标签下申请实际所需的开发权限。

| 应用能力 | 使用场景 | 需要权限 |
| --- | --- | --- |
| 文件分级管控 | 企业应用进行公共目录扫描及设置文件扩展属性。 | ohos.permission.FILE_GUARD_MANAGER |
| 文件分级管控 | 企业应用下发文件管控策略。 | ohos.permission.SET_FILE_GUARD_POLICY |
| 文件分级管控 | 企业应用可以获取指定文件的写权限，并修改文件。 | ohos.permission.FILE_GUARD_FILE_WRITE |
| 企业恢复密钥 | 企业应用管理企业级恢复密钥。 | ohos.permission.ENTERPRISE_RECOVERY_KEY |
| 加密U盘管理 | 企业应用挂载或卸载加密U盘的加密区与交换区。 | ohos.permission.ENTERPRISE_ENCRYPT_BLOCK_DEVICE |

例如：

```
"requestPermissions": [
  {
    "name": "ohos.permission.FILE_GUARD_MANAGER"
  },
  {
    "name": "ohos.permission.SET_FILE_GUARD_POLICY"
  },
  {
    "name": "ohos.permission.FILE_GUARD_FILE_WRITE"
  },
  {
    "name": "ohos.permission.ENTERPRISE_RECOVERY_KEY"
  },
  {
    "name": "ohos.permission.ENTERPRISE_ENCRYPT_BLOCK_DEVICE"
  }
]
```
