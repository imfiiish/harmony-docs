---
title: "开发准备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-ticket-prepare
fileName: wallet-ticket-prepare
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Wallet Kit（钱包服务） > 活动/景点门票"
updated: "2026-11-30 07:08:03"
---
# 开发准备

#### 创建Wallet Kit服务

请先参考“[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)”完成基本准备工作和指纹配置，再继续以下开发活动。

1. 登录[AppGallery Connect](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html)，点击“开发与服务”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/5Vce2TM4Ri6o4jMD6DQCDg/zh-cn_image_0000002798152968.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=A4EF10A99D3B84CA89DE463F11B73A22A136808711599B071C1A42D9CF78D692)
2. 选择对应项目。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/TSr94Xz0RUeXY9LcZzr9cQ/zh-cn_image_0000002797993040.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=378284EDC7761991733799FE770961A02085BF96823719CB87583B133E1E3C39)
3. 选择“钱包服务”，点击“申请服务”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/HQMGDPYUTX2-HdwtcUOFLA/zh-cn_image_0000002797993042.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=E67FC8401433644F733AEC0AC37CA507F755382420EDB6302380CA42F4D30974)
4. 点击“点击申请”，并选择新版本。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/KAsbPRrDTqyjHeFkL2a8iQ/zh-cn_image_0000002826632909.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6DF908849F84D6044129CBAF2C735E97867BBCBC6F7484E611EBA2601CE6617)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/mkAhDZKiRlaCQJB6as-_AA/zh-cn_image_0000002797993052.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=1DD1454CD3414141FF5CD55F481BDAFA2C19F8B4B6DF746B50A5D7AADF3C1843)
5. 配置Wallet Kit服务参数：服务类型选择票，服务子类型选择门票，服务项目按需选择，并指定服务号、开发者服务公钥及开发者云侧服务地址前缀后，点击“下一步”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/-rZcXLnQRouLPn0EZ25p2A/zh-cn_image_0000002826632919.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=78112196510BF1DF8419248ADC6D0329CF8964B1733037161FEB4123F01B20E1)
  | **参数** | **说明** |
  | --- | --- |
  | 服务名称 | Wallet Kit首页列表展示该开发者所有创建的服务时，服务名称用于区分不同的服务。建议命名为公司简称+Wallet Kit+应用场景，长度不超过64个字符。 |
  | 服务类型 | 固定选择“票”。 |
  | 服务子类型 | 固定选择“门票”。 |
  | 服务项目 | 选择接入的服务项目。 |
  | 默认卡名称 | 在钱包内显示的默认卡名称 ，长度不超过64个字符。 |
  | 服务号 | 开发者服务号，用于区分不同的项目和服务。建议格式为【hwpass.公司简称.项目名称.pass.服务项目】，须以hwpass开头 (自动填充，无需输入)，可为数字、字母，长度不超过32个字符。 |
  | 服务公钥 | Wallet Kit服务器认证开发者身份的凭证。依据页面上的"公钥操作步骤指导说明"生成公钥并回填。 |
  | 服务器地址前缀 | 开发者服务器地址，用于Wallet Kit服务器在开卡或删卡成功后回调开发者。如果不需要回调结果，可以不填该字段。 |
6. 配置NFC&二维码参数：可展码通行，但不涉及NFC，默认在用户华为账号登陆的所有设备可见，不支持动态二维码，推荐配置如下。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/4QZyudrRQZWkj-IDn3ntXw/zh-cn_image_0000002797993080.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF18912F8A9B3E403A4BD56C3589AB4AF78FACD7FAFF57BD6DBA81F8490D6E82)
7. 配置添加预览信息：按要求上传卡面底图。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/Pg19CWLkT0myOMehx4j7ng/zh-cn_image_0000002826632947.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=D78CB940F750A4CB8686A5EC20AB271B48DC5390603137155C7B55607A4E0854)
8. 配置卡详情页信息：按需配置卡面个性化信息，功能区，运营区以及官方App/元服务跳转。
  基本信息配置：可指定背景色、字体颜色、LOGO等，并输入样例信息查看实际活动/景点门票的效果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/XMNbb3O-TWKmYVkMsXKERA/zh-cn_image_0000002826513007.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=0AD8600620986A6CA4E851A5458DE2B92AA3AA325BB1769BDBA0EB897A52954F)
  主要信息配置：支持自定义标签及内容，最多支持4个栏位。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/fADkyvzuTmGJgDCnlf9cZQ/zh-cn_image_0000002797993076.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=8DE998DA958496BC7349C94ECBEE9BC24B9506EA41A194540D675CCC6C1EFCA5)
  次要信息配置：支持自定义标签及内容，最多支持4个栏位。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/G7--0tP6SHyf8Kwh61jxrg/zh-cn_image_0000002826632943.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=9178D93C8E859CFB122E73237AB9687C93484F1E297CC089B9B55A0C6160C080)
  功能区配置：支持卡片信息和删除功能。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/eLThBbAZS4KjW2D2lMNKrg/zh-cn_image_0000002798153006.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=7295B544DDC092FC81809D098462481A1F8979E696005ED0F725B07196C2BE8D)
  | **参数** | **说明** |
  | --- | --- |
  | 卡片信息 | 用于展示卡面提供服务方（按需配置多语言）信息，按需勾选卡号和联系客服（客服电话方便用户联系）。在详情页点击卡面信息会跳转卡面信息展示。右边可以看到预览效果。 |
  | 删除 | 用于控制钱包内删卡。 |
  运营区配置：可以按需配置服务菜单（最多支持5个），按需配置是否提供使用记录查看链接以及华为服务号入口，右边可以查看配置的预览效果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/l0ISu1Y6TB-HD_dc63xz1A/zh-cn_image_0000002797993078.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=550E3EE753F92F1B1E5EE8645E799D3935DA953334955A12BD5DA6780A9FA3F5)
  | **参数** | **说明** |
  | --- | --- |
  | 服务菜单 | 用于控制详情页的运营区。如果需要配置，点添加按钮后需要配置菜单名称（多语言可选）以及跳转地址。 |
  | 是否提供使用记录查看链接 | 用于控制详情页的运营区是否展示使用记录。 |
  | 是否提供华为服务号入口 | 控制详情页的运营区的服务号是否展示，如果需要配置，则填写开通服务号的ID和名称。 |
  官方App/元服务跳转配置：按需配置官方App/元服务跳转，如果选择是，需要按需配置跳转链接，右边可以查看配置的预览效果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/Ww0OKvxWSVKdqNFyOSLoqA/zh-cn_image_0000002826632945.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=60F0A6A6CB13DA4967453C418EF274B3B3856863CD1BF9079FB12E216D9ADCDE)
9. 提交前进行信息核对及预览，确认无误后，点击“提交”完成活动/景点门票Wallet Kit服务接入配置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/_Kw1aTwVQ9-JFpodiXP7uQ/zh-cn_image_0000002797993056.png?HW-CC-KV=V1&HW-CC-Date=20261205T121215Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C2003AE938F6D01F7D8ABE46A59D09822F84E1545C1949EDAD0927FA24773F6)
