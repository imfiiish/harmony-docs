---
title: "（可选）管理接入的华为开放能力"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-open-capability-0000002465058093
fileName: agc-help-open-capability-0000002465058093
lang: cn
section: "开发与测试 > 入门与准备 > 应用开发准备 > 管理应用"
updated: "2026-11-06 08:06:09"
---
# （可选）管理接入的华为开放能力

华为为HarmonyOS应用/元服务提供了众多开放能力，您可以选择接入，从而增加应用/元服务的能力。

在使用这些开放能力前，您需要开启相关能力。当前有两种方式：

- 直接开启：若开放能力支持勾选，表示该能力可直接开启，无需申请。
- 申请开启：若开放能力不可勾选，表示该能力暂未完全开放，需要申请通过才可开启。

- 配置的开放能力信息会写入Profile，建议您在申请Profile前完成所需开放能力的配置。如果您在申请Profile后修改了开放能力配置，原有Profile将失效，并且不可用于上架，请重新下载Profile。
- 当前“开发者管理 > ID、证书和Profile > APP ID > 开放能力管理”页与“应用管理 > 基础信息 > 开放能力管理”页均支持开启开放能力，本文仅以在“开发者管理 > ID、证书和Profile > APP ID > 开放能力管理”页操作为例。

#### 直接开启

若开放能力支持勾选，表示该能力可直接开启，无需申请。

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“ID、证书和Profile > APP ID”，点击“开放能力管理”页签。
3. 在“选择应用”下拉框选择需开启开放能力的应用/元服务，首先进入“我的申请”页面，若有申请过的开放能力，在此展示最后一次申请记录/草稿。
4. 点击“开放能力申请”，进入“开放能力申请”页面，在“能力开关”栏勾选需要开启的开放能力开关（以AI问答联网增强服务为例），点击右上角“保存”即可。
  支持多选，一次操作（勾选或者取消勾选）的能力开关不得超过10个。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/Mu7I23zgTp-6IyfbADtgcQ/zh-cn_image_0000002812742725.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=9AF79AC68F38700EFB049F09AF1F7A7EC3EDDB35B2B95578132A0F211EC3D642)

#### 申请开启

若开放能力不可勾选，表示该能力暂未完全开放，需要申请通过才可开启。

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“ID、证书和Profile > APP ID”，点击“开放能力管理”页签。
3. 在“选择应用”下拉框选择需开启开放能力的应用/元服务，首先进入“我的申请”页面，若有申请过的开放能力，在此展示最后一次申请记录/草稿。
  - 支持对申请过的开放能力按状态筛选。
  - 在草稿态，您可以编辑或删除草稿。在审核驳回状态，您可以查看驳回原因或重新申请。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/PX-iFPDZSEmA4sajqqCJrg/zh-cn_image_0000002783623096.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=3721A671C7341767DA0EC6C6D6D3F98E32B8B5CF82D5E8EEB285BA044E4EFE3F)
4. 点击“开放能力申请”，进入“开放能力申请”页面，开启所需的开放能力。以下仅举例描述大体配置过程，详细能力的配置请参考对应开放能力的开发指导。
  申请界面和使用场景因开放能力的不同而存在差异，请以实际展示为准。
  1. 以数字盾服务为例，点击对应能力的“申请”按钮。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/9UpCNWcQQiqc0kxKXuWb1g/zh-cn_image_0000002812862613.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B23597C07AB92D8034FE13D81CE6849051F9F3B0C5E92380F1FCD07029116FE)
  2. 如弹出“申请规则”提示框，表示当前开放能力存在一定约束限制条件。若确认已满足所有条件，点击“下一步”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/71LfoPEFQbmqx-lil6zS-w/zh-cn_image_0000002783463166.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC8CDDCBE84A71D0BC9EC8ACBB1C67BB005A854E32DE5A9D985A60BBE357A0BD)
  3. 在“新建业务申请”窗口填写申请原因，必要时可上传附件，然后点击“提交”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/0BL8F3VQS1CIVoz5FgzIbw/zh-cn_image_0000002812742727.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=623DE31347C5C8C9A05FBF3F000968148B076D4F42C7FC2E928449D9CD59C760)
    若申请信息未填写完成，可点击“保存草稿”，提示您“草稿保存成功”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/JJGL4VwxQHSefubK2CiBSA/zh-cn_image_0000002783623098.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=9BEB0B12B39C7B4D6814FB7ABBA65EECEC88F05F0498A4FC20A7975DBFB07816)
    在“我的申请”界面，您可以编辑或删除草稿。点击“编辑”进入上次未填写完成的申请界面，在此页面您可以继续保存草稿或提交申请。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/Xz5loCiJTR-5-D8rRa4mDQ/zh-cn_image_0000002812862615.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=D4C99529912C78B731BD3F74336E84848A3B336BEE476BBD9B195B323163CC4E)
  4. 进入互动中心页面，可看到申请已提交的消息。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/WQ2hlGDvTDKcklQfuEw4lA/zh-cn_image_0000002783463170.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=85DD3F37CE2FFF052256EABA4A02032F60001085C331161C524CAAE774A6E740)
    返回“我的申请”页面，申请状态变为“审核中”。各能力的审批时长已展示在申请页面，请您耐心等待。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/TSietw6UQjGb2MKxnuEclg/zh-cn_image_0000002812742729.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8E3F474DD516B3D60C1A5ABC0A27884BC0609844B0DC2BE7562B1722B35E783)
    申请审批通过后，互动中心会发送通知消息给您，同时您也会收到邮件通知。
    - 申请状态变为“已通过”，同时对应的能力开关会为您自动开启。![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/sc4FIZAzSZ-iaJWvzG4dKw/zh-cn_image_0000002783623100.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=E4747DD11176E66DC0F56BC880DC37819FC57BB0AA5A63673B8078BEF9365504)
    - 在“我的申请”页面，也可看到状态列变为“审核通过”。代表您已开启对应的能力。
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/aMcPcYwtS92Ve4iklejEQw/zh-cn_image_0000002812862617.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=550A64337F52A4B694D9CF2B559A9CBDB8C46C6A8C7DBDCF637F39814A39AC59)
    - 后续如需关闭开放能力，可取消勾选对应的能力开关，点击“保存”。一次操作的能力开关不得超过10个。修改能力开关状态后，请务必重新下载Profile。
    - 若开放能力包含主能力和子能力，需参考以上步骤分别申请主能力和子能力。以华为账号服务为例，“华为账号”为主能力，其下包含“获取收货地址”等多个子能力。当前HarmonyOS 开发者中心已默认为应用/元服务开启“华为账号”主能力，子能力则需分别自行申请开启。
