---
title: "createAttestKey接口返回错误码1011500006"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-device-security-6
fileName: faqs-device-security-6
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 安全 > 设备安全服务（Device Security）"
updated: "2026-10-27 03:22:19"
---
# createAttestKey接口返回错误码1011500006

#### 问题现象

调用[trustedAppService.createAttestKey](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-taas-api#createattestkey)接口异常，返回错误码1011500006。官网错误信息：IPC communication failed.

[1011500006 IPC通信失败](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-devicesecurity-taas#section1011500006-ipc通信失败)可能原因和处理措施，无法指导开发者解决：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/5tN51I-RSgyaV6sZFa-xCQ/zh-cn_image_0000002661522207.png?HW-CC-KV=V1&HW-CC-Date=20261205T121438Z&HW-CC-Expire=31536000000&HW-CC-Sign=7870D1C1DF9A5F985B0E88401F2CC3F14E7F8A2AEFF0BCF98305C3836CED456E)

#### 背景知识

[可信应用服务](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-taas-api)提供应用数据的安全证明服务，支持创建证明密钥、销毁证明密钥、初始化证明会话、结束证明会话和获取安全地理位置，能够为安全摄像头和安全地理位置功能提供安全证明能力，确保图像或位置数据未被篡改。

#### 问题定位

- 检查是否开启相关服务。
- 若开启服务，是否有重新申请profile。
- 检查接口参数是否错误。

#### 分析结论

[Device Security Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/changelogs-targeting-api12-b060#device-security-kit)为规范安全摄像头和安全地理位置的使用场景，使用可信应用服务接口前需要通过白名单审核，审核通过后方可开通可信应用服务。在API 12变更，要求开发者优先申请“可信应用服务”白名单，审核通过后开通可信应用服务才可以正常使用接口，否则调用接口会抛出异常，已上架的应用需要开通服务后重新上架。

#### 修改建议

参考[开通Device Security服务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/devicesecurity-deviceverify-activateservice)，引导开发者执行以下步骤：

1. 申请“可信应用服务”白名单：将Developer ID、公司名称、应用名称、申请使用的服务和使用该服务的场景，发送到AGC官方邮箱。AGC运营将审核相关材料，通过后将配置受限开放服务使用的名单，审核周期为1-3个工作日。
2. “可信应用服务”白名单申请通过后，在HarmonyOS 开发者中心上开通可信应用服务。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/oWSC-Bn8TbCgFhtbMEj3ew/zh-cn_image_0000002661522755.png?HW-CC-KV=V1&HW-CC-Date=20261205T121438Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC2F6D67229CD1DE56E60B7A51A5B59CCA385536988A64999A2580A64E5CD4A2)
3. 在开通服务后，重新申请profile（.p7b）文件。
4. 本地替换profile签名文件，重新编译执行。
