---
title: "环境变量错误码"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-env
fileName: errorcode-env
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > 错误码 > UI界面"
updated: "2026-11-30 07:22:24"
---
# 环境变量错误码

以下仅介绍本模块特有错误码，通用错误码请参考[通用错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-universal)。

#### 140000 @Env无效键

**错误信息**

Invalid key for @Env

**错误描述**

[@Env](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-env-system-property#env)无效键。

**可能原因**

使用了@Env不支持的键。@Env仅接受预定义的[SystemProperties](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-env-system-property#systemproperties)和[SystemEnvKey<T>](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-env-system-property#systemenvkeyt)类型参数，传入不在支持范围内的键将触发此错误。详情见[@Env支持参数](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-env-system-property#env支持参数)。

**处理步骤**

确保@Env参数类型为[SystemProperties](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-env-system-property#systemproperties) | [SystemEnvKey<T>](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-env-system-property#systemenvkeyt)，详情见[@Env支持开发指南](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-env-system-property)。
