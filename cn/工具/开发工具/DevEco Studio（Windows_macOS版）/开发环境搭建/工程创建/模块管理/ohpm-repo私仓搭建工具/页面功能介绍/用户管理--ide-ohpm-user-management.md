---
title: "用户管理"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-user-management
fileName: ide-ohpm-user-management
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > ohpm-repo私仓搭建工具 > 页面功能介绍"
updated: "2026-11-28 01:34:33"
---
# 用户管理

用户管理页面可以新增用户、编辑用户信息、修改用户类型、重置用户密码，删除用户和搜索用户，页面效果如下图所示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/aGHej-ztR-WvCM-q8eZEcw/zh-cn_image_0000002793023460.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=CEC9FB85DF2372F8F1D3BD333C0DBBEF6D26C362FBF5EA5FC58BD72D0A85E581)

1. 点击“新增”按钮，弹出新增用户面板，输入用户名（必填）、密码（必填）、邮箱（可选）和手机号（可选），新增用户首次登录将强制重置密码。填完用户信息后点击新增即可添加一个新用户，页面效果如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/b8bpIK88Sq2FAxcJdluk5Q/zh-cn_image_0000002793023464.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=67D08EA8FF306AD5C11E4FB1F58DF9C930D3968410DED1762A84A62F9308D1FD)
2. ohpm-repo从6.0.1版本开始，新增“编辑用户信息”按钮。
  点击“编辑用户信息”按钮，再点击邮箱或手机号后的勾选框后，即可编辑用户的邮箱或手机号。点击确认修改用户信息，将出现密码输入框，由于管理员修改其他用户的信息是敏感操作，故需要输入当前操作账户的密码进行再次验证，页面效果如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/65kA9at4T-G8UfvLrX5J2A/zh-cn_image_0000002792863474.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=53B3D584DF2F3775B460F13826569559E9A470CDC2A64AB32674A1A98E2606EE)
3. 点击“编辑类型”按钮，弹出编辑用户类型面板，在此面板中可以修改用户类型成管理员或用户。点击确认修改用户类型，将出现密码输入框，由于管理员修改其他用户的类型是敏感操作，故需要输入当前操作账户的密码进行再次验证，页面效果如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/eS2YKLUiQXuS8WoS3GSVSA/zh-cn_image_0000002793023468.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E9327F4D5D7A1CEA6523B534864E470615D9C064B0EBB257422D71574F2020E)
4. 点击“重置密码”按钮，弹出重置用户密码面板，在此面板中可以通过点击生成新密码为用户生成随机新密码，并可通过点击复制图标将新密码复制进剪贴板（只有点击确定按钮才会重置密码）。点击确认重置密码，将出现密码输入框，由于管理员对其他用户重置密码是敏感操作，故需要输入当前操作账户的密码进行再次验证，页面效果如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/Gybh9yEbTX-895P7THkTRQ/zh-cn_image_0000002821823393.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF82221ABE74B2D61E0D949216A405430FE335F02612DCBC901173F06B22704F)
5. 点击“删除”按钮，弹出删除提示，如果确定删除，需要点击按钮“是”，将出现密码输入框。由于管理员删除用户属于敏感操作，需要输入当前操作账户的密码进行再次验证，页面效果如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/29tqXl6aT0WFHpIYx06cMg/zh-cn_image_0000002792863510.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=372D57A153589BA2150D8361EB77DE875294C8101898AE731E18B845C887F712)
  当被删除的用户是某个三方包的唯一所有者时，禁止被删除。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/RpBigjllQQme-x6ryro_wg/zh-cn_image_0000002792863480.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=E63448F3F3954787A26B11D37BED9E6DB76750DBDACE3019D36E87026FA24807)
6. 点击搜索框，支持指定用户类型（系统管理员/普通用户）和用户名模糊搜索，搜索页面效果如下图所示（以指定用户类型为系统管理员，用户名为admin为例）：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/3_Bh-uvHSA-5_t7S2mg7wg/zh-cn_image_0000002821823401.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E887F870A140C137568C3562073320AD8CFCD87CE6EFED9477F39872B93A9B1)
