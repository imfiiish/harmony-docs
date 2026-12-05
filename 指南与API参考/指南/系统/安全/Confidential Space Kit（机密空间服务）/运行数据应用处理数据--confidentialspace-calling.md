---
title: "运行数据应用处理数据"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/confidentialspace-calling
fileName: confidentialspace-calling
lang: cn
section: "指南与API参考 > 指南 > 系统 > 安全 > Confidential Space Kit（机密空间服务）"
updated: "2026-11-30 07:13:56"
---
# 运行数据应用处理数据

#### 概述

本节介绍如何在机密空间内运行数据应用，并完成相应的数据处理任务。

机密空间是一个对外隔离的计算环境，专注于用户隐私数据的计算，仅支持通过机密空间接口加载、运行数据应用。

数据应用（Data application，简称DA）是运行于机密空间内部的独立程序，可使用外部应用提供的数据、机密空间内数据管理服务提供的用户数据，完成特定计算任务，再将最终计算结果发送回外部应用。数据应用以动态库（.so文件）形式通过机密空间API加载到空间中运行。

#### 约束与限制

1. 同一应用一天内最多调用20次[runApp](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/confidentialspace-confidentialspace#confidentialspacerunapp)接口。
2. 数据应用在单次运行期间最多发送总计4比特的数据，即长度为1的数组，并且此元素范围为[0, 15]。
3. 数据应用单次运行时长不得超过5秒，超时的实例将被强制结束。

#### 业务流程

为了方便开发者理解机密空间的运行完整流程，本节描述机密空间内部运行原理。

机密空间相关的系统服务进程有：机密空间管理服务、数据管理服务。

- 机密空间管理服务是负责机密空间生命周期管理、提供机密空间API的系统服务。机密空间不常驻，由机密空间管理服务在被调用时动态创建，在所有数据应用结束后择机销毁。
- 数据管理服务是机密空间内部的系统服务进程，负责配置各数据应用的运行环境，转发外部应用和数据应用之间的通信内容，对由空间内到空间外发送的数据进行管控和签名，并提供空间内部消息转发、数据库等服务。

应用在机密空间中运行数据应用（以下简称DA）的业务流程如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/CD4S2ItvQEmBOcluqLtMGg/zh-cn_image_0000002797992066.png?HW-CC-KV=V1&HW-CC-Date=20261205T121149Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E8EB1B56AE3AD91FC0743E7DF8AADA7C0514906E70474095ED411C315318CFF)

