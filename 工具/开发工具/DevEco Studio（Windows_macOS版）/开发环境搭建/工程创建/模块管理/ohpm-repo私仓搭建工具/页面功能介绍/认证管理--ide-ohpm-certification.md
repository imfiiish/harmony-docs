---
title: "认证管理"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-certification
fileName: ide-ohpm-certification
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 开发环境搭建 > 工程创建 > 模块管理 > ohpm-repo私仓搭建工具 > 页面功能介绍"
updated: "2026-11-28 01:34:42"
---
# 认证管理

当前ohpm-repo的认证方式有证书认证和AccessToken两种方式：

证书认证：在使用ohpm客户端执行publish，unpublish或dist-tags相关命令时，通过嵌入加密SSH证书进行身份验证。

AccessToken认证：将ohpm-repo生成的AccessToken配置到ohpm客户端配置文件中，实现publish、unpublish、dist-tags、info和install等操作的免密认证。

#### 证书认证

使用ohpm发布包时，需要先在配置文件.ohpmrc文件中配置publish_id和key_path。publish_id对应发布码，key_path对应私钥的地址，其详细发布流程见[使用命令行工具发布](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-ohpm-repo-quickstart#section182904013257)。认证管理主要是管理私钥对应的公钥信息，在用户使用ohpm发布包时进行校验。认证管理页面效果如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/64w8cMcTRFyEfiKjKGORrQ/zh-cn_image_0000002792863614.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=1171CBB7ED5305AD672C35644D435B3CFB545C229FA72E24C96775D7E68EC3FD)

1. 点击新增，弹出添加公钥面板，可以添加公钥信息。一个用户最多可以添加十条公钥信息。通过配置不同的公钥信息，可以实现多人共享该用户使用ohpm进行发布包操作。页面效果如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/_oTukT9_SZWj70A53Kc8TA/zh-cn_image_0000002821823535.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=745ADB441713902834BD95E74A84717B1839094BD21F1443584BF7883FDEC87F)
2. 点击如何生成公钥，可查看公钥生成的说明，页面效果如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/04XljufQTbGsMrFMbIlfLw/zh-cn_image_0000002821823543.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=D4EDA5C6DFA908C1B5F7B410C909777858C90BF1262D0077CAB3B2A1B3120465)
3. 点击删除，可以删除已经存在的公钥信息，页面效果如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/gMu7aaUnR5a71C_T0s7NEw/zh-cn_image_0000002793023606.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=B278A83E4EF56E49973A3BF3C8E3889CE5CAF70BACB5D84A646A321A9D220C34)

#### AccessToken

AccessToken是ohpm-repo 2.1.0版本新引入的认证机制（需配套使用1.6.0及以上版本的ohpm命令行工具），用户通过ohpm-repo界面生成Token，并将其配置至ohpm客户端配置文件中。在与ohpm-repo交互时，客户端会自动附带Token进行身份验证。

该Token分两种权限等级：只读Token允许执行info和install操作；读写Token除了包含只读权限外，还支持publish，unpublish和dist-tags相关操作。每位用户每种权限类型的Token最多可生成10个，首次生成时系统自动复制到剪贴板，后续不再显示完整Token内容。AccessToken页面效果如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/V87jyDEIQ96nkEtl78IINw/zh-cn_image_0000002821823529.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=DCC7B22FA84FA50012ACF1B53CE236812FD84B0E2BCBF9DBFB3E4852BF5BBB69)

1. 点击生成只读Token，ohpm-repo将自动生成一个专用于ohpm客户端进行包信息查询（info）和安装包（install）操作的认证Token，页面效果如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/SjTX1CMsTfGI2xbfqAupXA/zh-cn_image_0000002793023590.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=3AEEF9FF612B474C8E889463B82C0A0E99CBA42A40BD1362AE5B7A51A628D4BA)
2. 点击生成读写Token，ohpm-repo将自动生成一个专用于ohpm客户端进行包信息查询（info）、安装包（install）、发布包（publish）、下架包（unpublish）和版本标记（dist-tags）操作的认证Token。页面效果如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/c-FRBKWXTVOZTUmYTvQKmw/zh-cn_image_0000002821823547.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=B6662E9D2A1A268F45037556D13AF384327962B92D31FC511AC37EBBB6D88341)
3. 点击AccessToken指南，随即显示使用教程，指导如何有效使用和配置AccessToken。页面效果如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/jbo49EfxTo-aW7VD1QsdTg/zh-cn_image_0000002821743539.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=6522E0DD6CCFA91535655AC779352FCEE06A70ECEFF779D17656A54FD0989520)
4. 点击删除，删除对应的Token。页面效果如下图所示：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/QnBRIcf9Se-9I1uXeYzRAQ/zh-cn_image_0000002821823523.png?HW-CC-KV=V1&HW-CC-Date=20261205T121122Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF86510B56AF7086D62F3548770A1AF905F1A92073E1B49996B340A5B8789663)
5. AccessToken的使用：
  1. 通过ohpm-repo页面生成Token。
  2. 将Token配置在ohpm客户端的.ohpmrc配置文件中，配置示例如下所示：
    ```
    //127.0.0.1:8088/repos/ohpm/:_auth=readWriteToken
    //127.0.0.1:8088/repos/ohpm/:_read_auth=readOnlyToken
    ```
    其中//127.0.0.1:8088/repos/ohpm/是您ohpm-repo的registry地址去除协议名的部分，:_auth和:_read_auth分别代表配置为读写Token或只读Token，readWriteToken和readOnlyToken代表Token具体的值。ohpm客户端执行info、install操作会优先使用只读Token，如果只读Token不存在才会使用读写Token。ohpm客户端执行publish、unpublish和dist-tags操作时只会使用读写Token。每种Token最多配置三条。
