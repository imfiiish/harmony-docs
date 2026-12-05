---
title: "开发准备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-member-prepare
fileName: wallet-member-prepare
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Wallet Kit（钱包服务） > 会员卡"
updated: "2026-11-30 07:07:54"
---
# 开发准备

#### 创建Wallet Kit服务

请先参考“[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)”完成基本准备工作和指纹配置，再继续以下开发活动。

1. 登录[AppGallery Connect](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html)，点击“开发与服务”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/jUEL54LJQXGNX8-xgjtnRQ/zh-cn_image_0000002798152968.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=571329F4C44C28B8C9FE688FD615916C984595DAB62BFAA10C36E633BA0DCDDD)
2. 选择对应项目。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/lSlrXcAYRnCUIJN7hFL27g/zh-cn_image_0000002797993040.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=65F78AECBF04AEF71E94409BAEAF9C988FEE4E0458D6429674F2C14855BD5849)
3. 选择“钱包服务”，点击“申请服务”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/dHwYRAysRFm6cpFEFVrx-g/zh-cn_image_0000002797993042.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=04432202BC98B88175A75DF54815EA898A2B0E4B546EE7C3E19FEAB18B7E1EB6)
4. 点击“点击申请”，并选择新版本。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/jGpm4IHHRQue_DFPArub6A/zh-cn_image_0000002826632909.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A74AB7472EE618E33D7C2CE2FD78C0FDE0B63061A504C3CA29C5A4E16878AFF)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/Hw-AZyI6SQm0JIl0TJKf2w/zh-cn_image_0000002797993052.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=41CDCC642FEB168F51B62712ED18B3C94B6F013401F5D3B0DB43E3C3477B1AB7)
5. 配置Wallet Kit服务参数：服务类型选择卡，服务子类型选择会员卡，服务项目按需选择，并指定服务号、开发者服务公钥及开发者云侧服务地址前缀后，点击“下一步”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/DfJHcZ5kRHSVBTaLFPcDkw/zh-cn_image_0000002826632919.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=AEFD91989199AB58B7D2A4A59E71EF05BD46B0751363ECDBF0DD57F1FADA4400)
  | **参数** | **说明** |
  | --- | --- |
  | 服务名称 | Wallet Kit首页列表展示该开发者所有创建的服务时，服务名称用于区分不同的服务。建议命名为公司简称+Wallet Kit+应用场景，长度不超过64个字符。 |
  | 服务类型 | 固定选择“卡”。 |
  | 服务子类型 | 固定选择“会员卡”。 |
  | 服务项目 | 选择接入的服务项目。 |
  | 默认卡名称 | 在钱包内显示的默认卡名称 ，长度不超过64个字符。 |
  | 服务号 | 开发者服务号，用于区分不同的项目和服务。建议格式为【hwpass.公司简称.项目名称.pass.服务项目】，须以hwpass开头 (自动填充，无需输入)，可为数字、字母，长度不超过32个字符。 |
  | 服务公钥 | Wallet Kit服务器认证开发者身份的凭证。依据页面上的"公钥操作步骤指导说明"生成公钥并回填。 |
  | 服务器地址前缀 | 开发者服务器地址，用于Wallet Kit服务器在开卡或删卡成功后回调开发者。如果不需要回调结果，可以不填该字段。 |
6. 配置NFC&二维码参数：按需选择卡片激活设备限制，默认选择开通NFC能力，开通NFC能力，同时需要配置应用ID和文件参数，按需选择二维码配置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/4EL1d6cGQHyWZUvrQvwlDQ/zh-cn_image_0000002826632927.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=617F2D9B1BA294E0AE52AE87A8864B70C34529F01AFC59E8679DA8EA7F248F3C)
  | **参数** | **说明** |
  | --- | --- |
  | 卡片激活设备限制 | 用于控制设备激活限制。 单设备专属：激活后仅限当前设备使用，更换需解绑。 多设备共享：统一账号下支持多台设备同时激活。 |
  | 是否开通NFC能力 | 固定选择“是”。 |
  | 应用ID | 通过“获取AID”按钮创建新应用ID，内容格式为16进制数（字符为 0-F），最大长度为32（推荐32位）。 |
  | 外部认证密钥 | 用于离线读写卡时外部认证校验。内容格式为16进制数（字符为 0-F），最大长度为32（推荐32位）。 |
  | 文件参数定义 | 密钥信息，用于对指定文件区域读写权限的控制。内容格式为16进制数（字符为 0-F），最大长度为32（推荐32位）。 |
  | 是否需展示二维码 | 用于控制是否展示二维码。如果配置展示二维码需要配置二维码配置。 |
  | 二维码类型 | 用于控制二维码类型。 |
  | 是否可反馈交易结果 | 用于控制扫码后是否支持跳转到成功页面，只有动态二维码才支持，静态二维码默认配置否。如果配置是，需要提供相应API接口以便钱包实时请求扫码结果。 |
  | 刷卡页是否默认展码 | 用于控制刷卡页是否默认展码。 |
