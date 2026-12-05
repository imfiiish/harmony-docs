---
title: "分阶段发布（7天内自动更新）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-maintain-phased-release-7day-0000002279615726
fileName: agc-help-maintain-phased-release-7day-0000002279615726
lang: cn
section: "上架分发与运营 > 上架 > 维护应用"
updated: "2026-10-09 13:45:41"
---
# 分阶段发布（7天内自动更新）

**相对旧版分阶段发布，分阶段发布（7天内自动更新）具备以下全新能力：**

- 具备7天内按固定百分比覆盖用户的自动更新能力，百分比覆盖进程支持提速直至全网发布。
- 发布过程中所有用户主动下载均为新版本，旧版本用户也可以通过应用市场搜索下载新版本。
- 可实现指定用户的版本更新：先暂停分阶段发布，然后把AppGallery详情页链接通过应用内弹窗发给指定用户，引导用户更新到最新版本。
- 支持通过Publishing API进行分阶段发布的设置，详见更新分阶段发布。
- 您可以选择让应用审核通过后立即上架，也可以指定一个特定时间上架（和全网发布指定时间上架一致）。

**注意**：在新分阶段发布版本上架成功后，即覆盖了全网在架包，应用内检查更新的接口需要做适配调整。

- 被百分比覆盖的用户，仍然可以使用AppGallery Kit的检查更新接口在应用内弹框引导更新，不受影响。

- 未被百分比覆盖的低版本用户，无法通过AppGallery Kit检查全网在架包的更新，但您可以在应用内弹框，引导这些用户升级到新的分阶段版本，具体操作请参见应用市场详情页展示。

在当前上架版本为全网发布时，您可以采用分阶段发布（7天内自动更新）的方式进行应用升级。采用此方式发布，您可以按照1%、2%、5%、10%、20%、50%、100%的比例向已在应用市场开启自动更新应用的用户发布更新的版本。通过阶段性的版本更新，您可以快速获取用户对新版本的反馈意见，降低该版本出现问题的风险。

| 阶段性发布天数 | 使用者百分比 |
| --- | --- |
| 1 | 1% |
| 2 | 2% |
| 3 | 5% |
| 4 | 10% |
| 5 | 20% |
| 6 | 50% |
| 7 | 100% |

分阶段发布版本上架后，用户在客户端的体验如下：

- 百分比覆盖范围内、已开启自动更新应用的用户的应用会被自动更新。
- 所有用户都可以在应用市场主动搜索并下载分阶段发布版本。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/x8Xd0gJvSSCsXL_U9LnJzg/zh-cn_image_0000002718929680.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2B538DC7B1E3EC6A5E507F9C9E2D9DD8EC2D1A82B614E68D59C4C5A5022AED2)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/r9gs9yXTQ8evASUDQhJBKA/zh-cn_image_0000002748609587.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=A9070FF9A10A14B38653C02F0820BF2D868B5C8E04A1C0C3B1B01A7D5A38549B)

#### 前提条件

- 分阶段发布的应用必须存在全网在架的版本。
- 分阶段发布（7天内自动更新）仅支持如下设备类型：
  - 手机
  - 平板
  - PC/2in1
  - 智慧屏
  - 运动手表
  - 智能手表

#### 提交分阶段发布申请

1. 登录HarmonyOS 开发者中心，点击“应用管理”。
2. 在应用列表选择待升级应用或者元服务，进入应用详情页面。
3. 选择应用上架 > 版本信息”，在页面右上角点击“升级”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/f5vfV4NnTS2yPhAE2hrWQA/zh-cn_image_0000002735436040.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0A35DABA562F51A36B958C3C793F6D3350252827199DB84D6BCE63F23E8E1BA)
4. 左侧导航栏新增“新版本-准备提交”页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/cGWxyxcAQDWHkaxss6yFDw/zh-cn_image_0000002764955707.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=D830F90880ACC4F2BAED042AAAA98D5729FF8C519DFB86FE33DCE269D9B43AE0)
5. 如需修改应用信息，点击左侧导航栏“应用信息”或者右侧“应用信息”进行编辑，完成后点击“下一步”，将再次跳转至“新版本-准备提交”页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/dLXeUSrsRc-iLQCKMkG1_g/zh-cn_image_0000002765126107.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=D638D8CDE7B3B9AC131282088BAD777980BE65C5FA85285ECBB93C8340CBDBAB)
6. 在“软件版本”区域点击“去选择”，在弹出的窗口中上传或者选取软件包。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/phWBI2jESDabylWrx2Osug/zh-cn_image_0000002765118677.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=150EB3A2F1E739A976480A7FC59030EAFBB0750C8564ED69B73F52D42755EF10)
  - 如需更新软件包，您可以点击“上传新版本”，上传本地软件包。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/pmDklTMhROWhhRzkXrdiNw/zh-cn_image_0000002768020189.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C50A141AF933D4B10C7C65FFD536EE5D5FF58B8A8890733A91137A99077428C)
  - 若无需更新软件包，您可以直接在软件包列表中选择，点击“选取”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/Mf3YJlauR6mGECZ7Bg_jcg/zh-cn_image_0000002738541098.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=404555B54C9C1C25D0DC8CA41D93B26C08EF6F523F3C050388907D9C85B0A219)
