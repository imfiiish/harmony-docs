---
title: "设置云存储配置项"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cloudfoundation-storage-config
fileName: cloudfoundation-storage-config
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Cloud Foundation Kit（云开发服务） > 云存储"
updated: "2026-11-30 07:06:58"
---
# 设置云存储配置项

#### 约束与限制

支持Phone、Tablet设备。并且从5.1.0(18)版本开始，新增支持Wearable设备；从5.1.1(19)版本开始，新增支持TV设备；从6.1.0(23)版本开始，新增支持PC/2in1设备。

#### 操作步骤

1. 在“entry/src/main/module.json5”文件中添加网络权限。
  ```
  "requestPermissions": [
    {
      "name": "ohos.permission.INTERNET"
    }
  ]
  ```
2. （可选）如果存在需要登录应用才能使用云存储的场景（如上传下载文件），您需要执行如下操作：
  1. 通过AuthProvider获取用户凭据。
  2. 调用init()方法进行初始化时，传入获取的凭据。
3. （可选）自定义初始化参数。
  如开发者需要自定义云存储接口使用的网络类型或任务模式等初始化参数，可参考如下配置：
  1. 导入相关模块。
    ```
    import { cloudCommon } from '@kit.CloudFoundationKit';
    import { request } from '@kit.BasicServicesKit';
    ```
  2. 通过[StorageOptions.network](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/cloudfoundation-cloudcommon#storageoptions)配置云存储接口使用的网络类型，不配置则使用默认值request.agent.Network.ANY；通过[StorageOptions.mode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/cloudfoundation-cloudcommon#storageoptions)配置云存储上传下载任务的工作模式，不配置则使用默认值request.agent.Mode.BACKGROUND。
    ```
    cloudCommon.init({
      storageOptions: {
        network: request.agent.Network.WIFI,
        mode: request.agent.Mode.FOREGROUND
      }
    });
    ```