7. 配置添加预览信息：按要求上传卡面底图。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/vjSexotgQcimC93aR9TrLA/zh-cn_image_0000002826512987.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1DB52314F05D38F4502747D93C5C061A658F432AA6587B5858883CF69798CAB)
8. 配置卡详情页信息：按需配置卡面个性化信息，功能区，运营区以及官方App/元服务跳转。
  个性化信息配置：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/FT0K04DwSKacJJveyA3a2g/zh-cn_image_0000002798152990.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=AB1ED078764D50BE8DC97676D4ACDBDBC26C5727605526A841C0E6A018D050CE)
  | **参数** | **说明** |
  | --- | --- |
  | 是否展示前缀 | 是否需要展示个性化字段的前缀（如：“号码：8888”），如需展示，可以自定义前缀名称，勾选字段后可预览效果。 |
  | 文字颜色 | 个性化字体颜色，可以用左边的选色版选色也可以自己编辑要求6位十六进制色值，以#开头，建议用默认值#ffffff。 |
  | 文字位置 | 用于控制个性化信息在卡面展示的位置，有靠近底部和居中两种位置选择。 |
  | 字段位置 | 按需勾选需要的字段，按需配置前缀值（如果勾选展示前缀），文字大小（建议默认值14），填写示例值，右边可以看到预览效果。 |
  功能区配置：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/q-CuoPSrSRG6ibwj8z3Xjg/zh-cn_image_0000002797993062.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E0A46F39401AD58F80DA95CB616C4462D2694660B79D193340EF94F152A446F)
  | **参数** | **说明** |
  | --- | --- |
  | 卡片信息 | 用于展示卡面提供服务方（按需配置多语言）信息，按需勾选卡号和联系客服（客服电话方便用户联系）。在详情页点击卡面信息会跳转卡面信息展示。右边可以看到预览效果。 |
  | 删除 | 用于控制钱包内删卡。 |
  运营区配置：可以按需配置服务菜单（最多支持5个），是否提供使用记录查看链接，选择后按照提示配置即可，右边可以查看配置的预览效果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/5teCvepPQ9Sc3J4OCKam5g/zh-cn_image_0000002826632929.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=157B87865F7C90FA80AB51F74DDE6786C274A095E164A56A69D2EDC6101AE0B7)
  | **参数** | **说明** |
  | --- | --- |
  | 服务菜单 | 用于控制详情页的运营区。如果需要配置，点添加按钮后需要配置菜单名称（多语言可选）以及跳转地址。 |
  | 是否提供使用记录查看链接 | 用于控制详情页的运营区是否展示使用记录。 |
  | 是否提供华为服务号入口 | 控制详情页的运营区的服务号是否展示，如果需要配置，则填写开通服务号的ID和名称。 |
  官方App/元服务跳转配置：按需配置官方App/元服务跳转，如果选择是，需要按需配置跳转链接，右边可以查看配置的预览效果。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/MFbnTA0ATkO_82QtiAsiLw/zh-cn_image_0000002826512989.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC5E4BE2ACC2996963E358273580777ABC6C78F10D4E560C7C4B6454EFEE5323)
9. 提交前进行信息核对及预览，确认无误后，点击“提交”完成会员卡Wallet Kit服务接入配置。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/I2pA09fmSDGxJd4-7lNKOw/zh-cn_image_0000002797993056.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=1145B7FB9F8D001C1DF703916E154287EB98D685E6EC60E0EE83DB4F782196A6)
