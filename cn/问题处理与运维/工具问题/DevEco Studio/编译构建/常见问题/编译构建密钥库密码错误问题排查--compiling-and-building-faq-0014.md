---
title: "编译构建密钥库密码错误问题排查"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/compiling-and-building-faq-0014
fileName: compiling-and-building-faq-0014
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 编译构建 > 常见问题"
updated: "2026-10-27 03:15:24"
---
# 编译构建密钥库密码错误问题排查

**Q：编译报错“keystore password was incorrect”？**

**A**：问题现象：编译时出现错误，提示“ERROR - hap-sign-tool: error: ACCESS_ERROR, code: 109. Details: Init keystore failed: keystore password was incorrect”。请检查密钥库密码是否正确。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/AGxLrXA8TvuYG-PlmTRVDQ/zh-cn_image_0000002771935442.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=AAE5EB3C6E40F686E2974EA39E314025537C67B4C0C81210729EA1C7CC700F44)

报错原因：密钥库(p12)的密码错误。签名文件中的签名密码错误导致该问题出现。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/oL-JPmc7TYGJseXhJiMgAQ/zh-cn_image_0000002772095400.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=9E6CF88902E1BBD41AE9EC58019E3AA020396A8B3F8FFC60E21CE683339E12AA)

密钥库密码和密钥密码在创建p12文件时由开发者输入，请牢记这些密码。build-profile.json5文件中记录了密码的密文，但签名工具需要输入密码明文，不能直接使用build-profile.json5中的值。

常见场景：

1. 密码输入错误。
2. 在命令行中输入了密文。
3. 密钥（keyAlias）密码和密钥库（p12）密码混淆。

解决措施：重新自动签名可以解决该问题。

1. 点击File > Project Structure > Project > Signing Configs，打开签名配置页面。
2. 勾选“Automatically generate signing”（如果是HarmonyOS工程，还需勾选“Support HarmonyOS”），等待重新签名，点击OK。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/kpGnP5d6Q9KZZPFDiz2Yxw/zh-cn_image_0000002801215679.png?HW-CC-KV=V1&HW-CC-Date=20261205T121401Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC6DE105A966AF7FDA91A5F6C15381E1C4E43555C28B1B9DE6C8298D758388A6)
