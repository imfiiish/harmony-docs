---
title: "自定义比例分阶段发布（7天内自动更新）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-maintain-customphasedrelease-7day-0000002665165831
fileName: agc-help-maintain-customphasedrelease-7day-0000002665165831
lang: cn
section: "上架分发与运营 > 上架 > 维护应用"
updated: "2026-10-09 13:45:43"
---
# 自定义比例分阶段发布（7天内自动更新）

**相对旧版分阶段发布，分阶段发布（7天内自动更新）具备以下全新能力：**

- 具备7天内按固定百分比覆盖用户的自动更新能力，百分比覆盖进程支持提速直至全网发布。
- 发布过程中所有用户主动下载均为新版本，旧版本用户也可以通过应用市场搜索下载新版本。
- 可实现指定用户的版本更新：先暂停分阶段发布，然后把AppGallery详情页链接通过应用内弹窗发给指定用户，引导用户更新到最新版本。
- 支持通过Publishing API进行分阶段发布的设置（仅支持默认分阶段比例，不支持自定义比例设置），详见更新分阶段发布。
- 您可以选择让应用审核通过后立即上架，也可以指定一个特定时间上架（和全网发布指定时间上架一致）。

**注意**：在新分阶段发布版本上架成功后，即覆盖了全网在架包，应用内检查更新的接口需要做适配调整。

- 被百分比覆盖的用户，仍然可以使用AppGallery Kit的检查更新接口在应用内弹框引导更新，不受影响。

- 未被百分比覆盖的低版本用户，无法通过AppGallery Kit检查全网在架包的更新，但您可以在应用内弹框，引导这些用户升级到新的分阶段版本，具体操作请参见应用市场详情页展示。

在当前上架版本为全网发布时，您可以采用分阶段发布（7天内自动更新）的方式进行应用升级。采用此方式发布，您可以按照1%、2%、5%、10%、20%、50%、100%的比例向已在应用市场开启自动更新应用的用户发布更新的版本；或者自定义分发比例，第1天必须大于0，第7天必须100%，参数必须单调递增。通过阶段性的版本更新，您可以快速获取用户对新版本的反馈意见，降低该版本出现问题的风险。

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
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/pJTdfGAQTBOm9yCp5_shwA/zh-cn_image_0000002719089432.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=328DEF251294AE54ACFD19C9537B93692B95A8792F5717E666E4895FF9CE582A)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/sTRr7SmSSxS5eawMC8hPxQ/zh-cn_image_0000002718929510.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B64802836FA3610257ECDB58C622730A740B832C247A4A74873C79628B94918)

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

1. 登录HarmonyOS 开发者中心，左上角点击“应用管理”。
2. 在左上角选择待升级应用或者元服务，进入应用详情页面。
3. 选择应用上架 > 版本信息”，在页面右上角点击“升级”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/_RtqKZ1MS_KO445Pw5QpXA/zh-cn_image_0000002767899627.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=45D244EF014FCC3DB70BE3D5ACB980926F2670791F4E7744E0B018B122BBECB0)
4. 左侧导航栏新增“新版本-准备提交”页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/WOIgmGXAQnGlLWLuOTpIxQ/zh-cn_image_0000002768019473.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE8EB655E2FBA6A6D6D6405B080A3CBF902AD872B66541DE354AAA6DC1D27A40)
5. 如需修改应用信息，点击左侧导航栏“应用信息”或者右侧“应用信息”进行编辑，完成后点击“下一步”，将再次跳转至“新版本-准备提交”页面。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/l_aY_hxSTAq0UwvILSfKcg/zh-cn_image_0000002738540116.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDEB25AD689F86C60F800893D1227470A02F28B5D5F796816FFD23E222D23ADF)
6. 在“软件版本”区域点击“去选择”，在弹出的窗口中上传或者选取软件包。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/lAjOFWaHRRKfGq31nRezCw/zh-cn_image_0000002738380250.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=946A783C635BDA9F85D0AE680D3ABAEA5FB344CB93348F25A88C840C4A617CD8)
  - 如需更新软件包，您可以点击“上传”，上传本地软件包。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/T_76u2pfR1ObX5XPzZKSzA/zh-cn_image_0000002738380900.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=909E7B0700959E0FD09F8E98C82D4D6B9AFDF5321CC11DD28C88B897221D3240)
  - 若无需更新软件包，您可以直接在软件包列表中选择，点击“选取”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/JKHbn5j2Qfi_DGCvbQ1Jbw/zh-cn_image_0000002738541248.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB3A36FA27F7146416EAC166921C7E90459FE286CD3F3EF0D7B776580BDD6885)
