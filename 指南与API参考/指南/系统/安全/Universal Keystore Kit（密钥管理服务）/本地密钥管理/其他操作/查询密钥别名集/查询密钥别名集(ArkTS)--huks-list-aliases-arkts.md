---
title: "查询密钥别名集(ArkTS)"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/huks-list-aliases-arkts
fileName: huks-list-aliases-arkts
lang: cn
section: "指南与API参考 > 指南 > 系统 > 安全 > Universal Keystore Kit（密钥管理服务） > 本地密钥管理 > 其他操作 > 查询密钥别名集"
updated: "2026-11-30 07:15:14"
---
# 查询密钥别名集(ArkTS)

HUKS提供了接口供应用查询密钥别名集。

轻量级智能穿戴不支持查询密钥别名集功能。

从API 23开始支持[群组密钥](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/huks-group-key-overview)特性。

#### 开发步骤

1. 初始化密钥属性集，用于查询指定密钥别名集TAG。TAG仅支持[HUKS_TAG_AUTH_STORAGE_LEVEL](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-huks#hukstag)。
2. 调用接口[listAliases](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-huks#hukslistaliases12)，查询密钥别名集。

```
/*
 * 以下查询密钥别名集Promise操作使用为例
 */
import { huks } from '@kit.UniversalKeystoreKit';

async function testListAliases() {
  /* 1.初始化密钥属性集 */
  let queryProperties: Array<huks.HuksParam> = [
    {
      tag: huks.HuksTag.HUKS_TAG_AUTH_STORAGE_LEVEL,
      value: huks.HuksAuthStorageLevel.HUKS_AUTH_STORAGE_LEVEL_DE
    }
  ];
  let queryOptions: huks.HuksOptions = {
    properties: queryProperties
  };

  try {
    /* 2.查询密钥别名集 */
    let result: huks.HuksListAliasesReturnResult = await huks.listAliases(queryOptions);
    console.info(`promise: listAliases success, result = ${JSON.stringify(result)}`);
  } catch (error) {
    console.error(`promise: listAliases fail`);
    throw (error as Error);
  }
}
```
