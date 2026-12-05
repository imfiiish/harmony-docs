---
title: "开发准备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-travel-prepare
fileName: wallet-travel-prepare
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Wallet Kit（钱包服务） > 出行凭证"
updated: "2026-11-30 07:08:00"
---
# 开发准备

#### 创建Wallet Kit服务

请先参考“[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)”完成基本准备工作和指纹配置，再继续以下开发活动。

1. 登录[AppGallery Connect](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html)，点击“开发与服务”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/6BHO6jxXSJmS4zImznDAqA/zh-cn_image_0000002798152968.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=9036BC84B8BB6588858F906DB26DA514FEA116DBF8AD5BE15565AA00F9BD4AF4)
2. 选择对应项目。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/QY8Ia0EGTlGny2aMJPkzvQ/zh-cn_image_0000002797993040.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=CCE619754CEE71102DA32B1A3FD01F6B6936A9F69B7BFA4EBE0D44D203EFD692)
3. 选择“钱包服务”，点击“申请服务”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/QQSet2fIQ8OsRoZhzhFPVA/zh-cn_image_0000002797993042.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA7EECC4E774D8D32DFFA752F9C52F95F32060E66452DEA8606C5555E72770BF)
4. 点击“点击申请”，并选择新版本。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/vId-9K_aRGy23ernWaznAw/zh-cn_image_0000002826632909.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D61310CD45C7711DFDB82E8AE5859FF260D83365F6169E3FAF3E87C70DD34B5)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/AdFyE_OdTZmaACys6J26CQ/zh-cn_image_0000002797993052.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=0DCE05E22CC0153C0155363A306677773D926FA0B195D85C2CE7BF342884FC69)
5. 配置Wallet Kit服务参数：服务类型选择票，服务子类型选择出行凭证，服务项目按需选择，并指定服务号、开发者服务公钥及开发者云侧服务地址前缀后，点击“下一步”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/MI3n52gQTa6q3KXSag6NKA/zh-cn_image_0000002826632919.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=D9EA39EAD8E4A7A7AF1C14C77D76FB3D8F0FC78843A4E8792B48A5914FB5BA70)
  | **参数** | **说明** |
  | --- | --- |
  | 服务名称 | Wallet Kit首页列表展示该开发者所有创建的服务时，服务名称用于区分不同的服务。建议命名为公司简称+Wallet Kit+应用场景，长度不超过64个字符。 |
  | 服务类型 | 固定选择“票”。 |
  | 服务子类型 | 固定选择“出行凭证”。 |
  | 服务项目 | 选择接入的服务项目。 |
  | 默认卡名称 | 在钱包内显示的默认卡名称 ，长度不超过64个字符。 |
  | 服务号 | 开发者服务号，用于区分不同的项目和服务。建议格式为【hwpass.公司简称.项目名称.pass.服务项目】，须以hwpass开头 (自动填充，无需输入)，可为数字、字母，长度不超过32个字符。 |
  | 服务公钥 | Wallet Kit服务器认证开发者身份的凭证。依据页面上的"公钥操作步骤指导说明"生成公钥并回填。 |
  | 服务器地址前缀 | 开发者服务器地址，用于Wallet Kit服务器在开卡或删卡成功后回调开发者。如果不需要回调结果，可以不填该字段。 |
6. 配置NFC&二维码参数：可展码通行，但不涉及NFC，默认在用户华为账号登陆的所有设备可见，不支持动态二维码，推荐配置如下。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/efRXJRdtQiWye1sscKnRCg/zh-cn_image_0000002826632941.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=A9427861ED08E56A38F0D0EDD603334106EF4E44325331BACD2AB736CCF1B599)
7. 配置添加预览信息：按要求上传卡面底图。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/HbLE5CyHRDiKlory2ABEGw/zh-cn_image_0000002826513001.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=2CB43C7CF4727BCAD9DAF003E9063B025241A82D0B2C399F24D6B150E08938A0)
8. 配置卡详情页信息：按需配置卡面个性化信息，功能区，运营区以及官方App/元服务跳转。
  基本信息配置：可指定背景色、字体颜色、LOGO等，并输入样例信息查看实际出行凭证的效果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/XnLrccfZQp-lvgWavABrwQ/zh-cn_image_0000002798153004.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4885D717162EE0AEC749F6E35420F796C6BFD2F2B5C83906B12D451E0AEB6C3)
  主要信息配置：支持自定义标签及内容，最多支持4个栏位。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/uuL2iewERc2506PT9VvS1g/zh-cn_image_0000002797993076.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=02FE5C9628D25500C7C1A089556A496BF0704454946B46FD8B24837573596363)
  次要信息配置：支持自定义标签及内容，最多支持4个栏位。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/NAlDILYSQuenACrzFElMiw/zh-cn_image_0000002826632943.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB6387BA1627697AE094E242D34C28AC5F1AC7C1CB681E25835A526F68DC9017)
  补充信息区配置：该区域不展示标签，仅展示内容。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/lWotXKctQpK3rBk9RSVWEQ/zh-cn_image_0000002826513003.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=382287777437A8DB281572DBD94DCE25BCB7C9B7913E2822651DF55151FCBF54)
  功能区配置：支持卡片信息和删除功能。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/zazg2IWyR5uG8inInD15UA/zh-cn_image_0000002798153006.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=FACD891A4FED1FB031EBD53CE207AD12B5C528A3EB5972E89596D15DB9660785)
  | **参数** | **说明** |
  | --- | --- |
  | 卡片信息 | 用于展示卡面提供服务方（按需配置多语言）信息，按需勾选卡号和联系客服（客服电话方便用户联系）。在详情页点击卡面信息会跳转卡面信息展示。右边可以看到预览效果。 |
  | 删除 | 用于控制钱包内删卡。 |
  运营区配置：可以按需配置服务菜单（最多支持5个），按需配置是否提供使用记录查看链接以及华为服务号入口，右边可以查看配置的预览效果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/gxTR72rvSXaKW0TJYG-tPA/zh-cn_image_0000002797993078.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=D57A34F80089BA816DE52C30155F929AFCAD9D7985784866614003BF47F098F8)
  | **参数** | **说明** |
  | --- | --- |
  | 服务菜单 | 用于控制详情页的运营区。如果需要配置，点添加按钮后需要配置菜单名称（多语言可选）以及跳转地址。 |
  | 是否提供使用记录查看链接 | 用于控制详情页的运营区是否展示使用记录。 |
  | 是否提供华为服务号入口 | 控制详情页的运营区的服务号是否展示，如果需要配置，则填写开通服务号的ID和名称。 |
  官方App/元服务跳转配置：按需配置官方App/元服务跳转，如果选择是，需要按需配置跳转链接，右边可以查看配置的预览效果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/kXUgVirlRBq1DV-1toIA3w/zh-cn_image_0000002826632945.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=D901D9E5696ABCF6593D138C1749B6B53915D8924BC728B3ECDE78ADFCB9C187)
9. 提交前进行信息核对及预览，确认无误后，点击“提交”完成出行凭证Wallet Kit服务接入配置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/uEIFI2jpQgyxynS5aWG8eQ/zh-cn_image_0000002797993056.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=0958D3F622004DF6265E83AB83F46AB4D197F4D0666E32B2B4D8B092C0FD155F)