7. 在“发布类型”区域下设置相关参数。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/rYe3yIQnQfahtuIRkrj_iQ/zh-cn_image_0000002735641566.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=0936C8D78AD477149BB1316AF5FE896F02C56349CB3FEA6A1C740D00B1D13A34)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/pslrDIt-RASsEp9-dx7srA/zh-cn_image_0000002735481990.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=F103C7D6EC5C98D586C4574E743E586E032E985A32F8EE02A19C72471656DF0B)
  | 参数 | 说明 |
  | --- | --- |
  | 发布类型 | 选择“分阶段发布（7天内自动更新）”。 |
  | 分阶段发布比例 | 填写7天中对应用市场用户发布的比例，默认为1%、2%、5%、10%、20%、50%、100%。 可以修改为自定义比例，第1天必须大于0，第7天必须100%，参数必须单调递增。 |
  | 分阶段发布说明 | 填写您本次分阶段发布的备注信息，如发布特性等，要求1-500字符。 此说明不对用户或华为审核人员展示，仅展示在版本信息页面，供您自己参考。 |
8. 完善其他相关信息后，点击“提交审核”，确认版本号无误后点击“确认”。提交成功后，应用版本状态更新为“正在审核”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/29AaBQOoQUSus6svq_G_tQ/zh-cn_image_0000002767899651.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=541CC83717B0EC92202CE59E35AD272A96A5EC4497E3057B05255D4E971DAFE7)

#### 设置上架时间

您可以选择让应用审核通过后立即上架，也可以指定一个特定时间上架。

1. 登录HarmonyOS 开发者中心，左上角点击“应用管理”。
2. 左上角选择要发布的应用。
3. 左侧导航选择“应用上架 > 版本信息”下待发布的版本。
4. 进入“上架”区域，设置上架时间。
  指定时间：选择时为您的本地时间，设置完成后，系统将自动转换成UTC标准时间，并显示在时间框后。
  如果后续需要在指定时间前上架，可以[手动发布待上架应用](#section0726113812279)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/TKO7eFkdTaKyDPw0_LajHQ/zh-cn_image_0000002718929516.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=91F301513C677812C75CD58F320CEBC311A7A22B57570087771013C095B2A1AD)

#### 手动发布待上架应用

如果您之前设置指定时间上架，审核通过后，您又想在设定时间之前上架，则可以手动发布上架。

1. 登录HarmonyOS 开发者中心，左上角点击“应用管理”。
2. 左上角选择要发布的应用。
3. 左侧导航选择“应用上架 > 版本信息”下待发布的版本。
4. 点击右上角的“手动发布”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/rKA30uwgQkGGLxIqBsD4EQ/zh-cn_image_0000002733250048.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=6BF60AE896387C1DBFF980654FDF4912EB14DDEF0D83131D8A3A0786F3621AB1)
5. 点击“确认”。
  手动发布一般在几分钟内生效。

#### 分阶段发布（7天内自动更新）申请审核通过

分阶段发布（7天内自动更新）审核通过并上架生效后：

- 原有的在架版本会立即下架。
- 左侧导航栏的“版本信息”变更为“已上架”状态。
- “版本信息”页面右上角显示“向所有用户发布”、“暂停分阶段发布”、“下架分阶段发布版本”和“升级”按钮。
- “版本信息”页面的“发布类型”区域显示“分阶段发布中”状态。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/89eKDY_-TB6H-YoQ_KAV3w/zh-cn_image_0000002768019517.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=33372542A6ECBE098559D87D236B4489E25C08A448EF3A08887E860FF1F3026A)

