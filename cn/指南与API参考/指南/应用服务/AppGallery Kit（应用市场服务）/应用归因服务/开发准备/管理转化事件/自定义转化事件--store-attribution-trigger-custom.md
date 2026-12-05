---
title: "自定义转化事件"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/store-attribution-trigger-custom
fileName: store-attribution-trigger-custom
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > AppGallery Kit（应用市场服务） > 应用归因服务 > 开发准备 > 管理转化事件"
updated: "2026-11-30 07:09:26"
---
# 自定义转化事件

**开发者角色的合作伙伴在转化事件管理页面可以做如下操作**：

新增、修改、删除、查看自定义转化事件。

新增、修改、删除自定义转化事件时，相应的操作会被运营人员在后台审核通过或驳回，仅被审核通过的自定义转化事件才能生效。

#### 新增

1. 在左侧点击转化事件管理菜单栏，进入自定义转化事件页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/fF9T2j8KRHSrUnMkDmlRmA/zh-cn_image_0000002798152528.png?HW-CC-KV=V1&HW-CC-Date=20261205T121206Z&HW-CC-Expire=31536000000&HW-CC-Sign=989A06D252B9B5B8E69AC5B9FC03DE86CB8E82F2E5EF71AA42003D23D51C7EF2)
2. 点击右上角“新增”按钮，进入新增自定义转化事件页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/Ren5e21pTci_2-Fi0JV3WQ/zh-cn_image_0000002797992598.png?HW-CC-KV=V1&HW-CC-Date=20261205T121206Z&HW-CC-Expire=31536000000&HW-CC-Sign=90BA18FA35D0ECF539355024D82C05E5CC52EA1B6DFF59A37196541F747A814A)
3. 填写“转化事件名称”、“转化事件编码”、“含义说明”信息，点击“确认”按钮后会生成一条状态是“新建待审核”的自定义转化事件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/nuaBOJvQSuq7ECG93a55Vw/zh-cn_image_0000002826632465.png?HW-CC-KV=V1&HW-CC-Date=20261205T121206Z&HW-CC-Expire=31536000000&HW-CC-Sign=345242C78B8BCA45C7FB2EBBE321605208B10AEA65028AC6CD0323DCB90850C4)

- 转化事件编码范围只能为[501, 600]。
- 转化事件名称或转化事件编码不能重复。

#### 修改

1. 点击处于已生效或者驳回状态的自定义转化事件列表右侧“编辑”按钮：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/54bqQGS3QkeZtqUy0CAghw/zh-cn_image_0000002826512525.png?HW-CC-KV=V1&HW-CC-Date=20261205T121206Z&HW-CC-Expire=31536000000&HW-CC-Sign=3AA657217B7E944C1DEAD77278F15D1C6462DCEC4EB6C8CF8F132A799A8956E3)
2. 进入编辑页面，修改“转化事件名称”、“转化事件编码”、“含义说明”信息后点击“确认”按钮。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/XqnKGcp2SYyww_0jmk-lpg/zh-cn_image_0000002798152530.png?HW-CC-KV=V1&HW-CC-Date=20261205T121206Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F311B46A4BCEB85F8C9D7E508C9873A1C3F8C6079B82D0B970FBE3258625B49)
3. 修改后的数据状态为“修改待审核”或者“新建待审核”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/Yl8rjo6USqal7ZLLpILqDA/zh-cn_image_0000002797992600.png?HW-CC-KV=V1&HW-CC-Date=20261205T121206Z&HW-CC-Expire=31536000000&HW-CC-Sign=8522F41AF6130321087A653F949843A9FED9B8CD0825A34CB76E4C79F126B37E)

“修改待审核”状态的自定义转化事件被审核通过后才能生效，如果被驳回，则维持修改之前的转化事件名称和转化事件编码值。

- 修改后的转化事件名称或转化事件编码不能与已生效或者审核中的转化事件名称或转化事件编码重复。
- 对驳回状态的自定义转化事件进行编辑修改，修改后的状态为“新建待审核”。

#### 删除

点击列表右侧的“删除”按钮，并在弹出框中点击“确认”。

状态为“已驳回”的自定义转化事件可以直接删除。

状态为“生效”的自定义转化事件，点击“确认”后该条自定义转化事件的状态由“生效”变为“删除待审核”。

删除待审核的自定义转化事件需要审核人员审核通过后，才会被删除。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/YJaifAqkRGqMzWe9BEKHqw/zh-cn_image_0000002826632467.png?HW-CC-KV=V1&HW-CC-Date=20261205T121206Z&HW-CC-Expire=31536000000&HW-CC-Sign=11DBEB91154175F2FDAAE1667C4FD01EB6ECF73D853253CF42D8AC326912E0A2)

#### 查看

点击左侧转化事件管理菜单栏，进入自定义转化事件页面查看自定义转化事件信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/Okfe-qAGSn2kLi4zFi9oQw/zh-cn_image_0000002826512527.png?HW-CC-KV=V1&HW-CC-Date=20261205T121206Z&HW-CC-Expire=31536000000&HW-CC-Sign=468696F58ECBCB9AD0C699A9E4E8F2A67C8C9AD6122764B954CAA8AF05F677AE)
