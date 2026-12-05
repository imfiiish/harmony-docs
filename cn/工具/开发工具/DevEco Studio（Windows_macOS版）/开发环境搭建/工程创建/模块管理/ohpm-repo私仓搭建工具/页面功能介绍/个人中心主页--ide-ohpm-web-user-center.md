---
title: "个人中心主页"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-web-user-center
fileName: ide-ohpm-web-user-center
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > ohpm-repo私仓搭建工具 > 页面功能介绍"
updated: "2026-11-28 01:34:31"
---
# 个人中心主页

个人中心主页是ohpm-repo私仓的核心管理页面，整个系统在此进行集中管理和操作，页面效果如下图所示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/mGCRBEYNRL2G1RuZ4sCp4A/zh-cn_image_0000002821823649.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=040A24E0C4B71554B5F5E82E9D8DB606F1C2575B554CA4BCB01B656895300881)

区域1

：个人信息区域，显示登录用户的信息。其中有编辑、复制发布码和修改密码三个功能。

- 编辑：ohpm-repo从6.0.1版本开始，支持编辑个人的邮箱和手机号。
- 复制发布码：点击后可将用户的发布码publish_id复制到剪贴板中。使用ohpm命令行工具发布包时，如果采用证书认证方式，必须配置发布码，其详细发布流程见：使用命令行工具发布。
- 修改密码：点击后可以修改用户的密码。

为保障账户安全，请勿使用简单或重复密码，并定期更换密码。

**区域2**：后台管理区域，显示区域4的相应菜单的操作面板。

**区域3**：登录注册区域，用户登录后将鼠标放在此区域的用户名位置会弹出功能菜单，选择退出登录即可更换账户重新登录，其他功能与区域4相同。

区域4

：功能菜单区域，展示个人中心的用户管理、仓库管理、包权限管理、认证管理、组织管理，操作日志和系统设置七大功能，点击相应功能后会在区域2显示该功能的具体操作面板。管理员拥有全部菜单权限，普通用户拥有认证管理、包权限管理、组织管理权限。

- 管理员菜单：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/dE-SXjJESc2AaGpD_KHTuQ/zh-cn_image_0000002792863736.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=88E4FB0F7953E3CA7FBD77B586382898C5FE701D182B5FDA3A6ADB9F252707D4)
- 普通用户菜单：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/rwkZbJjAT86dpKJ8cbyIqw/zh-cn_image_0000002821743645.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0F851E56D5163DF4722289FDBF8E1B6702808C770F5A4918A9D45E0C7B18129)
