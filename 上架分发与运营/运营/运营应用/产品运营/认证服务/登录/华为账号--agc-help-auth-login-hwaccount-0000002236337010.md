---
title: "华为账号"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-login-hwaccount-0000002236337010
fileName: agc-help-auth-login-hwaccount-0000002236337010
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 认证服务 > 登录"
updated: "2026-10-09 13:46:13"
---
# 华为账号

您可以在应用中集成华为账号认证方式，让您的用户可以使用自己的华为账号进行HarmonyOS 开发者中心身份验证。

#### 前提条件

- 您需要在HarmonyOS 开发者中心开通认证服务和申请华为账号权限。
- 您需要先在您的应用中集成SDK。

#### 配置应用签名公钥指纹

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 在左上角的下拉列表中选择您的应用/元服务。
3. 左侧导航栏选择“基础信息 > 基本信息”，点击“SHA256证书/公钥指纹”后的“添加公钥指纹”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/zSn24xITR-2mgHTCIjDJkg/zh-cn_image_0000002718930548.png?HW-CC-KV=V1&HW-CC-Date=20261205T121353Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5974E528C55D53C8EC3E9CD6105A719BCDA659555D062544CCDA77157B135D2)
4. 在“添加SHA256公钥指纹”窗口，“添加方式”选择“选择指纹”，然后选择应用/元服务使用的证书对应的指纹，点击“确认”。
  - 调试阶段请选择应用/元服务使用的调试证书指纹，发布阶段请选择应用/元服务使用的发布证书指纹。
  - 过期或废弃的证书不在此展示。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/S0L9tfJgTrmjq8cJy2ao-g/zh-cn_image_0000002719090462.png?HW-CC-KV=V1&HW-CC-Date=20261205T121353Z&HW-CC-Expire=31536000000&HW-CC-Sign=C75A552A0EFC1879DAD206981EB46EE7B17CDA845ABF9DD24501A1FC6555F683)
5. 指纹添加成功后，将展示在“SHA256证书/公钥指纹”栏。
  指纹最迟在25小时后生效。如您急需指纹生效，请执行下一步操作。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/mb9tHggWQba_IxyEIWKoFw/zh-cn_image_0000002748610445.png?HW-CC-KV=V1&HW-CC-Date=20261205T121353Z&HW-CC-Expire=31536000000&HW-CC-Sign=81188BF82CED929C16BABFF5EB2783B14AD5FBA71E297C4C7EF646D8EA981B16)
6. （可选）如果希望配置的公钥指纹快速生效，请在指纹成功配置10分钟后，通过改变应用/元服务工程“app.json5”文件中的“versionCode”字段的值触发指纹生效。例如，原先值为“1000000”，修改为“1000001”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/59DAEy4TRyi9UZofn5OCwA/zh-cn_image_0000002748528983.png?HW-CC-KV=V1&HW-CC-Date=20261205T121353Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C1CDD63BA756318A8D44D494A1138269FC3C0B21E0D713028C9C743917B532E)

#### 配置Client ID

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 在左上角的下拉列表中选择您的应用/元服务。
3. 左侧导航栏选择“基础信息 > 基本信息”，获取“OAuth 2.0客户端ID”后的Client ID值。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/mPD7lX1_TpmCevttOZoC1g/zh-cn_image_0000002757096103.png?HW-CC-KV=V1&HW-CC-Date=20261205T121353Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B41AC62F810CE6BF4844539995DBC63DCD2AB061C2F332C7214C297EBE5B3A4)
4. 在工程中“entry”模块的“module.json5”文件中，新增metadata，配置name为client_id，value为上一步获取的Client ID的值。示例如下：
  ```
  "module": {
    "name": "xxx",
    "type": "entry",
    "description": "xxx",
    "mainElement": "xxx",
    "deviceTypes": [],
    "pages": "xxx",
    "abilities": [],
    "metadata": [ // 配置信息如下
      {
        "name": "client_id",
        "value": "xxx"
      }
    ]
  }
  ```

#### 开发步骤

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/46b67LWZTyCJDTL3koko0w/zh-cn_image_0000002748530367.png?HW-CC-KV=V1&HW-CC-Date=20261205T121353Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0E763ED6541482F3192CFF26161241E8F5B0585A6F7482B66D1FEE2B2F8CF0D)

调用

Auth.signIn

，登录华为账号。

```
import auth from '@hw-agconnect/auth';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

auth.signIn({
  autoCreateUser: true,
  "credentialInfo": {
    "kind": 'hwid'
  }
}).then(signInResult => {
    hilog.info(0x0000, 'testTag', '%{public}s',  `signInHwid success. result: ${signInResult.getUser().getUid()}`);
  })
  .catch((error: BusinessError) => {
    hilog.error(0x0000, 'testTag', '%{public}s', `signInHwid error, Code: ${error.code}, message: ${error.message}`);
  })
```

#### 更多信息

- 您如果想让用户可以使用多个账号登录您的应用，可以将多个账号进行关联。
- 当用户不需要使用应用，或者需要切换其他账号登录认证，可以先执行登出。
- 当用户需要注销当前用户，可以进行销户。
- 对于销户、修改密码、关联账号以及重置手机账号和邮箱账号等敏感操作，为了提高安全性，需要用户必须在5分钟内登录过才能执行。如果用户执行敏感操作时登录超过5分钟，需要账号重认证后再执行敏感操作。
- 您可以参考异常处理实现自己的异常处理机制，从而减少异常情况的发生。
- 您可以使用云函数触发器来接收用户注册、登录、销户等关键事件，从而扩展认证服务的能力。
- 您可以参考管理用户对用户进行解锁、停用等操作。
