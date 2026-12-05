---
title: "申请优先通知权益"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/priority-notification-permission-guidelines
fileName: priority-notification-permission-guidelines
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Notification Kit（用户通知服务）"
updated: "2026-11-30 07:06:53"
---
# 申请优先通知权益

当用户终端收到携带[priorityNotificationType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-notification-notificationrequest)字段的通知消息时，系统会将其识别为优先通知并优先显示。

申请优先通知权益存在以下限制：

1）该优先通知消息仅对商务类、社交通讯类应用开放。

2）应用内需具备重要联系人、@我、加急消息提醒功能，且申请后仅在上述场景中使用该能力，申请时需提供相应功能截图/示意图。

3）重要联系人场景需同时接入跳转应用内“重要联系人列表”能力。详情请参考[应用链接说明](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-uri-config)，[linkFeature](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-uri-config#linkfeature标签说明)字段使用PrimaryContactMgmt即可。

说明：优先通知权益仅允许在审核通过的场景中使用，如果申请权限后使用的功能和场景超出申请的范围，则属于违规，平台将禁用应用的优先通知权益。

#### 申请步骤

1. 登录[AppGallery Connect](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html)，选择“开发与服务”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/e47XPA1MTs6h9YZXa1ds-A/zh-cn_image_0000002826632761.png?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC0AD382E427D0403195BCA7ECF50B0602270088DC057F05F65F7E9ECAD8B6C8)
2. 在项目列表中找到您的项目，在项目下的应用列表中选择需要申请优先通知权益的应用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/wAK7X_GVS0CmoSXGL9mMdQ/zh-cn_image_0000002826512819.png?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D899186F931CC37CE77D5B13900576ABD2C8B61EF59CE323FCFBC546DB50EAC)
3. 进入“项目设置 > 开放能力管理”页面，点击“优先通知”的“申请”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/f1fRmpmsRhutwEvjHF2wHQ/zh-cn_image_0000002798152824.png?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=CAD5462F06B33DE0189427FA3EC340A8F031271A6DE2585CCAC0832FA08E17B3)
4. 开发者可参考“申请原因”中的模板，提供申请必须的相关信息，包括应用介绍、使用场景、申请用途、附件、承诺信息，然后点击“提交”按钮。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/BXfLz9wIRh2CouRn4jIHXw/zh-cn_image_0000002797992896.png?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=23A83F4478D20EAEE71B690CC1B158722FD1BE78E30F8B2721F709F6B272C9A2)
5. 开发者可通过互动中心的“服务开通申请”消息获取优先通知权益申请结果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/wTJ7_lvrRgK2T70iAQ5_9A/zh-cn_image_0000002826632763.png?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=588E9209E3726704103EDFAC86E3D3BD534F5210909B0310B18119B3F6698D43)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/C8PyC0PbRjmMBYuF3J955Q/zh-cn_image_0000002826512821.png?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F98D15E98AB061C7AE41854D88A01122B157CE5789476145E6735240B78A9B6)
6. 优先通知权益申请通过后，须在“证书、APP ID和Profile”页面下左侧树形菜单的“Profile”页签，点击“添加”重新生成Profile文件，并下载Profile文件到本地，然后在“[发布应用](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-publish-app)”时，须将该Profile打包到应用包中。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/3FLBHPwPTzqL8jvnuv3Jnw/zh-cn_image_0000002798152826.png?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD3BFDAEBEC6A94C03B5CB77CEC09B89983FAF06865A4BADB577D8B430AB0C31)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/a8kvQLPcTS-BXjXDnbFArQ/zh-cn_image_0000002797992898.png?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=28E6815DD4C83BD57A945AD518EDDE1EA882F90B0B078AFE27F4CDB889E0DB36)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/vZpns7ohTXeCIRoVqJBaQQ/zh-cn_image_0000002826632765.png?HW-CC-KV=V1&HW-CC-Date=20261205T121211Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4C774D7B300839B52BFBF7ED5B9ECC530791F53AA4F2F37AD7CD1FD26A7608B)
