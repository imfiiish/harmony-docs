---
title: "工作流版本管理"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/workflow-version-management-0000002503518822
fileName: workflow-version-management-0000002503518822
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 资源库 > 工作流"
updated: "2026-11-02 09:09:23"
---
# 工作流版本管理

工作流的版本管理功能，包括版本存档、预览历史版本、回退到历史版本；通过版本管理，开发者可以记录工作流演进过程，并快速预览或回退到特定版本。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/QFtM8CtoQa6_9qY4_YjHEw/zh-cn_image_0000002762981843.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=6ED47497FC3C332F9E588A967B6C69787C340AE3C1338BC4B261E2A20A4A095F)

#### 版本存档

- 上架存档：工作流每次上架完成，都将记录在版本记录中。
- 系统存档：工作流发生编辑后，将自动保存一条最新的测试版本，即【版本记录】中的【当前】版本。
- 手动存档：点击工作流右上角【存档】图标，填写存档描述并存档成功后，将会生成一条手动存档记录。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/Rr-y_ctiTpKM5Y6GFW9ClA/zh-cn_image_0000002733262448.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C306A76E2F5FC5A737C23875F25E252ABDF4A01BFEFF5C1698F59CB5797E3AF)

#### 查看版本记录

点击工作流右上角【版本记录】图标可查看版本记录，包括各版本的存档类型、版本号、存档描述、操作人和存档时间；当版本较多时，你还可以根据版本类型筛选。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/rR3FHM8iQIKGBuVTAhghiA/zh-cn_image_0000002733262452.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=74C37E9FF0FC3FDA3A7C57F8161D87BF74B6822D5D14DADFC2149E0352C44F62)

#### 预览历史版本

在工作流【版本记录】列表中，选择历史版本，直接点击该版本或点击版本右下角操作项中的【查看版本】即可预览该版本。

- 预览时不可编辑工作流，可查看版本编排或试运行；
- 预览时可以点击【返回编辑】回到当前版本，点击【还原到该版本】回退到该版本。
- 预览时若添加的知识库、插件、工作流已下架，对应节点将显示失效状态；注意预览时不可编辑，可先回退到该版本再清理失效节点。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/lNS-Rx7PQy2fdBRxcmPwHg/zh-cn_image_0000002762981847.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=865B5E2EEA5EF27E8A025F54F4148DA4BDEDB5BA5D02B674DFF478BE19443C12)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/PbWeaYTZSvib3yLapj0KlQ/zh-cn_image_0000002733262450.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=01FC19C26F18E476F12E0FBCD01627FD43D43D4D5CDA8F441D9331AEA416B1AD)

#### 回退到历史版本

在工作流【版本记录】列表中，选择历史版本，点击版本右下角操作项中的【还原到该版本】，即可将此历史版本覆盖当前工作流的草稿版本。还原后，版本记录中该版本不受影响。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/2CC0sM-5R6qh2MEDfEhLwA/zh-cn_image_0000002762981845.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=5BED819546FB45437D99D533050BE9675107DD2B4CFD36A23B4DF56D80F0E28A)
