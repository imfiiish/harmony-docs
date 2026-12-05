---
title: "销户"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-deregistration-0000002271496197
fileName: agc-help-auth-deregistration-0000002271496197
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 认证服务"
updated: "2026-10-09 13:46:05"
---
# 销户

#### 前提条件

- 您需要在HarmonyOS 开发者中心开通认证服务。
- 您需要先在您的应用中集成SDK。

#### 开发步骤

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/g_qpGUTORg2kKRrIBeQMBg/zh-cn_image_0000002718929328.png?HW-CC-KV=V1&HW-CC-Date=20261205T121353Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D7ADF6905F9CF4B0131AA5D64C5A48919B2967E7CA1EADCE6818C595023D0FE)

当用户不再使用应用，可以注销当前用户。您需要调用[Auth.deleteUser](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-auth-0000002273777093#section197703751114)实现该功能，用户一旦被注销，将会在删除服务端侧用户信息的同时，清空客户端侧用户信息和Token。

```
import auth from '@hw-agconnect/auth';

auth.deleteUser();
```

对于销户操作，要求用户必须在5分钟内登录过应用才能执行。若登录已超时，请参见[账号重认证](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-reauthenticate-0000002271416149)先完成重认证。
