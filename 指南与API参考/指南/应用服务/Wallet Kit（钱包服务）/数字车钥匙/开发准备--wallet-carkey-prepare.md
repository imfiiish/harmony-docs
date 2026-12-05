---
title: "开发准备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-carkey-prepare
fileName: wallet-carkey-prepare
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Wallet Kit（钱包服务） > 数字车钥匙"
updated: "2026-11-30 07:07:48"
---
# 开发准备

#### 准备图片素材

| 项目 | 尺寸规范 | 示例 |
| --- | --- | --- |
| 卡面logo | 128×128px，背景要求透明，底图要求128px直径白色圆形，logo居于中心位置。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/4ujUG3R6Q4uEq3vQJaY_LA/zh-cn_image_0000002797993038.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB6BA5A1C3CECCE683DA93E866CFD5C9C2EBB0E04F1599DC2826B4BDF58CC301) |
| 卡面背景 | 1312×820px，方形直角，请勿切圆角，图片的边框不要有白边。 | 见卡面logo的示例 |
| 卡面（logo+背景） | 将卡面logo和卡面背景按照示例进行组合。1312×820px，方形直角，请勿切圆角，图片的边框不要有白边；logo居于背景左上角，与背景左边和上边间距均为96px。 | 见卡面logo的示例 |
| 添加入口 | 尺寸要求256×256px，背景要求白色，方形直角，请勿切圆角，logo居于中心位置。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/zOUTq4E2S22J_gjK3x1YNA/zh-cn_image_0000002826632905.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2D57939128B6553D1DA2EB77A5E00C98BF71DABB7B5DCE064FF0B7595DDCABC) |
| 车主App logo | 特殊情况下（比如春节等节日、重大宣传目的等）车主App logo会附加宣传元素，请提供不附带宣传元素的原始的logo图片。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/HiFP2is1SwqX3YVME5VQCQ/zh-cn_image_0000002826512963.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=93EF531C8E6883987BE9A256A556EAD12E47DC7976AB142ED87387DAF17CC3CA) |

#### 准备配置和联调信息

下载并填写[准备配置和联调信息checklist](https://gitcode.com/HarmonyOS_Samples/wallet-kit-for-harmony-os_demo)。

#### 创建Wallet Kit服务

在创建Wallet Kit服务前，需要先创建企业项目与应用，参考[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)完成基本准备工作和指纹配置。

如果已经在HarmonyOS 5.0之前版本接入过ICCE车钥匙，可以跳过当前部分，直接复用已有的Wallet Kit服务。

1. 登录[AGC](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html#/)，点击“开发与服务”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/N8p8KtcrSbi9iF47ihlvjQ/zh-cn_image_0000002798152968.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=841FAC1A85FD088F019FA52721781B8B821E310B79F7596D913165D7C5A95E30)
2. 选择车主App所在的项目。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/Fjq4QvU2Q76cnqfY8qmpNA/zh-cn_image_0000002797993040.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=5338C86878FFB6A018A82470FC7E659A7724ED0F32205C9CEBA38A46EE095ACF)
3. 选择车主App对应的HarmonyOS应用，将会展示如下应用信息，其中Client ID和Client Secret会用于DK服务器向华为钱包服务器发起https请求时[获取AccessToken](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-rest-api-public#获取accesstoken)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/Ve7ClzsdRe6v17ZtNJ5VIQ/zh-cn_image_0000002826632907.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=1BF56B04D1EAA5553F1BDF11ECEC3644A19EC452244AC0E9582E94A2D38B9D58)
4. 选择“开放能力管理”，找到“华为钱包”，勾选并保存。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/Bx4aDaNrQ_G-nGKF3ABngQ/zh-cn_image_0000002826512965.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=EBFB7FAE0A2FA45FC045FBF42FBEFCDB13193CD80A09B029855CCA73D5A10E12)
5. 在车主App应用界面左侧的功能菜单中选择“钱包服务”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/lgr4kdZvTtKQK9NDIbEYTg/zh-cn_image_0000002798152970.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=58A62BE56237303D52B11728AC0B59D46D3884F2962134AAFF67BD5EE0E34313)
6. 点击“申请服务”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/YRrIwlzBS5-50QbFaTjMoQ/zh-cn_image_0000002797993042.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=ECEE6B0BB3151B1B84FF9E539DF724D43A624F4918A06C590C48F22F186716EA)
7. 选择“产品接入华为钱包服务”，然后点击“点击申请”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/k2bIreNPS_iFoT1DWfXBWA/zh-cn_image_0000002826632909.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=A674BB4B8C06B3029065847BCB89FE5C823CC93ED3317B18E5F1A0673C43E9B8)
8. 选择接入版本，点击“老版本”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/3lFbCHybSGi5gHgbWiVqEw/zh-cn_image_0000002826512969.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7F76C38BB89CA432D1C0CE7FDAB4FD8C7BC6458A9972DC99423823A47FBA6BB)
9. 配置Wallet Kit服务参数。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/BhBIdR_1Rki5JWCP18ecbw/zh-cn_image_0000002798152972.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=3759177B57EE1A40FF3B34C245C56024A95F52E419E816D9DF67F860D15C0608)
  | **参数** | **说明** |
  | --- | --- |
  | 服务类型 | 固定选择“钥匙”。 |
  | 服务项目 | 固定选择“ICCE车钥匙”。 |
  | 服务名称 | 建议使用品牌+车钥匙+环境名称，例如： XX车钥匙-生产环境 XX车钥匙-测试环境 该字段仅用于方便开发者区分自己配置的多个服务。 |
  | 服务号 | 该字段为ICCE车钥匙卡片的发卡机构标识，用于唯一标识发卡机构，钱包可根据此值进行发卡机构的管控。 |
  | 接入方式 | 固定选择“云端接入”。 |
  | 回调地址 | 参见[准备配置和联调信息](#准备配置和联调信息)中的“spNfcOperCallBackUrl”。 |
  | 用户公钥 | 按照“公钥操作步骤指导说明”提供的第一种方式：“网页、短信、Email、App应用内方式生成安全密钥”，使用该方式生成的公钥，并妥善保存公钥和私钥。 |
10. 配置NFC参数后，点击“下一步”，最终完成创建。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/tnqOaMlQQQKcIlh7qEmjlA/zh-cn_image_0000002797993044.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=902DDFE9B4C098F1FC5F77F56ED9F9B51E3691E42DC165B984172A1B9CA56077)

| **参数** | **说明** |
| --- | --- |
| 是否支持跨设备移动同步 | 固定选择“是”。 |
| 是否开通NFC能力 | 固定选择“是”。 |
