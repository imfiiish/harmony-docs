---
title: "环境诊断、创建工程/模块界面全部显示空白"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-project-management-3
fileName: faqs-project-management-3
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 工程管理"
updated: "2026-10-27 03:14:36"
---
# 环境诊断、创建工程/模块界面全部显示空白

**问题现象**

打开环境诊断界面，选择工程或模块模板时，界面显示为空；工程预览界面同样为空。

**原因分析**

这些页面都是使用JCEF绘制的，JCEF无法正常启动会导致这种问题。

**可能原因一**

JCEF窗口组件的GPU兼容性有问题。

**解决措施**

关闭JCEF的GPU渲染。

解决JCEF窗口组件的GPU兼容性问题，点击右上角的放大镜图标。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/IPjNu1jNTRa0RLwwOKroWQ/zh-cn_image_0000002624638324.png?HW-CC-KV=V1&HW-CC-Date=20261205T121400Z&HW-CC-Expire=31536000000&HW-CC-Sign=E56911051627DD7540213D4C9DD3C2ABA2A396E42246397D1F2D2D053BDAA5D2)

输入registry，点击下面的Registry...选项。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/xb0rBwM1SQySs3hjjViUOg/zh-cn_image_0000002654837731.png?HW-CC-KV=V1&HW-CC-Date=20261205T121400Z&HW-CC-Expire=31536000000&HW-CC-Sign=8AFB44F3402F8E5F0179E323780A79C672BB7433E3BA521DAA3F8C4105979629)

搜索gpu，找到ide.browser.jcef.gpu.disable，然后勾选这一项，最后重启DevEco Studio。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/A4d2YxfzSoiDrhXQTyOShg/zh-cn_image_0000002624478418.png?HW-CC-KV=V1&HW-CC-Date=20261205T121400Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF53369A57E5695A6E5ABB20E27120AE65F95CC2EB0A318F62AC22FF9D489B46)

**可能原因二**

IntelliJ底座问题，没有权限启动JCEF。

**解决措施**

可能是DevEco Studio权限不足导致，找到DevEco Studio的启动图标，选中图标，然后右键 > 属性 > 兼容性 > 以管理员身份运行此程序 > 确定。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/zegrc4eFRca7rFiXmum8Qg/zh-cn_image_0000002654797785.png?HW-CC-KV=V1&HW-CC-Date=20261205T121400Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B1F4DA9CEBBB0A9709B0B6CEAB383E4188F20751C55D02739FDD30433048FF8)

**可能原因三**

JCEF文件缺失，可能被杀毒软件误删除。

**解决措施**

检查JCEF文件是否缺失。

JCEF文件缺失，可能被杀毒软件误删除，导致JCEF进程无法拉起，查看这两个文件是否还存在，如果不存在，则需要重新安装DevEco Studio。

${DevEco Studio安装目录}/jbr/bin/server/jvm.dll

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/10Fd3AUaRVaEse1Sk8q5fQ/zh-cn_image_0000002624638326.png?HW-CC-KV=V1&HW-CC-Date=20261205T121400Z&HW-CC-Expire=31536000000&HW-CC-Sign=FCCE07529ABCFAADE260A2182E8E00D318B0C5E04668477B3F948C3F15F40A3A)

${DevEco Studio安装目录}/jbr/bin/chrome_elf.dll

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/eOFx0zQxR4eRgSD5nnfc2A/zh-cn_image_0000002654837733.png?HW-CC-KV=V1&HW-CC-Date=20261205T121400Z&HW-CC-Expire=31536000000&HW-CC-Sign=663662F60824C034E0E40B2EE6D1AC09620F09C02CA2D4C9F04FA35C875B8D36)

**可能原因四**

JCEF沙箱环境与当前电脑环境冲突。

**解决措施**

JCEF沙箱环境与当前电脑环境冲突，导致JCEF无法正常工作。

点击右上角的放大镜图标。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/zhP3n-o7Qse9yhEwRZ9D7A/zh-cn_image_0000002624478422.png?HW-CC-KV=V1&HW-CC-Date=20261205T121400Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C06DF8B25478C1CEEF60E1A34E5FC19A3BEA8465ADF8D9C298DF4C6E084C811)

输入registry，点击下面的Registry...选项。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/lWNghupjSxmjBLwebwgLmA/zh-cn_image_0000002654797789.png?HW-CC-KV=V1&HW-CC-Date=20261205T121400Z&HW-CC-Expire=31536000000&HW-CC-Sign=63BDE8F62B4B84D68020F0591F3C5B25E93EF0BDD51E1687EC5C506C200DE753)

搜索sandbox，找到ide.browser.jcef.sandbox.enable，取消勾选这一项，最后重启DevEco Studio。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/1FylIHUlRcyNH1EaxGzkaQ/zh-cn_image_0000002624638330.png?HW-CC-KV=V1&HW-CC-Date=20261205T121400Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8FA729679B87ABCBCFEDD950389CEE0839966FF14B91CFB4A91C04369C81451)
