---
title: "开发准备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/enterprisethreatprotection-prepare
fileName: enterprisethreatprotection-prepare
lang: cn
section: "指南与API参考 > 指南 > 系统 > 安全 > Enterprise Threat Protection Kit（企业威胁防护服务）"
updated: "2026-11-30 07:13:57"
---
# 开发准备

#### 申请资质

在开发应用前，需要在AppGallery Connect中配置项目和应用信息。包括：

- [注册账号](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-registration-0000002723008096)和[企业开发者实名认证](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-edrna-0000002752527889)。
- [创建项目](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506)和[创建HarmonyOS应用](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506)。
- [申请企业应用发布证书](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-enterprise-cert-0000002248177978)和[申请企业应用发布Profile](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-enterprise-profile-0000002248181282)。

#### 申请权限

在申请权限前，请保证符合[权限使用的基本原则](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-permission-mgmt-overview#权限使用的基本原则)。随后在工程模块对应的[module.json5配置文件](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file)中"requestPermissions"标签下声明实际所需的开发权限。使用病毒检测与处置能力，则应申请[ohos.permission.SCAN_REMEDIATE_VIRUS](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/permissions-for-enterprise-apps#ohospermissionscan_remediate_virus)权限，此权限仅面向企业杀毒软件开放申请。权限申请代码示例如下：

```
"requestPermissions": [
  {
    "name": "ohos.permission.SCAN_REMEDIATE_VIRUS"
  }
]
```
