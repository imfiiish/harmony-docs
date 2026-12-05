---
title: "如何使用DevEco Studio上的Git工具进行多远程仓管理"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-project-management-19
fileName: faqs-project-management-19
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 工程管理"
updated: "2026-10-27 03:14:45"
---
# 如何使用DevEco Studio上的Git工具进行多远程仓管理

添加新的远程仓库：

1. 右击Remote以调出菜单。
2. 点击Manage Remotes，打开Git Remotes窗口。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/jnc7k9L_TrmGVuMm88Qh2A/zh-cn_image_0000002624478434.png?HW-CC-KV=V1&HW-CC-Date=20261205T121400Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B607EDCE10C5C9C9F7C9D52E08BD6C91D8E970338B5CF36D19C3613BC5A832E)
3. 点击添加按钮。
4. 输入远程仓名称和URL，远程仓名称可自由命名。
5. 点击Define Remote窗口的OK按钮，在新弹出的窗口中输入域账号和密码。
6. 点击Git Remotes窗口的确定按钮。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/3sbkwSE4SMOLxZnUFdmFbA/zh-cn_image_0000002654797801.png?HW-CC-KV=V1&HW-CC-Date=20261205T121400Z&HW-CC-Expire=31536000000&HW-CC-Sign=4182DD78CB4487732D7818EB19AE0C46B83B5F714D3E2B15E86FBC611099DCF7)
7. 点击拉取远程记录，新添加的远程仓库将在Remote子菜单中显示。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/bnUZGL9BTI-D4o5KGUNVGA/zh-cn_image_0000002624638342.png?HW-CC-KV=V1&HW-CC-Date=20261205T121400Z&HW-CC-Expire=31536000000&HW-CC-Sign=19874098C5BA85CF8CC086911F5C794A6B9A2F3F629EC599365093A5A4F34DD5)

Push提交：

Push提交和Push提交到远程仓库的过程相似。如需切换远程仓库，可单击下图中标记1的分支名；标记3表示以PR方式提交。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/cnfgdRicRAOTNk_T8pqRIQ/zh-cn_image_0000002654837747.png?HW-CC-KV=V1&HW-CC-Date=20261205T121400Z&HW-CC-Expire=31536000000&HW-CC-Sign=B9A58702B656B32C85276124AFFC2FEC5BA0AD75CB4C247EE7A6826A8568598B)

切换默认关联的远程仓库：

可以使用以下命令进行切换。

```
git branch hmos_dev_20230907 --set-upstream-to=codehub_origin/hmos_dev_20230907
```
