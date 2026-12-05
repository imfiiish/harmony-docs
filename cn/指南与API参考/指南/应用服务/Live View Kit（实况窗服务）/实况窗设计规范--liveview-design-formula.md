---
title: "实况窗设计规范"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/liveview-design-formula
fileName: liveview-design-formula
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Live View Kit（实况窗服务）"
updated: "2026-11-30 07:06:38"
---
# 实况窗设计规范

应用发送的实况窗需遵循实况窗设计规范，不符合设计规范的方案将不被予以开通正式权限。同时若应用实况窗上线后出现违反实况窗设计规范的行为，将被视为[违规](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/liveview-introduction#违规处罚)。

- 单个实况窗的生命周期最长不超过8小时，超过8小时后，系统会认为实况窗结束。
- 为了确保用户看到内容的时效性，请开发者及时更新实况窗内容。系统会在以下情况自动调整实况窗的展示：
  - 超过2小时未更新：状态栏胶囊和锁屏胶囊将被隐藏，仅保留在通知中心展示；
  - 超过4小时未更新：系统将判定实况窗已结束，并从所有展示入口清除该实况窗。
- 实况窗卡片和胶囊的内容设计上：
  - 禁止展示涉及用户隐私的信息。
  - 禁止将实况窗用于营销、广告等场景。
- 为保障设备重启后实况窗能恢复展示，系统会对实况窗数据进行持久化，在实况窗结束时会自动删除数据。

#### 设计原则

实况窗旨在为用户提供最精简、最便捷、最清晰的通知内容、交互以及视觉效果，其设计需遵循[实况窗设计原则](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/system-features-live-view-0000001955186861#section1181711415233)。

#### 模板规范

实况窗支持卡片态和胶囊态通知形式，显示更可视化、更精简的内容，方便用户聚焦重要信息。应用在设计实况窗卡片态和胶囊态时，需满足以下规范（推荐使用规范中场景指定的模板，若推荐方式不满足开发者的业务需要，可结合具体业务，采用更加合适的模板）。

- [卡片模板](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/system-features-live-view-0000001955186861#section1598402815257)
- [胶囊模板](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/system-features-live-view-0000001955186861#section198971755122812)
- [锁屏模板](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/system-features-live-view-0000001955186861#section168294023217)
- [文本超长显示规则](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/system-features-live-view-0000001955186861#section938445193413)

#### 场景节点设计要求

应用在设计实况窗场景节点时，需满足以下要求，如有其他未列举的节点，应用可根据自身实际情况增加，优先参照场景节点设计模板示例进行设计。

- 重要更新节点建议采用强提醒，即在更新实况窗时设置提醒方式为铃声、振动（云更新mute参数字段和端更新isMute参数字段），同时可在状态栏的胶囊动态效果上增加提醒（胶囊的remind参数字段，仅云更新实况支持）。

#### 即时配送场景

即时配送场景，建议接入8小时内的用户订单；预约订单从骑手取货或之后节点开始创建。场景及节点请按如下要求设计：

| **场景节点** | **节点设计模板** | **节点约束** | **主要特殊场景考虑** |
| --- | --- | --- | --- |
| 待支付 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/yxAaqqmvSaqEGSKEytvmeA/zh-cn_image_0000002797992772.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=0BC461A40BF8FB5C635D3728CDAAB2E1ED251A9B424184166F0D1A37E8D95B41) | 待支付状态展示不超过5分钟 | 用户成功取消订单，需立即结束实况窗。 |
| 商家待接单 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/Y10Z-gIERm-6VQ2vjzh7Bw/zh-cn_image_0000002826632639.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=34634E347070421E39E33C60A510242F24BF1E1C2B97D0186E99DF51C754D208) | N/A | 商家取消订单场景下，需让用户及时注意到订单信息变化。 |
| 商家已接单 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/fDsITRV0QC-Tw_vV6HB3-Q/zh-cn_image_0000002826512697.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=59DBD9F01A37C748988540BD77328B0E0A83B75FA4CDB7C40BD1C8E0D43DC7C4) | 提醒方式：设置铃声/振动、抢占胶囊位置动态 | N/A |
| 骑手取货中 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/MurbnfDrQ4W11HXabGHzaQ/zh-cn_image_0000002798152702.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=03009E1F7ADB1890AD5A45AE21B3D5050BE12AF11B06F70C5950D48F683BD6C0) | N/A | N/A |
| 骑手已到店 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/-B1pFubUSLK23g14iC0viA/zh-cn_image_0000002797992774.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=C638921A04EC17D29254BC16D35EEB2A8F29F2DE0763B6A8BDCF91621A15AE1D) | N/A | N/A |
| 骑手送货中 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/CSb3ZMAaQ9mA3gcNeU_GtQ/zh-cn_image_0000002826632641.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=402F6039B3BF1D9AEEF47D6AFCB419D78F9213CFFB1E9BAA5FE676EAB3359CB0) | N/A | N/A |
| 已送达/待取餐 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/QCLx9o8XQyu3AFkjukXRQQ/zh-cn_image_0000002826512699.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=99C0E938E6B075B66EEB7227B4F27C7CFACFD6520FAD7C5E178C18F546481A5D) | ● 提醒方式：设置铃声/振动、胶囊自动展开为悬浮卡片动态 ● 消失机制：已送达、待取餐状态展示5分钟；商品若当面送达，立即消失 | N/A |

