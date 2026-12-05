---
title: "代码签名信息查询场景（C/C++）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/devicesecurity-audit-acquirecodesign-c
fileName: devicesecurity-audit-acquirecodesign-c
lang: cn
section: "指南与API参考 > 指南 > 系统 > 安全 > Device Security Kit（设备安全服务） > 安全审计"
updated: "2026-11-30 07:14:54"
---
# 代码签名信息查询场景（C/C++）

从6.1.1(24)开始，新增提供文件代码签名信息查询接口，可以获取设备上已签名的文件签名信息。

#### 场景介绍

签名信息包括：应用ID、签发组织证书链、签名摘要、签名时间戳、签名使用的Hash算法。通过[HMS_SecurityAudit_AcquireCodeSign](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-capi-securityaudit#hms_securityaudit_acquirecodesign)接口，开发者应用可以获取代码签名信息，辅助开发者应用判断运行代码的完整性和安全性，从而有效防止恶意软件的运行，提升设备安全防护能力。

#### 约束和限制

1. 当前能力仅支持PC/2in1设备。
2. 调用HMS_SecurityAudit_AcquireCodeSign接口的应用程序需要具备读取目标代码签名文件的权限。

#### 业务流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/b2Vvh2ZAQo-eEOjP-sATNA/zh-cn_image_0000002826631967.png?HW-CC-KV=V1&HW-CC-Date=20261205T121151Z&HW-CC-Expire=31536000000&HW-CC-Sign=00F11D878525D9D03E09BDC6E02F1CE8DF8E8E1DAF57F20C1CC8FD32F90966E7)

**流程说明：**

1. 开发者应用调用获取文件代码签名信息接口HMS_SecurityAudit_AcquireCodeSign。
2. HMS_SecurityAudit_AcquireCodeSign接口同步返回应用所传入的文件对应的代码签名信息。

#### 接口说明

接口如下表，更多接口及使用方法请参见[API参考](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-capi-securityaudit#hms_securityaudit_acquirecodesign)。

| 接口名 | 描述 |
| --- | --- |
| int32_t [HMS_SecurityAudit_AcquireCodeSign](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-capi-securityaudit#hms_securityaudit_acquirecodesign)(char* path, char** outOwnedResult) | 获取输入的文件路径的代码签名信息。 |

#### 开发步骤

在开发准备过程中，需要申请权限：ohos.permission.QUERY_AUDIT_EVENT，只允许清单内的企业类应用申请该权限，申请方式请参考：[企业类应用可用权限](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/permissions-for-enterprise-apps)。

1. 在CMakeLists.txt中导入安全审计共享库，并链接该库。
  ```
  find_library(dsm-lib libsecurityaudit_ndk.z.so)
  target_link_libraries(entry PUBLIC libace_napi.z.so ${dsm-lib})
  ```
2. 导入安全审计的头文件。
  ```
  #include <cstdio>
  #include "DeviceSecurityKit/security_audit.h"
  ```
3. 开发者应用调用[HMS_SecurityAudit_AcquireCodeSign](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-capi-securityaudit#hms_securityaudit_acquirecodesign)接口，获取所传入的文件对应的代码签名信息，并在处理完接口返回的代码签名信息后释放出入参内存。
  ```
  char *result = nullptr;
  const char *path = "test";
  // ...
  int32_t ret = HMS_SecurityAudit_AcquireCodeSign(const_cast<char*>(path), &result);
  if (ret == 0 && result != nullptr) {
      printf("HMS_SecurityAudit_AcquireCodeSign result: %s\n", result);
  } else {
      printf("HMS_SecurityAudit_AcquireCodeSign failed with error: %d\n", ret);
  }
  // ...
  if (result != nullptr) {
      delete[] result;
      result = nullptr;
  }
  ```