1. 应用调用[runApp](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/confidentialspace-confidentialspace#confidentialspacerunapp)，异步发起运行DA请求：
  1. 应用连接系统中的机密空间管理服务，后者按需启动机密空间。
  2. 通过空间内服务拉起空间内部新进程，加载待启动的DA动态库文件。
  3. 调用DA的初始化函数。
  4. 完成DA启动后，应用与数据管理服务间建立socket，数据管理服务与DA间建立socket；应用与数据管理服务间的socket被包装成DataAppHandle对象。
2. 应用调用[onReceiveData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/confidentialspace-confidentialspace#onreceivedata)，注册消息接收回调。
3. 应用调用[sendData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/confidentialspace-confidentialspace#senddata)，异步发送数据：
  1. 应用向数据管理服务发送报文，传递要发送的数据，数据管理服务读取报文，将要发送的数据转发给DA。
  2. DA接收到消息，进入消息处理逻辑。
  3. DA完成消息处理后，向应用发送数据。
  4. 数据管理服务对DA发送的数据进行校验，校验成功时，生成数据签名，发送回调用方应用。
  5. 调用方应用接收到数据，触发消息接收回调。
4. 应用调用[stop](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/confidentialspace-confidentialspace#stop)停止DA，由机密空间服务结束DA进程。

#### 接口说明

接口及使用方法请参见[API参考](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/confidentialspace-confidentialspace)。

| 接口名 | 描述 |
| --- | --- |
| [runApp](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/confidentialspace-confidentialspace#confidentialspacerunapp)(appPath: string, argv: string[]): Promise<[DataAppHandle](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/confidentialspace-confidentialspace#dataapphandle)> | 以给定路径启动数据应用。 |
| [sendData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/confidentialspace-confidentialspace#senddata)(data: Uint8Array): Promise<void> | 向数据应用发送数据。 |
| [onReceiveData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/confidentialspace-confidentialspace#onreceivedata)(callback: Callback<Uint8Array>): void | 注册从数据应用接收数据的回调函数。 |
| [offReceiveData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/confidentialspace-confidentialspace#offreceivedata)(callback?: Callback<Uint8Array>): void | 取消注册从数据应用接收数据的回调函数。 |
| [onReceiveDataError](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/confidentialspace-confidentialspace#onreceivedataerror)(callback: ErrorCallback<BusinessError<[DataAppErrorInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/confidentialspace-confidentialspace#dataapperrorinfo)>>): void | 注册处理接收数据时发生错误的回调函数。 |
| [offReceiveDataError](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/confidentialspace-confidentialspace#offreceivedataerror)(callback?: ErrorCallback<BusinessError<[DataAppErrorInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/confidentialspace-confidentialspace#dataapperrorinfo)>>): void | 取消注册处理接收数据时发生错误的回调函数。 |
| [stop](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/confidentialspace-confidentialspace#stop)(): void | 结束数据应用。 |

#### 开通机密空间服务

1. 登录[HarmonyOS开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/#/home/)，进入“开发者管理 -> ID、证书和Profile -> APP ID -> 开放能力管理”。
2. 在“选择应用”列表中选择您需要开通机密空间服务的应用。
3. 找到机密空间服务，点击右侧“申请”链接。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/DBGnVFPTQweg5AWrNL2dDA/zh-cn_image_0000002826631935.png?HW-CC-KV=V1&HW-CC-Date=20261205T121149Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC37FED38B5F4543729C38CD4DCB8E4F821BBBE72D94BA5D880C2D6B60E3A94C)
4. 参照申请页面中的说明，检测应用是否满足申请条件。
  1. 申请主体仅限完成实名认证的企业开发者账号，请完成企业开发者实名认证。
  2. 应用类型仅限银行、商城、移动支付行业的应用，请参考配置应用分类、标签。
  3. 机密空间服务仅面向注册地在中国大陆地区的开发者开放，请参考配置发布国家或地区。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/juKXMWuKTrGJs5bk_7zR8A/zh-cn_image_0000002826511995.png?HW-CC-KV=V1&HW-CC-Date=20261205T121149Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E8B3EC5738BC87103141606B9853E922D76062F456B9C282B961D2DB534142A)
5. 选择机密空间的使用场景，参考模板填写“申请原因”，在“举证材料”附件中提交安全报告说明和场景流程说明。填写完成后，点击“提交”按钮。
  提交申请后，HarmonyOS开发者中心运营将审核相关材料，审核周期为1-3个工作日，请耐心等待。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/emiVQ5RVTfCYQrh3PNWRCQ/zh-cn_image_0000002798151996.png?HW-CC-KV=V1&HW-CC-Date=20261205T121149Z&HW-CC-Expire=31536000000&HW-CC-Sign=BCAB5D7D2AF9A38491E2F58EADFB6E1580B487D948533409E7B9A245E1797A98)
6. 审核通过后，在“开放能力管理”标签页中勾选机密空间服务并点击“保存”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/iiPNE6v-QU21-orabPfxHQ/zh-cn_image_0000002797992068.png?HW-CC-KV=V1&HW-CC-Date=20261205T121149Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F8270220C6DC2815233F4125D4A4AF3FD936DE977F8F179389A967C9E6C9777)

#### 开发步骤

1. 导入机密空间模块。
  ```
  import { confidentialSpace } from '@kit.ConfidentialSpaceKit';
  // 导入示例代码所需的日志模块和文本转二进制能力
  import { buffer } from '@kit.ArkTS';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. 调用[runApp](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/confidentialspace-confidentialspace#confidentialspacerunapp)方法在机密空间中启动数据应用。
  ```
  const TAG = 'ConfidentialSpace';
  
  let handle: confidentialSpace.DataAppHandle;
  try {
    // 在机密空间中运行数据应用
    handle = await confidentialSpace.runApp(`/data/storage/el1/bundle/libs/arm64/libdemo_da.so`, []);
  } catch (e) {
    hilog.error(0x0000, TAG, `Failed to run app. code=${e.code} message=${e.message}`);
    // ...
  }
  ```
3. 调用[onReceiveData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/confidentialspace-confidentialspace#onreceivedata)和[onReceiveDataError](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/confidentialspace-confidentialspace#onreceivedataerror)方法注册接收到数据（或接收出错）时的回调。
  ```
  // 注册消息接收回调和错误回调
  handle.onReceiveData((data: Uint8Array) => {
    hilog.info(0x0000, TAG, `Received data, length=${data.length}`);
    handle.stop();
    handle.offReceiveData();
    handle.offReceiveDataError();
    // ...
  });
  handle.onReceiveDataError((e: BusinessError<confidentialSpace.DataAppErrorInfo>) => {
    hilog.error(0x0000, TAG, `Failed to receive data. code=${e.code} message=${e.message}`);
    if (e.code === 1028700014) { // 数据应用产生的错误
      hilog.error(0x0000, TAG, `Error is from DA; raw code=${e.data?.dataAppErrorCode}`);
    }
    handle.stop();
    handle.offReceiveData();
    handle.offReceiveDataError();
    // ...
  });
  ```
4. 调用[sendData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/confidentialspace-confidentialspace#senddata)发送数据到数据应用中。
  ```
  // 定义消息格式为 "ECHO:${msg}"，并将其转换为字符数组
  let payload = new Uint8Array(buffer.from(`ECHO:${msg}`, 'utf-8').buffer);
  // 发送数据
  try {
    await handle.sendData(payload);
  } catch (e) {
    hilog.error(0x0000, TAG, `Failed to send data. code=${e.code} message=${e.message}`);
    handle.stop();
    // ...
  }
  ```
