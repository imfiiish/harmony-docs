---
title: "开发准备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-generalcard-prepare
fileName: wallet-generalcard-prepare
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Wallet Kit（钱包服务） > 通用凭证"
updated: "2026-11-30 07:08:06"
---
# 开发准备

#### 创建Wallet Kit服务

请先参考“[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)”完成基本准备工作和指纹配置，再继续以下开发活动。

1. 登录[AppGallery Connect](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html)，点击“开发与服务”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/soVP_ejUQcyxAAYZ1V5jpg/zh-cn_image_0000002798152968.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=77CA76FAB9149BB5EFF3AD14495EFB7D1BB4420A25339AFF49A773174B203342)
2. 选择对应项目。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/xoMfQUsnSXKXwUVnSqWyOw/zh-cn_image_0000002797993040.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC7A998E32CB1C044AFF4C3F5D34A054B6DB437FADF2C57AF3B7D69CE3C6FF69)
3. 选择“钱包服务”，点击“申请服务”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/3MZeoYmTQNei1-kUl8k6mw/zh-cn_image_0000002797993042.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=BEB5CAA2D555FB551A6938ACDE4990D8A1166B406831B201AC8ECC4EA2FDC17D)
4. 点击“点击申请”，并选择新版本。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/UA_bl7WxS3ePdzB_FugEVA/zh-cn_image_0000002826632909.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=DBD022C057E4308FDCB5E5B5F4EBFAF8574B6A38540F5C7C605A20B4707DB2B5)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/WSDgv1WfT8-uLr7JaSX-pA/zh-cn_image_0000002797993052.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=C40BC08E28D01AF178BFE6575915E13F99804E33AFAAE59EDC0A5AA7096E5162)
5. 配置Wallet Kit服务参数：服务类型选择票，服务子类型选择通用凭证，服务项目按需选择，并指定服务号、开发者服务公钥及开发者云侧服务地址前缀后，点击“下一步”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/eYieEIV_Rs-Q49SCssQMbg/zh-cn_image_0000002826632919.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=4704C85DFB251492A22616E597B42422106B8FAD3E6D6062493C5C2C310490B1)
  | **参数** | **说明** |
  | --- | --- |
  | 服务名称 | Wallet Kit首页列表展示该开发者所有创建的服务时，服务名称用于区分不同的服务。建议命名为公司简称+Wallet Kit+应用场景，长度不超过64个字符。 |
  | 服务类型 | 固定选择“票”。 |
  | 服务子类型 | 固定选择“通用凭证”。 |
  | 服务项目 | 选择接入的服务项目。 |
  | 默认卡名称 | 在钱包内显示的默认卡名称，长度不超过64个字符。 |
  | 服务号 | 开发者服务号，用于区分不同的项目和服务。建议格式为【hwpass.公司简称.项目名称.pass.服务项目】，须以hwpass开头 (自动填充，无需输入)，可为数字、字母，长度不超过32个字符。 |
  | 服务公钥 | Wallet Kit服务器认证开发者身份的凭证。依据页面上的"公钥操作步骤指导说明"生成公钥并回填。 |
  | 服务器地址前缀 | 开发者服务器地址，用于Wallet Kit服务器在开卡或删卡成功后回调开发者。如果不需要回调结果，可以不填该字段。 |
6. 配置NFC&二维码参数：按需选择卡片激活设备限制，可展码通行，但不涉及NFC，默认在用户华为账号登陆的所有设备可见，不支持动态二维码，推荐配置如下。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/sTvSmxWvRfqmvuhkXXRMbg/zh-cn_image_0000002826632949.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=C36C6145D01E43EBB7260AA28A74A9F66BFE3F37A2A31FCC002B77C59012FA34)
7. 配置添加预览信息：按要求上传卡面底图。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/ubW08dQARCGSPGkIoynbXQ/zh-cn_image_0000002826513011.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD2490807A09D1B3BCE5F28CD68B03C7969F83B34ADF0D38EFFAD93D4C122B60)
8. 配置卡详情页信息：按需配置卡面个性化信息，功能区，运营区以及官方App/元服务跳转。
  基本信息配置：可指定背景色、字体颜色、LOGO等，并输入样例信息查看实际通用凭证的效果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/jEYzahuKS9KqjG_Z9ry71Q/zh-cn_image_0000002798153012.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDAEF6CE7FF30284E2FD88BBA23AE18A08AE7B94E89E6365419B34B1F0979F9D)
  主要信息配置：支持自定义标签及内容，最多支持4个栏位。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/Dt_wfPqjSK6J9lGR155UyQ/zh-cn_image_0000002797993076.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C64B059730F085B182AA5811DC08280CF1426FC4AC4F29CF0BB8B518B96856F)
  次要信息配置：支持自定义标签及内容，最多支持4个栏位。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/nYvA-ASJQRmPdKA3SoCdgg/zh-cn_image_0000002826632943.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC9C7B560D34D8E908010C20F03FF1E1DD69C93CF28263A6CE403E0AAAFB5A7F)
  功能区配置：支持卡片信息和删除功能。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/7v5U2En4RJWdpdkumOKV7g/zh-cn_image_0000002798153006.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E9622B171B6D6E6BD2F7F2A3E01FF13A677B20F22472D01A25E0C5BC01898F1)
  | **参数** | **说明** |
  | --- | --- |
  | 卡片信息 | 用于展示卡面提供服务方（按需配置多语言）信息，按需勾选卡号和联系客服（客服电话方便用户联系）。在详情页点击卡面信息会跳转卡面信息展示。右边可以看到预览效果。 |
  | 删除 | 用于控制钱包内删卡。 |
  运营区配置：可以按需配置服务菜单（最多支持5个），按需配置是否提供使用记录查看链接以及华为服务号入口，右边可以查看配置的预览效果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/hSUaCgUHThy2tDzl8QfPIA/zh-cn_image_0000002797993078.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=F05B093273D96F08ED75156AEDD629934890785BE2AC4FBFC92B1C99FFD8FFF9)
  | **参数** | **说明** |
  | --- | --- |
  | 服务菜单 | 用于控制详情页的运营区。如果需要配置，点添加按钮后需要配置菜单名称（多语言可选）以及跳转地址。 |
  | 是否提供使用记录查看链接 | 用于控制详情页的运营区是否展示使用记录。 |
  | 是否提供华为服务号入口 | 控制详情页的运营区的服务号是否展示，如果需要配置，则填写开通服务号的ID和名称。 |
  官方App/元服务跳转配置：按需配置官方App/元服务跳转，如果选择是，需要按需配置跳转链接，右边可以查看配置的预览效果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/OQqrAI2ySO-_KYiiLy4yIg/zh-cn_image_0000002826632945.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A63462DBC378A3FDCB617FD63D4B7BD59DE931768F5B38A0340F7998CAAF15E)
9. 提交前进行信息核对及预览，确认无误后，点击“提交”完成通用凭证Wallet Kit服务接入配置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/jQ8biImpT0qBphGZMdGzig/zh-cn_image_0000002797993056.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7ED64320A0E7182234EC3F36776AA6D0DA089F84A4CC27B8FD8F4A8B3562E89)