7. 在“发布类型”区域下设置相关参数。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/iKU0LndET_K-i7-jA7D7QQ/zh-cn_image_0000002765119769.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=8FD36748B5509F4552205430EC3B4695609178D2928A39FC263EECE75776E1C2)
  | 参数 | 说明 |
  | --- | --- |
  | 发布类型 | 选择“分阶段发布（7天内自动更新）”。 |
  | 分阶段发布说明 | 填写您本次分阶段发布的备注信息，如发布特性等，要求1-500字符。 此说明不对用户或华为审核人员展示，仅展示在版本信息页面，供您自己参考。 |
8. 完善其他相关信息后，点击“提交审核”，确认版本号无误后点击“确认”。提交成功后，应用版本状态更新为“正在审核”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/hVve8DOGRrOWejEtIkHiTQ/zh-cn_image_0000002764959955.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=BBF10A82B597C2FFC52F6D37D80732BA02AACCAE99A8CC0D93303CEDA149AE2B)

#### 设置上架时间

您可以选择让应用审核通过后立即上架，也可以指定一个特定时间上架。

1. 登录HarmonyOS 开发者中心，点击“应用管理”。
2. 选择要发布的应用。
3. 左侧导航选择“应用上架 > 版本信息”下待发布的版本。
4. 进入“上架”区域，设置上架时间。
  指定时间：选择时为您的本地时间，设置完成后，系统将自动转换成UTC标准时间，并显示在时间框后。
  如果后续需要在指定时间前上架，可以[手动发布待上架应用](#section0726113812279)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/X9GpKGxsQ66OLkNZTqMPjA/zh-cn_image_0000002719089590.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=1EED11A30D68A184C1687808035EA3EA7E5D33E2F977C0B9237B031E9A445C54)

#### 手动发布待上架应用

如果您之前设置指定时间上架，审核通过后，您又想在设定时间之前上架，则可以手动发布上架。

1. 登录HarmonyOS 开发者中心，点击“应用管理”。
2. 选择要发布的应用。
3. 左侧导航选择“应用上架 > 版本信息”下待发布的版本。
4. 点击右上角的“手动发布”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/vt1_6LD6TNKrkSrL3v9NQA/zh-cn_image_0000002764960247.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=1DA8842604354387939C49F0D2C03D98E55DCC5F49F5B1E8781711C7B6C8224F)
5. 点击“确认”。
  手动发布一般在几分钟内生效。

#### 分阶段发布（7天内自动更新）申请审核通过

分阶段发布（7天内自动更新）审核通过并上架生效后：

- 原有的在架版本会立即下架。
- 左侧导航栏的“版本信息”变更为“已上架”状态。
- “版本信息”页面右上角显示“向所有用户发布”、“暂停分阶段发布”、“下架分阶段发布版本”和“升级”按钮。
- “版本信息”页面的“发布类型”区域显示“分阶段发布中”状态。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/klwM_VbFSw-Ab25W4Jk_6Q/zh-cn_image_0000002735281688.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D5E549D5D83F0B5EDC735FEED381D4619AA41E1CA81A4F3BC352BBB9FBD7A40)

#### 分阶段发布（7天内自动更新）自动更新

分阶段发布中，该应用会在7天的时间内每24小时按一定比例（1%、2%、5%、10%、20%、50%、100%）向已在应用市场开启自动更新应用的用户发布更新的版本。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/QmBGBtQgTlSOE2GuuDNYog/zh-cn_image_0000002748609581.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=D4423244EAC359289513DE3CD0702911D3D57F86E5DF379BFF935F251DE4958B)

#### 分阶段发布（7天内自动更新）加速更新

当您觉得分阶段发布速度较慢，您可以使用加速更新的功能。若分阶段发布为暂停状态，则不支持加速更新。

1. 分阶段发布审核通过后，在版本信息页面发布类型处可以看到“加速更新”按钮。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/3pTBpT4PQoOqh38QSNBUnA/zh-cn_image_0000002735281710.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=85C951BC75096C45C4144FAF5DB1F814EC642B1C47693D9C49A5C3A3545F2035)
2. 点击“加速更新”，弹出确认提示框。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/y8E_oax0QzqgZFE9Sg0BYQ/zh-cn_image_0000002719089580.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E48EA8C60922E608B4EE4B47E1DC3FCCD010D64E245A3B4785F1522158FEA6B)
3. 点击“确认”，分阶段发布进度由1%直接跳到2%。同时，分阶段发布历史记录增加一条记录。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/l5EAx8mUQvCA8NyffyVOPA/zh-cn_image_0000002748609583.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=64DD28852F819342E3A5F70DBF06EB714044343CD62F9A9ECAE52D0EDAB232C8)
4. 若加速更新到100%，“加速更新”按钮置灰。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/Id8swi5yTl2iGouV9SIjkg/zh-cn_image_0000002748529503.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=8CB4A3D312E7DB16A5EE42DCAE253CDA63E7F9030E365AFDD809993D1CE266B7)

