---
title: "删除文件到回收站"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/filemanagerservice-deletetotrash
fileName: filemanagerservice-deletetotrash
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > File Manager Service Kit（文件管理服务）"
updated: "2026-11-30 07:06:29"
---
# 删除文件到回收站

#### 场景介绍

删除公共目录的文件到回收站。

#### 接口说明

| 接口名 | 描述 |
| --- | --- |
| [deleteToTrash](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/filemanagerservice-arkts-filemanagerservice#filemanagerservicedeletetotrash)(uri: string): Promise<string> | 删除指定文件到回收站，并返回文件删除到回收站后的uri。使用Promise异步回调。 |

#### 示例代码

1. 导入文件管理服务模块及相关模块。

```
import { fileManagerService } from '@kit.FileManagerServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';
```

1. 删除指定文件到回收站。

```
private async deleteFile(targetUri: string) {
// 以内置存储目录的Download目录下的文件为例，targetUri可以输入为："file://docs/storage/Users/currentUser/Download/1.txt"
// 开发者应根据自己实际获取的uri进行开发，并确保对该文件有读写权限
  try {
    let trashUri: string = await fileManagerService.deleteToTrash(targetUri);
    console.info('trashUri: ' + trashUri);
  } catch (err) {
    let error: BusinessError = err as BusinessError;
    console.error('delete failed, errCode:' + error.code + ', errMessage:' + error.message);
  }
}
```