#### 打车出行场景

打车出行按照用户是否立即出发，分为即时出行场景和预约出行场景。

出行打车场景中，单个实况窗消息，每个设备每5分钟最多更新30次，每小时最多更新180次。场景及节点请按如下要求设计：

| **场景节点** | **节点设计模板** | **节点约束** | **主要特殊场景考虑** |
| --- | --- | --- | --- |
| 叫车 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/qLN_cBXqQoi5aWnfoC8-lw/zh-cn_image_0000002798152704.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8FCBE50BF185470E3EC628D4AB8DB9B0EB98A1B89E411BE9848BB985E441E2A) | N/A | ● 用户成功取消订单，需立即结束实况窗。 ● 预约出行场景，需计划出发前20分钟通过云创建实况窗提醒用户。 |
| 排队 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/HWyxedIvTwy2nW5M-s7Mrg/zh-cn_image_0000002797992776.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3EDC4EFFE19D320854E113A575296A7A8055144B28743CB404FFD709B814700) | N/A | N/A |
| 司机正在完成上一单 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/uYw0A94PRlCeBEZLW5JjPg/zh-cn_image_0000002826632643.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=40E7672FC641A154D46847B733CA619C4CD543BB61A5F7C9494F61D3B636A89E) | N/A | N/A |
| 司机本单接驾中 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/Tbs4Ev_gQ6K-Et6GqPtAEw/zh-cn_image_0000002826512701.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=8AAD384DD913274237402FC41ABDCEBD2B09865F0E6D7230E6A42510332F1616) | 提醒方式：设置铃声/振动、抢占胶囊位置动态 | 司机取消或车辆改派，需更新实况窗，并设置铃声/振动、胶囊自动展开为悬浮卡片动态，确保用户及时关注。 |
| 即将到达上车点 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/i5CDoosjQr-pp7mj3rzX2A/zh-cn_image_0000002798152706.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=999FF8893F1089451C30B5032A87908A8370454644AC7F5FE0ED4EEF2F1C5107) | N/A | N/A |
| 司机已到达 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/l2AC3UdaQ7GdX73wMpongA/zh-cn_image_0000002797992778.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=290F62A16379A3E816E4A9EEA1119E1A18DC8CE9962DC9CE7D7FE355ED1FDEFB) | 提醒方式：设置铃声/振动、胶囊自动展开为悬浮卡片动态 | N/A |
| 开始前往目的地 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/5LQDoQmtQy68E7BpdSSdkA/zh-cn_image_0000002826632645.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=0DE7EBD82E1DFA0AC47593A1486A293AD4D3CA3963C51CCE644A13F16913FD9D) | N/A | N/A |
| 行程结束 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/ZcZCGN3zSrO4s81boXzDrw/zh-cn_image_0000002826512703.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D5EA0DAB25161888FB6D3C884AA45E48591B63523F014A61DC81FF4FEE47168) | ● 提醒方式：设置铃声/振动、抢占胶囊位置动态 ● 消失机制：待支付状态展示5分钟；支付成功后，立即消失 | N/A |