#### 向所有用户发布

在分阶段发布生效期间，您可以执行如下操作向所有用户发布，即将分阶段版本转为全网版本：

1. 在“版本信息”页面右上角，点击“向所有用户发布”。
2. 认真阅读弹出的提示框内容后，点击“确认”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/w_dQUFcqTD6Xxj6Ox_-nFg/zh-cn_image_0000002765121125.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=05B515FDC91B6ACBEADC7A1BA307309C8EAFD4378BEE8E71293CC7EAC1334523)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/wlySoa24Q76BOXevA-iabg/zh-cn_image_0000002764961261.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=A3D94256E6D9F8C991392D86BA321C5101D3788A0D58EEB8441CDD092D553161)

- 向所有用户发布的申请无需人工审核。
- 向所有用户发布后，应用市场会立即向所有开启自动更新应用的用户自动更新新版本。

#### 暂停分阶段发布

在分阶段发布生效期间，您可以执行如下操作暂停分阶段发布：

1. 在“版本信息”页面右上角，点击“暂停分阶段发布”。
2. 认真阅读弹出的提示框内容后，点击“确认”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/rvrGXNC-Ql-Zrpc62woC4g/zh-cn_image_0000002765121523.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=66BACAC8A0D773B23B9516002D500886EF977C1744E9AE29E8E1DB5119BC81B1)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/EXDzkMxETmiMbuTxnAI6Bg/zh-cn_image_0000002735442114.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D9AAB0AFDB9CAD474F702597BBD50C8B1A0DFDFD1BA6006D789B4281505C7EA)

- 暂停分阶段发布的申请无需人工审核。
- 暂停分阶段发布后，系统不再扩大发布比例。已命中用户待更新列表中缓存的分阶段任务（因网络条件未达自动更新要求），仍将在闲时完成更新。
- 最多累计暂停分阶段发布30天，第31天会自动恢复分阶段发布。

#### 恢复分阶段发布

暂停分阶段发布后，您可以执行如下操作恢复分阶段发布：

1. 在“版本信息”页面右上角，点击“恢复分阶段发布”。
2. 在弹出的对话框中修改参数后，点击“确认”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/qnjJnEWXRduIjFsnhRpAZQ/zh-cn_image_0000002735282248.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=D369B42CBB51A120459502C4D37C863A78D27075B14F1607000B59BB3ED44F71)

| 恢复分阶段发布参数 | 说明 |
| --- | --- |
| 分阶段发布说明 | 填写您本次分阶段发布的备注信息，如发布特性等，要求1-500字符。 此说明不对用户或华为审核人员展示，仅展示在版本信息页面，供您自己参考。 |

- 恢复分阶段发布的申请无需人工审核。
- 恢复分阶段发布后，应用市场会向百分比覆盖范围内开启自动更新应用的用户自动更新版本。

#### 升级分阶段发布版本

分阶段发布中，您可以点击右上角的“升级”，发布一个新的分阶段版本或全网版本。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/zS61DOYiRUWEjuaq4bFeVg/zh-cn_image_0000002764961781.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=1441B5EE3B27A7F4586DE05BC83D5B0BD213F388C947C024E0426A0E919B3087)

#### 下架分阶段发布版本

在分阶段发布生效期间，您可以执行如下操作申请版本下架：

1. 在“版本信息”页面右上角 点击“申请下架”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/IGEJdgMXSDKfhsaPLX8YzA/zh-cn_image_0000002764961989.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=DBE245573414479912C82551DB606B009241FAE68E6A1FEAEAC46C8E8EF00610)
2. 认真阅读弹出的提示框内容后，填写下架原因，点击“确认”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/_8ZlGxybTIegFaku-N_Pog/zh-cn_image_0000002718929666.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5ABA9DC50465BD2A9F3D43D974E855BF971606E634D7F37A2F5A7250863EEE4)

- 申请下架的申请需人工审核。
- 下架后，任何用户均无法在华为应用市场搜索到该应用。

#### 查看分阶段发布历史操作记录

您可以在“发布类型”区域下查看“分阶段发布历史记录”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/6I7nlCvnQM6GD7PBO8Fbkg/zh-cn_image_0000002719089596.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B2B54311FDA7B5D7207BEBEE4987C1AC517DA1D54950E90B175BCAAFD9C103C)

#### 回退分阶段发布版本

分阶段发布过程中的版本暂不支持回退功能。

若您在发布过程中遇到版本问题，建议采取以下两种方式处理：

- 下架后重新上架：申请将当前问题版本下架，随后提交并上架一个新版本。
- 发布新分阶段版本：直接点击“升级”，发布一个新的分阶段版本。提交新版本后，您可以申请审核加急以加快发布流程。

从用户体验的角度出发，版本回退无法修复已受影响用户的实际问题，反而可能导致用户本地安装版本与线上版本不一致，引发舆情或误解。因此，我们建议您聚焦于发布新版本，确保所有用户能够升级至最新稳定版，从而从根本上解决问题。
