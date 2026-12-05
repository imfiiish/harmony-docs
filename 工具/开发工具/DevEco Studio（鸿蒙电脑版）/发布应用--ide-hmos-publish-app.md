---
title: "发布应用"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-publish-app
fileName: ide-hmos-publish-app
lang: cn
section: "工具 > 开发工具 > DevEco Studio（鸿蒙电脑版）"
updated: "2026-11-28 01:35:12"
---
# 发布应用

HarmonyOS通过数字证书与Profile文件等签名信息来保证应用/元服务的完整性，应用/元服务上架到AppGallery Connect必须通过签名校验。因此，您需要使用发布证书和Profile文件对应用/元服务进行签名后才能发布。

#### 发布流程

开发者完成HarmonyOS应用/元服务开发后，需要将应用/元服务打包成App Pack（.app文件），用于上架到AppGallery Connect。发布应用/元服务的流程如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/F_5NSbtlSbWRmuMaeLi9PA/zh-cn_image_0000002820721175.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=2091250FBEE40B9EB8891713DD9CB47C4FD5B3368C225EC8D7D595A6CF6B64B6)

关于以上流程的详细介绍，请继续查阅本章节内容。

#### 准备签名文件

HarmonyOS应用/元服务通过数字证书（.cer文件）和Profile文件（.p7b文件）来保证应用/元服务的完整性。在申请数字证书和Profile文件前，需要通过鸿蒙电脑DevEco Studio提前生成密钥（存储在格式为.p12的密钥库文件中）和证书请求文件（.csr文件）。

基本概念

- 密钥：包含非对称加密中使用的公钥和私钥，存储在密钥库文件中，格式为.p12，公钥和私钥对用于数字签名和验证。
- 证书请求文件：格式为.csr，全称为Certificate Signing Request，包含密钥对中的公钥和公共名称、组织名称、组织单位等信息，用于向AppGallery Connect申请数字证书。
- 数字证书：格式为.cer，由华为AppGallery Connect颁发。
- Profile文件：格式为.p7b，包含HarmonyOS应用/元服务的包名、数字证书信息、描述应用/元服务允许申请的证书权限列表，以及允许应用/元服务调试的设备列表（如果应用/元服务类型为Release类型，则设备列表为空）等内容，每个应用/元服务包中均必须包含一个Profile文件。

#### 生成密钥和证书请求文件

1. 在主菜单栏单击构建 > 生成密钥和证书请求文件。
2. 在生成密钥和证书请求文件界面，可以单击Keystore File后的文件图标选择已有的密钥库文件（存储有密钥的.p12文件）。若没有密钥库文件，单击新建进行创建。下面以新建密钥库文件为例进行说明。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/T0gAXLuFRPySFjMqUyv9Qw/zh-cn_image_0000002820721177.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F1349447DE4933AE86BCE51F3F347E889C94013F70E8B7854D6B75236F0E9F4)
3. 在创建密钥存储文件窗口中，填写密钥库信息后，单击确认。
  - Keystore file(*.p12)：填写p12文件名，仅允许包含字母、数字、下划线（_）、中划线（-）、句号（.）。
  - Key store path：设置密钥库文件存储路径。
  - Key store Password：设置密钥库密码，必须由大写字母、小写字母、数字和特殊符号中的两种以上字符的组合，长度至少为8位。请记住该密码，后续签名配置需要使用。
  - Confirm Password：再次输入密钥库密码。
  - Key alias：密钥的别名信息，用于标识密钥名称。请记住该别名，后续签名配置需要使用。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/jLqxC_U2QKqTF642-lvYDQ/zh-cn_image_0000002791841234.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=870F69CEB3951556DB140F78656F84EED62FB8EA839609304823BBD19E7EF8C3)
4. 在生成密钥和证书请求文件界面中，确认信息后点击生成。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/d6tlIp4aQt6NDpNg45F-ZQ/zh-cn_image_0000002820681169.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=625CA32A5E4888A19209E38010C6F04372EF72DACE66143E1474C7D705578674)
5. 创建CSR文件成功后，可以在存储路径下获取生成的密钥库文件（.p12）和证书请求文件（.csr）。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/pabEOJS4Raq0YQQRqM-Y-w/zh-cn_image_0000002792001208.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=C33B6F8F6A4B03C63A9916238C7A09E92CACB587A2EE591C1C8F9BFD78DEAEB4)

#### 申请发布证书和Profile文件

1. 创建HarmonyOS应用/元服务。在AGC中创建一个HarmonyOS应用/元服务，用于申请发布证书和Profile文件，具体请参考创建HarmonyOS应用和创建元服务。
2. 申请发布证书和发布Profile文件。在AGC中申请、下载发布证书和Profile文件，具体请参考申请发布证书和申请发布Profile。
3. 申请完发布证书和发布Profile文件后，请在DevEco Studio中进行签名。
  - 如果申请元服务的签名证书，在“创建应用”操作时，“是否元服务”选项请选择“是”。
  - 使用发布证书和发布Profile文件进行手动签名，只能用来打包应用上架，不能用来运行调试工程。

#### 配置签名信息

使用制作的私钥（.p12）文件、在AppGallery Connect中申请的证书（.cer）文件和Profile（.p7b）文件，在DevEco Studio配置工程的签名信息，构建携带发布签名信息的APP。

在菜单栏单击

文件 > 项目结构 > ${default} > 签名配置

，分别配置密钥(.p12文件)、Profile(.p7b文件)和数字证书(.cer文件)的路径等信息，配置完毕后点击

生成签名文件

。

- Keystore File：选择密钥库文件，文件后缀为.p12。
- Keystore Password：输入密钥库密码。
- Key Alias：输入密钥的别名信息。
- Key Password：输入密钥的密码。
- Profile File：选择申请的发布Profile文件，文件后缀为.p7b。
- Certpath File：选择申请的发布数字证书文件，文件后缀为.cer。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/eD1dvYzhQSuz1npzR9HXIg/zh-cn_image_0000002792001210.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAD32E24058ED0E8A8E864235B0ACE70780E6840920C27653354F0D58B24AB36)

然后使用DevEco Studio生成APP，请参考[编译构建.app文件](#section1992513343374)。

#### 编译构建.app文件

应用上架时，要求应用包类型为Release类型。

打包APP时，DevEco Studio会将工程目录下的所有HAP/HSP模块打包到APP中，因此，如果工程目录中存在不需要打包到APP的HAP/HSP模块，请手动删除后再进行编译构建生成APP。

1. 单击Build > Build APP(s)，等待编译构建完成已签名的应用包。
  当未指定[构建模式](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-hmos-hvigor-compilation-options-customizing-guide#section192461528194916)时，构建APP包，默认Release模式；构建HAP/HSP/HAR包，默认Debug模式。即Build APP(s)，默认构建的APP包为Release类型，符合上架要求，开发者无需进行另外设置。
2. 编译构建完成后，可以在工程目录build > outputs > default下，获取带签名的应用包。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/HGZpr4BzSE-mIyWxGlrFcQ/zh-cn_image_0000002791841232.png?HW-CC-KV=V1&HW-CC-Date=20261205T121134Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB9A52D72BEC27CBF673E94547572B6D60B5C04C395D95A3462FB66338D4D15F)

#### 发布.app文件到应用市场

将HarmonyOS应用/元服务打包成.app文件后上架到应用市场，上架详细操作指导请参考[发布HarmonyOS应用](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-app-guide-0000002287176372)或[发布元服务](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-atomic-guide-0000002293651514)。