#### 取餐场景

到店取餐场景及节点请按如下要求设计：

| **场景节点** | **节点设计模板** | **节点约束** | **主要特殊场景考虑** |
| --- | --- | --- | --- |
| 下单成功 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/7TOsc9j4Sg-qFoiVeCrPlw/zh-cn_image_0000002798152708.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=5A63EE988277020710420BA26BB3CE4120E0D1AAEA659476B7814AFF4ED51F17) | N/A | 用户成功取消订单，需立即结束实况窗。 |
| 餐品制作中 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/LP0HHxaETkK-f8zYA51OiA/zh-cn_image_0000002797992780.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=797F8DB1414C6BE05F0FB1DC8788606ACF17CDBC791D1E1223EA1843EB6C0C7E) | N/A | N/A |
| 餐品制作完成 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/jJU9M6U5QkWp-1PRNO1Mng/zh-cn_image_0000002826632647.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=7EE6CF1484FD44182CB3C860B8915A142E680F8DE769A5AB0382C82519DD5297) | ● 提醒方式：设置铃声/振动、胶囊自动展开为悬浮卡片动态 ● 消失机制：待取餐状态展示15分钟；用户取餐完成，立即消失 | N/A |

#### 排队场景

**就餐排队：**

就餐排队场景及节点请按如下要求设计：

| **场景节点** | **节点设计模板** | **节点约束** | **主要特殊场景考虑** |
| --- | --- | --- | --- |
| 排队中 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/4MvB-OVWR9iB8Askjj8RdA/zh-cn_image_0000002826512705.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=44F430757A1EAC1CAE5381B53EA988484EF08EE6A5714058B5F17E75CC5DC682) | N/A | 用户成功取消排队，需立即结束实况窗。 |
| 即将到号 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/yv-x3rFHTZyLVe_APvDWSw/zh-cn_image_0000002798152710.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=2435CD7DBCF341F158FD7E7E40B77F8DCD90752B8B98C86B96E0D5D66CDB5784) | 提醒方式：设置铃声/振动、胶囊自动展开为悬浮卡片动态 | N/A |
| 已到号 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/e7WFP7QBQdq82L4tReZjlA/zh-cn_image_0000002797992782.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA2A35A7F7D41266D15A055D96AFAF145CD415FF02C7D36B2F3A7CC5A447D776) | 提醒方式：设置铃声/振动、抢占胶囊位置动态 | N/A |
| 已过号 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/sBxoz7oTTLKyAxKYicADSA/zh-cn_image_0000002826632649.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=94D4195D28CCCD8D2587C48C437DFD02F1CAF784D656B615C80664C3FF193EC0) | 消失机制：已过号状态展示5分钟 | N/A |

**银行排队：**

银行排队场景及节点请按如下要求设计：

