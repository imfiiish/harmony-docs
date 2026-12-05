---
title: "登录时浏览器提示不安全，“你的连接不是私密连接”"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-signature-service-6
fileName: faqs-signature-service-6
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 签名服务"
updated: "2026-10-27 03:14:39"
---
# 登录时浏览器提示不安全，“你的连接不是私密连接”

**问题现象**

使用模拟器时，需通过浏览器登录授权。如果浏览器提示网站“不安全”或“连接不是私密连接”，请检查网络连接或联系技术支持。

**解决措施**

DevEco Studio云端服务平台使用的是ACTALIS颁发的商业证书。主流浏览器通常预置了ACTALIS公司的根证书。如果遇到上述问题，可以通过以下措施解决：

1. 检查是否已安装ACTALIS公司的根证书（不同浏览器的查看方法请自行查阅）。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/1LQBALsMS_6XXXIpPfxitQ/zh-cn_image_0000002624478734.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=A9C4C4E38876F217A0F58ECBA92EDC0EFCC3B7B145D03F4E047122BD611E028E)
  - 已安装：检查Actalis证书是否被禁用。
  - 未安装：请前往https://www.actalis.it/area-download#下载和安装“Actalis Authentication Root CA”，安装完成后重启浏览器即可。
2. 打开命令行工具，执行certmgr.msc命令，打开证书管理界面。
3. 在受信任的根证书颁发机构 > 证书中，找到 Actalis Authentication Root CA，右键点击并选择“属性”。
4. 选择“启用此证书的所有目的(E)”，点击确定，然后重启浏览器。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/AuPkLSr7RJ2WhdpCbxW4GQ/zh-cn_image_0000002654798095.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC49CCE702AC42C8DC613DFFCAFB6008C672A9FD12185DA3C9A1A8DE7D6E786D)
