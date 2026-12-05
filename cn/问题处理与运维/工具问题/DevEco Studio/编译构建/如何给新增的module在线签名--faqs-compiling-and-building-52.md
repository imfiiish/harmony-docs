---
title: "如何给新增的module在线签名"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-compiling-and-building-52
fileName: faqs-compiling-and-building-52
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建"
updated: "2026-10-27 03:15:06"
---
# 如何给新增的module在线签名

操作步骤：

1. 连接真机设备，确保DevEco Studio与真机设备已连接，真机连接成功后如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/yJ10JwWjStWG341rJmwAIA/zh-cn_image_0000002624478514.png?HW-CC-KV=V1&HW-CC-Date=20261205T121402Z&HW-CC-Expire=31536000000&HW-CC-Sign=79FB304F21707CE24F68F122D794FD56F7FCA86A723747112E48FA506A7F635E)
2. 进入 File > Project Structure... > Project > Signing Configs 界面，勾选“Automatically generate signature”。如果是 HarmonyOS 工程，还需勾选“Support HarmonyOS”。若未登录，请先单击 Sign In 进行登录，然后完成签名。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/uGT_TlI8SIKJobdg6cqcgw/zh-cn_image_0000002654797873.png?HW-CC-KV=V1&HW-CC-Date=20261205T121402Z&HW-CC-Expire=31536000000&HW-CC-Sign=4CF4612FAA606050316706A3C6861F4FCCA87AC5B430931B82AB0E463DD5668E)
  签名完成后，如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/_aoT9RMAQ3itQ4k49iROQA/zh-cn_image_0000002624638418.png?HW-CC-KV=V1&HW-CC-Date=20261205T121402Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E8460CB25243A2F8F310A7119F7ABCC6561891E7227C76D36123AD6FEF38C2F)