| **场景节点** | **节点设计模板** | **节点约束** | **主要特殊场景考虑** |
| --- | --- | --- | --- |
| 排队中 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/yJpNIKWGT-uzL36hYD6iAw/zh-cn_image_0000002826512707.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C4F176A3947D9144BB9CE52321CACE6B0428803FB4C9B9EE4AFA4242713D044) | N/A | ● 用户成功取消排队，需立即结束实况窗。 ● 预约排队的场景，办理前30分钟开始展示实况窗提醒用户。 |
| 已到号 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/YO_qcNTxRt-TenjE8hybzg/zh-cn_image_0000002798152712.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=8EFE979F9E014B432B5AC6E8F17BFC5AE540FB95188493C0A04232C1F9AABA06) | 提醒方式：设置铃声/振动、胶囊自动展开为悬浮卡片动态 | N/A |
| 已过号 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/yVwZdX4wTdqETnL9GjlGFw/zh-cn_image_0000002797992784.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=985071DBF7A850B36C29CD85975F7BC123B98EC1C935057F4ECA66B97300C1EA) | 消失机制：已过号状态展示5分钟 | N/A |

#### 计时场景

计时场景，建议接入8小时内的计时场景（仅支持通过端侧创建与更新）。场景及节点请按如下要求设计：

| **场景节点** | **节点设计模板** | **主要特殊场景考虑** |
| --- | --- | --- |
| 计时中 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/jN6ELom3RzSXEqvErqJZAQ/zh-cn_image_0000002826632651.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F8A9364698BC407DA34647BE16717D1265E4223900557101F2BF1788CD6330A) | ● 卡片辅助区需明确展示当前处于计时中状态，不得使用可能导致用户混淆当前状态的内容。 ● 用户主动或者被动终止计时，需立即结束实况窗。 |
| 暂停 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/32/v3/Gz25oraMTUyJpnaQXQYNbA/zh-cn_image_0000002826512709.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=A3D698FE89E4FD5DA1B8FA7EF5C4ED9D9BC72758BD2F99DF544B38DED2E183A4) | 卡片辅助区需明确展示当前处于暂停状态，不得使用可能导致用户混淆当前状态的内容。 |

#### 航班场景

航班场景在计划起飞前3个小时，开始展示实况窗。场景及节点请按如下要求设计：

| **场景节点** | **节点设计模板** | **节点约束** | **主要特殊场景考虑** |
| --- | --- | --- | --- |
| 未值机 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/lMSlDn8hQVS8Zg3UXdeXog/zh-cn_image_0000002798152714.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=824D24FB73C343E10B2843FF6DCF1FF3B1CD8B7D4E9802643E6555B54330944D) | 如不支持在线值机选座，需提示用户现场值机 | ● 用户退改签场景，需结束当前实况窗，按照用户后续新的航班行程重新创建实况窗。 ● 非实际出行用户，通过应用关注某个航班的场景，可以在应用界面上关注航班信息后展示实况窗，向用户展示航班的关键变动，如开始登机、已起飞、已抵达、航班延误、航班取消等。 |
| 已值机 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/LtCCGD2CSEOYPlD6BFMr9g/zh-cn_image_0000002797992786.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E91BD5F5AE8705BC60A2B8DA3E7F31A9F1299938522A9535A85168FEDA173D0) | N/A | 座位号变更，需及时更新实况窗，展示变更后的座位号信息。 |
| 开始登机 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/4C4wt1ETSnqsiHcscoG8Bw/zh-cn_image_0000002826632653.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=17B90D25CF06A9973C8557B5BAFDAC7CFE9C6EF93AD97DDEF94DB490ECF2178A) | 提醒方式：设置铃声/振动、胶囊自动展开为悬浮卡片动态 | N/A |
| 催促登机 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/nVuzEsFySKSdCpOgvtAQPA/zh-cn_image_0000002826512711.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=91BA74E0606391E73EDCD5C209A2E016AF9B7039F1CDBC7897D00C73ACF55A2C) | 如用户已登机，则无需出现该节点 | N/A |
| 已登机 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/eRgXvP6-Qt6YUpxWJV9QPw/zh-cn_image_0000002798152716.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=1FF9D9B49553D521FF84DF23143C1440C8DEFE2FA7A6FB45FFA7304DD9A3542E) | N/A | N/A |
| 已起飞 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/zZYB7xA9QHa2K199tifAIw/zh-cn_image_0000002797992788.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D481084294AA3214845395AE47F08A199E8470D969D30EC5B484BC903659491) | N/A | N/A |
| 已抵达 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/tbnOXlvZTZmvrn6VWHOCbw/zh-cn_image_0000002826632655.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E35364C27083996B76D65AE8A833385355FEC53C063662B79DE4221FC403592) | 消失机制：无行李场景，立即消失；有行李场景，展示30-60分钟 | N/A |
| 延误 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/i5bgxY46SfSSxizKzodUiQ/zh-cn_image_0000002826512713.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB3B549EF713A317C6A71CC0DA0F435A5BAB5141EFE168E9857B6B590BE2869D) | 提醒方式：设置铃声/振动、胶囊自动展开为悬浮卡片动态 | 延误场景，需更新扩展区标签，展示延误提示及预估晚点时间。 |
| 取消 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/urh7lXoHSLqOuFZK0gLMOw/zh-cn_image_0000002798152718.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=79BF378C587BAD3DBBBBE9DA991DEECA444FA4D185FD5E37FF258078A98101EC) | ● 提醒方式：设置铃声/振动、胶囊自动展开为悬浮卡片动态 ● 消失机制：展示不超过30分钟 | 航班取消、航班中转、航班返航、航班备降、航班失联、航班失事等场景，建议应用在规划实况窗时，同步考虑并提交上述特殊场景方案。 |
| 登机口变更 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/5NggFqE9SDSre0_61cVSMQ/zh-cn_image_0000002797992790.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=AEF0C00E1F5D80EFBA4C98FE0EE7C79AFB9CC55F7FFEE851477893F6FCD5D600) | 提醒方式：设置铃声、振动，胶囊自动展开为悬浮卡片动态 | 登机口变更，需及时更新实况窗，并设置消息提醒，展示变更后的登机口信息。 |