#### 分阶段发布（7天内自动更新）自动更新

分阶段发布中，该应用会在7天的时间内每24小时按一定比例（默认为1%、2%、5%、10%、20%、50%、100%）向已在应用市场开启自动更新应用的用户发布更新的版本。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/zqk790LdTg2VaiTGyX9Img/zh-cn_image_0000002718929506.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1E6400BAFB589D6CD985317587466B0406ACCFC44A7C2C34131D28107A9E20D)

#### 分阶段发布（7天内自动更新）加速更新

当您觉得分阶段发布速度较慢，您可以使用加速更新的功能。若分阶段发布为暂停状态，则不支持加速更新。

1. 分阶段发布审核通过后，在版本信息页面发布类型处可以看到“加速更新”按钮。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/bJbqpwlcTbGoPgBc-AvUow/zh-cn_image_0000002733251042.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=C69C97B78EB0D7BCE387EF3681C7222E498832A4864B689BC5EFAA529BCF4E0B)
2. 点击“加速更新”，弹出确认提示框。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/hbReLOeZS4aeFqhBelAXqw/zh-cn_image_0000002748529345.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3B1ADD1A07D9B298677397500777B9A523416967117F137E7B27F1DB7A75CB5)
3. 点击“确认”，分阶段发布进度由1%直接跳到2%。同时，分阶段发布历史记录增加一条记录。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/o09DWrm1RVqp5ZVA8cfwGQ/zh-cn_image_0000002775076115.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=1DFE0959AD2D75146B88E4D0515F2F6E1B742E503D81691B27419565A37AF7EA)
4. 若加速更新到100%，“加速更新”按钮置灰。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/l1llAFWvQOCEp3sOokvqWQ/zh-cn_image_0000002748529333.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=24C0974EE9DFFAD84CEFB0995E19D940B1F29933086FC14049E10FD2CCEBED82)

#### 向所有用户发布

在分阶段发布生效期间，您可以执行如下操作向所有用户发布，即将分阶段版本转为全网版本：

1. 在“版本信息”页面右上角，点击“向所有用户发布”。
2. 认真阅读弹出的提示框内容后，点击“确认”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/3ULqhkDVS8KQh3XaXKTTzQ/zh-cn_image_0000002762811403.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE954A10CC4ADC6999FC3C49EF3EBE967127A63EF401DB730FB3F9790C6365DC)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/EqzR5OsUQHGGIsmc074oYQ/zh-cn_image_0000002762971443.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=457423607808F5A956044E2544AB8813D25602A650F7FD5DE660C493ADE56285)

- 向所有用户发布的申请无需人工审核。
- 向所有用户发布后，应用市场会立即向所有开启自动更新应用的用户自动更新新版本。

#### 暂停分阶段发布

在分阶段发布生效期间，您可以执行如下操作暂停分阶段发布：

1. 在“版本信息”页面右上角，点击“暂停分阶段发布”。
2. 认真阅读弹出的提示框内容后，点击“确认”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/HWxDukuxQZKE1uBuq0LmaQ/zh-cn_image_0000002738540160.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=654658DD865261458BB6952C4F1B680335C0E9D5E25FF2F57EF1FCE4B781F7C7)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/ct6aUdvwQHKrNoD0LqeC1A/zh-cn_image_0000002762971645.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A05E9F4FB1B3A457A94E3184CBB07CE665F84A5B35EB84C992C1453DF4A0D80)

- 暂停分阶段发布的申请无需人工审核。
- 暂停分阶段发布后，系统不再扩大发布比例。已命中用户待更新列表中缓存的分阶段任务（因网络条件未达自动更新要求），仍将在闲时完成更新。
- 最多累计暂停分阶段发布30天，第31天会自动恢复分阶段发布。

#### 恢复分阶段发布

暂停分阶段发布后，您可以执行如下操作恢复分阶段发布：

