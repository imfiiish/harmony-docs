---
title: "删除指定路径下的文件"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/fileguard-delete-file
fileName: fileguard-delete-file
lang: cn
section: "指南与API参考 > 指南 > 系统 > 安全 > Enterprise Data Guard Kit（企业数据保护服务） > 文件分级管控"
updated: "2026-11-30 07:14:50"
---
# 删除指定路径下的文件

#### 场景介绍

Enterprise Data Guard Kit为应用提供对[用户个人数据目录](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/dataguard-introduction#访问限制)下指定路径文件的删除能力。

#### 接口说明

详细接口说明可参考[接口文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataguard-fileguard)。

| 接口名 | 描述 |
| --- | --- |
| [deleteFile](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataguard-fileguard#deletefile)(path: string, callback: AsyncCallback<void>): void | 使用Callback方式删除指定路径下的文件。 |
| [deleteFile](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataguard-fileguard#deletefile-1)(path: string): Promise<void> | 使用Promise方式删除指定路径下的文件。 |

#### 开发步骤

1. 导入模块。
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { fileGuard } from '@kit.EnterpriseDataGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. 初始化[FileGuard](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataguard-fileguard#fileguard)对象guard，调用接口[deleteFile](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataguard-fileguard#deletefile)，删除指定路径下的文件。
  - 通过回调函数方式，删除指定路径下的文件。
    ```
    const TAG: string = 'FileGuard_DeleteFile';
    const DOMAIN: number = 0x0000;
    
    /**
     * 删除指定路径下的文件。使用callback异步回调。
     * @param accountId: 用户ID
     */
    function deleteFileCallback(accountId: number) {
      let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
      let path: string = `/data/service/el2/${accountId}/hmdfs/account/files/Docs/Documents/ccc.txt`;
      guard.deleteFile(path, (err: BusinessError) => {
        if (err) {
          hilog.error(DOMAIN, TAG, `Failed to delete file. Code: ${err.code}, message: ${err.message}.`);
        } else {
          hilog.info(DOMAIN, TAG, `Succeeded in deleting file.`);
        }
      });
    }
    ```
  - 通过Promise方式，删除指定路径下的文件。
    ```
    const TAG: string = 'FileGuard_DeleteFile';
    const DOMAIN: number = 0x0000;
    
    // ...
    /**
     * 删除指定路径下的文件。使用Promise异步回调。
     * @param accountId: 用户ID
     */
    function deleteFilePromise(accountId: number) {
      let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
      let path: string = `/data/service/el2/${accountId}/hmdfs/account/files/Docs/Documents/ddd.txt`;
      guard.deleteFile(path).then(() => {
        hilog.info(DOMAIN, TAG, `Succeeded in deleting file.`);
      }).catch((err: BusinessError) => {
        hilog.error(DOMAIN, TAG, `Failed to delete file. Code: ${err.code}, message: ${err.message}.`);
      });
    }
    ```