#### 高铁场景

在计划出发前1个小时，开始展示实况窗通知。

| **场景节点** | **节点设计模板** | **节点约束** | **主要特殊场景考虑** |
| --- | --- | --- | --- |
| 计划出发 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/qWxMfrGQS6uaXoO10kd_OA/zh-cn_image_0000002826632657.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=59FF02B014FFB8B14E2B93BC6FF239A0D63CF0329132157E708665C63E20E914) | N/A | ● 高铁晚点，需更新消息，展示延误提示，展示预估出发时间。 ● 临时停车，需更新消息，展示停车提示，及时告知用户关键信息（如停车原因、预估出发时间）。 ● 高铁取消，需更新消息，展示取消提示，及时告知用户高铁关键信息。 ● 用户改签：用户改签后，以最新的行程展示在实况窗中，并取消已经过期的行程。 ● 用户退票：用户取消行程后，结束正在展示中的实况窗。 |

#### 共享租赁场景

共享租赁，建议接入8小时内的租赁场景。

| **场景节点** | **节点设计模板** | **节点约束** | **主要特殊场景考虑** |
| --- | --- | --- | --- |
| 待支付 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/1lAW9rVlR0OuB0qc5ikwng/zh-cn_image_0000002826512715.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=8102E3F59CDED65E2C179DB9FD2CF5BA1C54CD1DCE5407BD4F978E9475CE19FA) | N/A | 用户临时暂停租赁场景，需让用户及时感知租赁状态变化。 |
| 租赁中 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/aM995vBzQauE_Y_7XZ8xcQ/zh-cn_image_0000002798152720.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=3056CF78507D980A583884E4FE4C95E1F2D5FBE9F3CE7A3E9893B79E38D4771C) | N/A | N/A |
| 租赁异常 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/HyrlaS5nT2Gn_4wV7pSM_g/zh-cn_image_0000002797992792.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=64887CB1B36B891001E57D214CF9C8EF76FFC7E7DD711BEC04103BBC3FB8AFD7) | 提醒方式：设置铃声/振动、胶囊自动展开为悬浮卡片动态 | 用户租赁物品故障或因其他原因导致无法正常租赁，需及时告知用户。 |