1. 在“版本信息”页面右上角，点击“恢复分阶段发布”。
2. 在弹出的对话框中修改参数后，点击“确认”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/qr-kGbzkRguqn-2M7pH5Kg/zh-cn_image_0000002762817165.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D2E897B9D8DE7F624200D05AC805538C9C5DD20C2D254ADAF0EA1985880F339)

| 恢复分阶段发布参数 | 说明 |
| --- | --- |
| 分阶段发布说明 | 填写您本次分阶段发布的备注信息，如发布特性等，要求1-500字符。 此说明不对用户或华为审核人员展示，仅展示在版本信息页面，供您自己参考。 |

- 恢复分阶段发布的申请无需人工审核。
- 恢复分阶段发布后，应用市场会向百分比覆盖范围内开启自动更新应用的用户自动更新版本。

#### 设置进度

分阶段发布后，您可以执行如下操作修改分阶段的分发比例：

1. 在“版本信息”页面右上角，点击“设置进度”。
2. 在弹出的对话框中修改参数后，点击“确认”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/P4jXoDdXS1StuMJz6gDQJw/zh-cn_image_0000002762975389.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=B8DFF3F3D31EC57AD3AF91071A2C39D00ECA7C4E38B7EC437CF27DB454010975)

| 设置进度参数 | 说明 |
| --- | --- |
| 分阶段发布比例 | 填写7天中对应用市场用户发布的比例，默认为1%、2%、5%、10%、20%、50%、100%。 可以修改为自定义比例，第1天必须大于0，第7天必须100%，参数必须单调递增。 不能修改已到时间的天份的比例，当前为第N天，只能修改第N+1到第6天的比例。 |

- 设置进度的申请无需人工审核。
- 设置进度后，应用市场会向百分比覆盖范围内开启自动更新应用的用户自动更新版本。

#### 升级分阶段发布版本

分阶段发布中，您可以点击右上角的“升级”，发布一个新的分阶段版本或全网版本。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/J0RifpU5TFOmeRp7jlgmWg/zh-cn_image_0000002762815207.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=3AB87C5648D07CCD0B204D98C8779B4DE5EA12E52243F86CB5DEC117EF8CDE18)

#### 下架分阶段发布版本

在分阶段发布生效期间，您可以执行如下操作申请版本下架：

1. 在“版本信息”页面右上角 点击“申请下架”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/yCNZXoZuTAOov-TWetfr-A/zh-cn_image_0000002733415518.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=74FAFDD6D88DA48860E055758E9E4632F09A72E0E4FC9C86FC0D5FABA5E8459D)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/-PoUX48fTEiiODOnjW6OlQ/zh-cn_image_0000002762974515.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=6996786AFEF94DBA70C02D46614BCE12EDBD220BAC0438FA9A304C1D1263BCC4)
2. 认真阅读弹出的提示框内容后，填写下架原因，点击“确认”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/2_MwDocLTZaeSgBc_Hl7ig/zh-cn_image_0000002748609417.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=065E7F56EDAD9931CA68364C248CC6FBB023030CD45A0DB1D054D407D635F18D)

- 申请下架的申请需人工审核。
- 下架后，任何用户均无法在华为应用市场搜索到该应用。

#### 查看分阶段发布历史操作记录

您可以在“发布类型”区域下查看“分阶段发布历史记录”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/MvZFhbOTSHKmjYnErUxB6g/zh-cn_image_0000002748529337.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4054D3D3EE8CE7FFBB946A24B33C72A228A293018D72B710FECE88DC1CB2256)

#### 回退分阶段发布版本

分阶段发布过程中的版本暂不支持回退功能。

若您在发布过程中遇到版本问题，建议采取以下两种方式处理：

- 下架后重新上架：申请将当前问题版本下架，随后提交并上架一个新版本。
- 发布新分阶段版本：直接点击“升级”，发布一个新的分阶段版本。提交新版本后，您可以申请审核加急以加快发布流程。

从用户体验的角度出发，版本回退无法修复已受影响用户的实际问题，反而可能导致用户本地安装版本与线上版本不一致，引发舆情或误解。因此，我们建议您聚焦于发布新版本，确保所有用户能够升级至最新稳定版，从而从根本上解决问题。
