---
title: "获取文件URI"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/fileguard-get-file-url
fileName: fileguard-get-file-url
lang: cn
section: "指南与API参考 > 指南 > 系统 > 安全 > Enterprise Data Guard Kit（企业数据保护服务） > 文件分级管控"
updated: "2026-11-30 07:14:45"
---
# 获取文件URI

#### 场景介绍

Enterprise Data Guard Kit为应用提供获取[用户个人数据目录](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/dataguard-introduction#访问限制)下文件路径信息的能力，该路径可被应用直接打开，从而辅助判断是否是KIA文件。

#### 接口说明

详细接口说明可参考[接口文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataguard-fileguard)。

| 接口名 | 描述 |
| --- | --- |
| [getFileUri](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataguard-fileguard#getfileuri)(path: string, callback: AsyncCallback<[FilePathInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataguard-fileguard#filepathinfo)>): void | 使用Callback方式获取文件路径信息。 |
| [getFileUri](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataguard-fileguard#getfileuri-1)(path: string): Promise<[FilePathInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataguard-fileguard#filepathinfo)> | 使用Promise方式获取文件路径信息。 |

#### 开发步骤

1. 导入模块。
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { fileGuard } from '@kit.EnterpriseDataGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. 初始化[FileGuard](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataguard-fileguard#fileguard)对象guard，调用接口[getFileUri](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataguard-fileguard#getfileuri)，获取文件URI。
  - 通过回调函数方式，获取文件URI。
    ```
    const TAG: string = 'FileGuard_FileUri';
    const DOMAIN: number = 0x0000;
    
    /**
     * 获取文件URI。使用callback异步回调。
     * @param accountId: 用户ID
     */
    function getFileUriCallBack(accountId: number) {
      let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
      let path: string = `/data/service/el2/${accountId}/hmdfs/account/files/Docs/Documents/aaa.txt`;
      guard.getFileUri(path, (err: BusinessError, data: fileGuard.FilePathInfo) => {
        if (err) {
          hilog.error(DOMAIN, TAG, `Failed to get file uri. Code: ${err.code}, message: ${err.message}.`);
        } else {
          hilog.info(DOMAIN, TAG, `Succeeded in getting file uri. absolutePath: ${data.absolutePath}, uri: ${data.uri}.`);
        }
      });
    }
    ```
  - 通过Promise方式，获取文件URI。
    ```
    const TAG: string = 'FileGuard_FileUri';
    const DOMAIN: number = 0x0000;
    
    // ...
    /**
     * 获取文件URI。使用Promise异步回调。
     * @param accountId: 用户ID
     */
    function getFileUriPromise(accountId: number) {
      let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
      let path: string = `/data/service/el2/${accountId}/hmdfs/account/files/Docs/Documents/bbb.txt`;
      guard.getFileUri(path).then((data: fileGuard.FilePathInfo) => {
        hilog.info(DOMAIN, TAG,
          `Succeeded in getting the uri of file. absolutePath: ${data.absolutePath}, uri: ${data.uri}.`);
      }).catch((err: BusinessError) => {
        hilog.error(DOMAIN, TAG, `Failed to get the uri of file. Code: ${err.code}, message: ${err.message}.`);
      });
    }
    ```