#### 运动锻炼场景

| **场景节点** | **节点设计模板** | **主要特殊场景考虑** |
| --- | --- | --- |
| 运动中 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/5HsDWmvtR6aQwvRpUTjZ9Q/zh-cn_image_0000002826632659.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF2180C0884A68B6012A5AA18284F099578BAE95CBE012454F5EF022C769F738) | 运动中断或暂停时，需及时告知用户。 |
| 运动暂停 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/An-OseNsRf-wbJAt7ApqaQ/zh-cn_image_0000002826512717.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=FAFF668E19B2F76737DC766FB325097DDE37F1386F5D365A5AC7B083B591B379) | 运动出现异常状态时，需及时告知用户。 |

#### 导航场景

| **场景节点** | **节点设计模板** | **主要特殊场景考虑** |
| --- | --- | --- |
| 导航中 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/twvsiyEGSq-AaQkY14_u6Q/zh-cn_image_0000002798152722.png?HW-CC-KV=V1&HW-CC-Date=20261205T121210Z&HW-CC-Expire=31536000000&HW-CC-Sign=1412AB7B57C2EE1F948AFFA2857F1DBF4D10D79E18F0C9C203E46C1F8866CDB5) | 变更路线后，需及时告知用户最新的导航路线。 |

#### 打卡场景

| **建议展示的关键信息** | **主要特殊场景考虑** | **建议设置提醒的关键节点** |
| --- | --- | --- |
| ● 打卡地点信息 ● 打卡截止时间 | ● 上班到达打卡范围，需及时推送实况窗提醒用户打卡 ● 下班离开办公区域，需及时推送实况窗提醒用户打卡 ● 用户完成打卡后，需及时结束实况窗 | ● 提醒打卡 ● 打卡成功 |

#### 快递场景

| **建议展示的关键信息** | **主要特殊场景考虑** | **建议设置提醒的关键节点** |
| --- | --- | --- |
| ● 取件位置 ● 待取件个数 | ● 用户有快递待取件，且到达快递寄存点附近，需及时推送实况窗提醒用户取件 ● 用户完成取件后，需及时结束实况窗 | ● 提醒取件 ● 取件完成 |

#### 进度类型场景

| **建议展示的关键信息** | **主要特殊场景考虑** | **建议设置提醒的关键节点** |
| --- | --- | --- |
| ● 用户操作场景(如上传中/下载中、导入中/导出中) ● 进度百分比 | ● 用户主动或因其他异常原因导致上传/下载中断，需要及时告知用户 ● 整个过程中关键节点的进度完成，需要及时告知用户 | ● 进度中断 ● 进度完成 |

#### 赛事比分场景

| **建议展示的关键信息** | **主要特殊场景考虑** | **建议设置提醒的关键节点** |
| --- | --- | --- |
| ● 赛事名称及场次 ● 赛事双方队伍名称 ● 赛事比分 ● 赛事进程时间 | ● 赛事中断或暂停以及继续开始比赛时，需及时告知用户 | ● 比赛开始 ● 比赛暂停 ● 比赛继续 ● 比赛结束 |

#### 金融交易场景

| **建议展示的关键信息** | **主要特殊场景考虑** | **建议设置提醒的关键节点** |
| --- | --- | --- |
| ● 股票编号，股票名称，买入/卖出股数 ● 实时价格曲线 ● 用户操作场景（如报单买入/卖出） ● 委托价、现价、成交价、废单等信息 | ● 用户报单买入/卖出后，需要及时告知用户 ● 部分成交后，需要及时告知用户 ● 全部成交后，需要及时告知用户 ● 废单后，需及时结束实况窗 | ● 全部成交/部分成交时 ● 废单时 |
