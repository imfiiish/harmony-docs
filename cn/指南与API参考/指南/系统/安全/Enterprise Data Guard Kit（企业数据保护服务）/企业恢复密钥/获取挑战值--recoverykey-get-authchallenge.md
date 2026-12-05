---
title: "获取挑战值"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/recoverykey-get-authchallenge
fileName: recoverykey-get-authchallenge
lang: cn
section: "指南与API参考 > 指南 > 系统 > 安全 > Enterprise Data Guard Kit（企业数据保护服务） > 企业恢复密钥"
updated: "2026-11-30 07:14:39"
---
# 获取挑战值

#### 场景介绍

请求获取挑战值，在发起更新企业公钥证书、删除已有企业恢复密钥流程前，需要获取挑战值，并进行签名，以确认企业身份。

#### 接口说明

详细接口说明可参考[接口文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataguard-recoverykey)。

| 接口名 | 描述 |
| --- | --- |
| [getAuthChallenge](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataguard-recoverykey#recoverykeygetauthchallenge)(): Promise<Uint8Array> | 获取挑战值。使用Promise异步回调。 |

#### 开发步骤

1. 导入模块。
  ```
  import { buffer } from '@kit.ArkTS';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { recoveryKey } from '@kit.EnterpriseDataGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. 调用接口[getAuthChallenge](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataguard-recoverykey#recoverykeygetauthchallenge)，获取挑战值。
  ```
  const TAG: string = 'EnterpriseRecoveryKey_GetChallenge';
  const DOMAIN: number = 0x0000;
  
  /**
   * 获取挑战值。使用Promise异步回调。
   */
  function getAuthChallenge() {
    recoveryKey.getAuthChallenge().then((challenge: Uint8Array) => {
      hilog.info(DOMAIN, TAG, `Succeeded in getting challenge. challenge is: ${buffer.from(challenge).toString('hex')}`);
    }).catch((error: BusinessError) => {
      hilog.error(DOMAIN, TAG, `Failed to get challenge. Code: ${error.code}, message: ${error.message}`);
    });
  }
  ```
