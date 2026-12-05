---
title: "集成SDK"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/remoteconfig-hos-arkts12-integratesdk-0000002665043402
fileName: remoteconfig-hos-arkts12-integratesdk-0000002665043402
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 远程配置"
updated: "2026-10-09 13:46:03"
---
# 集成SDK

#### 安装远程配置SDK

1. 运行ohpm -v命令，检查当前环境是否已安装ohpm命令行工具。
  - 如果返回版本号，则表示已安装。
  - 如果报错提示ohpm不存在，则参考三方依赖管理工具（ohpm）完成安装。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/2P-EHYznR8muYKUWUi0cBQ/zh-cn_image_0000002718930502.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=08F2C278BA4EE75EB0B69DC5295625F689285B59327E2E1F58AE3E3AA4D26695)
2. 下载安装远程配置SDK。
  ```
  ohpm install @hw-agconnect/remote-config
  ```

#### 初始化远程配置SDK

1. 在项目的“entry/src/main/ets/entryability/EntryAbility.ets”文件中导入远程配置SDK。
  ```
  import RemoteConfig, { RemoteConfigOptions } from '@hw-agconnect/remote-config';
  ```
2. 在EntryAbility.ets文件的onCreate方法中初始化远程配置SDK。
  ```
  //初始化SDK
  onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void {
    let remoteConfigOptions: RemoteConfigOptions = {
      context: this.context,
      regin: 'CN',
      reginBack: 'CN_back',
      agcgwAllRegin: 'connect-drcn.dbankcloud.cn',
      agcgwAllReginBack: 'connect-drcn.hispace.hicloud.com',
      websocketgwAllRegin: 'connect-ws-drcn.hispace.dbankcloud.cn',
      websocketgwAllReginBack: 'connect-ws-drcn.hispace.dbankcloud.com',
      storageUrlRegin: 'https://agc-storage-drcn.platform.dbankcloud.cn',
      storageUrlReginBack: 'https://agc-storage-drcn.cloud.huawei.com.cn',
      agcgwUrl: 'connect-drcn.dbankcloud.cn',
      productId: 'xxx',
      appId: 'xx',
      clientId: 'xxx',
      apiKey: 'xxx'
    };
    RemoteConfig.initialize(remoteConfigOptions);
  }
  ```
  其中，各参数的值可参考[查看应用信息](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-view-app-info-0000002282674569)获取。需配置的参数值和页面参数的对应关系如下：
  - productId替换为“项目管理”页面“项目”栏中“项目ID”的值
  - appId替换为“应用管理 > 基础信息 > 基本信息”页面“APP ID”的值
  - clientId替换为“项目管理”页面“项目”栏中“Client ID”的值
  - apiKey替换为“项目管理”页面“项目”栏中“API密钥（凭据）”的值

#### 更多信息

集成SDK后，您可以先[为应用的配置项设置默认值](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/remoteconfig-hos-arkts12-setvalue-0000002694923357)。
