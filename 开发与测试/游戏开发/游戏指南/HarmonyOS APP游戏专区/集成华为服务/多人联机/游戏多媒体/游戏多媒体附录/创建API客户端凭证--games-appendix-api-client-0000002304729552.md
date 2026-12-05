---
title: "创建API客户端凭证"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-appendix-api-client-0000002304729552
fileName: games-appendix-api-client-0000002304729552
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > 游戏多媒体附录"
updated: "2026-10-26 08:59:03"
---
# 创建API客户端凭证

API客户端凭证是HarmonyOS 开发者中心用于管理用户访问Connect API的身份凭据，您可以给不同角色创建不同的API客户端凭证，使不同角色可以访问对应权限的Connect API。在访问某个API前，必须创建有权访问该API的API客户端凭证。

1. 登录HarmonyOS 开发者中心，选择“开发者管理”。
2. 在左侧导航栏选择“ID、证书和Profile > 凭证 > 开发者级凭证”，点击“API客户端凭证”版块右上角“创建”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/b91jMv2VQCy-ffie8vei2Q/zh-cn_image_0000002407235049.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1416EEBC2E3E336C278BB66191587B012FA2CF1452B3A5B7F98C68BBA946444)
3. 在“名称”列输入自定义的客户端名称，“项目”保持默认值“N/A”，选择对应的“角色”（管理员/APP管理员/开发），点击“确认”。
  “项目”请务必保持为“N/A”，表示创建的客户端为团队级的API客户端。如果不为N/A，将会导致调用API时返回403错误。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/eJUMt1FvSkCWyf98WrldKg/zh-cn_image_0000002373715462.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=761965CDCBD71E214469403E3ECA38CD51B72F7080BA9383C10032FC63724D87)

1. 客户端凭证创建成功后，记录下客户端信息列表中“客户端ID”和“密钥”的值。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/NbdYdMQfQAOQ__09klKQBA/zh-cn_image_0000002407115177.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2036DE9CC4DF41A231F160778AC8EBE578057D76D3393B3C41639B8F7866518)

创建API客户端凭证后，您下一步需要根据客户端ID和密钥信息获取访问API的Token，后续使用请参见[获取Token（团队级）](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-obtaintoken-restapi-0000002358963836)。
