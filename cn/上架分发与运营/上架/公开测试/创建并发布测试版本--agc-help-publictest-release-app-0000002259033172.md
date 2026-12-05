---
title: "创建并发布测试版本"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-publictest-release-app-0000002259033172
fileName: agc-help-publictest-release-app-0000002259033172
lang: cn
section: "上架分发与运营 > 上架 > 公开测试"
updated: "2026-10-09 13:45:21"
---
# 创建并发布测试版本

#### 版本号规范

- 测试版本的VersionCode必须高于发布过的全网版本的VersionCode。
- 测试版本的VersionCode不能低于发布过的测试版本的VersionCode。
- 如已安装的测试版本的VersionCode和正式版本的VersionCode相同，则当测试版本转为正式发布后，会自动更新到正式版本。
- 正式版本上架后，同版本名称（VersionName）同版本号（VersionCode）的公开测试版本会自动下架。
- 正式版本上架后，更低版本号（VersionCode）的公开测试版本会自动下架。
- 如正式版本的VersionCode高于已安装的测试版本的VersionCode，支持自动更新到正式版本。

#### 发布测试版本

首先，您需创建并发布测试版本。最多支持1个公开测试版本在架。

1. 登录HarmonyOS 开发者中心，选择“应用管理”。
2. 在左上角切换要操作的应用。
3. 在左侧导航栏选择“分发 > 应用测试/元服务测试 > 测试版本列表”，进入“测试版本列表”页面，点击右上角“创建测试版本”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/9C-KBRWrSguHnng_qfX8Fg/zh-cn_image_0000002733626028.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=74688F5DF65C909CAF3E08176CDDEA48B54037576742913E3226A38AEAD34F84)

1. 在弹出的“创建测试版本”窗口，选择“公开测试”，填写“版本描述”，点击“确定”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/gAAlvTjURyCshbhbVyU-Bw/zh-cn_image_0000002719089724.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=D61E1EB6F878E146AE62408CC022B91A2B9531E62D6080AC3AF088566999A9E7)
  | 参数 | 说明 |
  | --- | --- |
  | 版本描述 | 自定义测试版本描述，以便于您区分不同的测试版本，不会向用户展示。不超过30个字符。 |

1. 系统自动进入版本信息配置页面，您可以开始配置版本基础信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/eY_9B41MRT2Y6P9y5c4AHg/zh-cn_image_0000002718929796.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=3102017803B71AEFBA63795C3013306784B522372F0F085DE1C9DC73DF96F32C)
  | 参数 | 说明 |
  | --- | --- |
  | 测试阶段 | 创建版本时选择，不可修改。 |
  | 测试时间 | 公开测试版本的开始时间和结束时间，只有当前时间到达开始时间时，测试用户才能下载公开测试版本。测试时间到期后，测试用户将无法下载公开测试版本。 公开测试的测试时间当前最大有效期为30天。 |
  | 支持设备 | 默认勾选创建应用时选择的设备类型，支持在此处增加设备类型。 选择“手机”时，即便包里未声明平板，测试版本也会默认以兼容的方式分发到HarmonyOS NEXT平板。 |

1. 配置发布国家或地区。
  在“发布国家或地区”栏，勾选应用需要发布的国家或地区。**当前公开测试版本仅支持分发中国大陆地区。**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/VafQkqbhS8a-P89MfwiL2A/zh-cn_image_0000002719089732.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=83A0F3B0F831B4AB0F00C4FDC08B921A4557FBA224788C824ACD2A70E4021F01)
2. 配置软件版本。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/5bkGuroFTGip23klennh5g/zh-cn_image_0000002748529633.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=A1B29C09DFB9826511A0607DEBFEE8A714C2E776FCF2BC601E8149229B1AEC1D)
  | 参数 | 说明 |
  | --- | --- |
  | 发布版本 | 点击“版本选取”，选择您之前在“软件包管理”菜单上传的软件包，点击“选取”。一个测试版本只允许选取一个软件包。具体操作可参考[选择待发布软件包](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-app-choose-pkg-0000002278981434)。 |
  | 版本描述 | 创建测试版本时自定义的版本描述，支持修改。不超过30个字符。 |

1. 配置可本地化基础信息。
  此处默认继承全网版本的信息或最近一个测试版本填写的信息。如需调整，请在当前测试版本提交前重新审视并修改，此处可本地化基础信息的修改不影响全网版本的应用信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/oFWFcC7LREOQPjkRAqdBNQ/zh-cn_image_0000002719089716.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=885F5CC7D63431260099C35957E9164F4BE450C469E976F577882F9F59569C40)
  | 参数 | 说明 |
  | --- | --- |
  | 语言 | 默认显示创建应用时设置的默认语言。如需为当前应用添加其他语言，点击“管理语言列表”，在“语言选择”弹窗中勾选语言，点击“确认”。 |
  | 应用名称 | 创建应用时填写的名称，支持更改。 |
  | 应用介绍 | 简单描述该应用的功能、产品定位等，不超过8000字符。 |
  | 应用一句话简介（小编推荐） | 简单介绍该应用，应突出应用的主要特色，以帮助提升应用下载率。中文限制17个字以内，其他语言限制80个字以内。 说明： 若软件包使用场景为“仅测试”，则一句话简介为非必填。若软件包使用场景为“测试和正式上架”，则一句话简介为必填。 |
  | 测试说明 | 介绍此测试版本的功能和特性，不超过1000字符。 可在此预留您的联系方式，用于收集用户测试过程中发现的相关问题。 |
  | 新版本特性 | 描述新版本的特性，500字以内。 新版本特性将在华为应用市场客户端更新页中展示，认真填写可增加应用的下载量 。 |
  | 应用图标 | 上传应用图标，各设备类型的图标规范请参见[素材规范](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-app-visual-asset-spec-0000002277607976)。 |
  | 应用截图和视频 | 上传应用详情页展示的素材，具体素材规范请参见[素材规范](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-app-visual-asset-spec-0000002277607976)。 说明： 元服务不展示此选项。 若软件包使用场景为“仅测试”，则本选项为非必填。若软件包使用场景为“测试和正式上架”，则本选项为必填。 |

1. 配置应用内资费。
  选择应用内资费类型，即用户在使用应用过程中的付费类型，如因使用道具、开通会员等进行的付费。支持多选。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/jImCSATQT4uKHUcWlQNklA/zh-cn_image_0000002748609703.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=52B244C6B14C888F70E6F98EB2A70A052CB6D811BF52BB8AD6C413AC05290776)
  公开测试暂不支持付费下载应用。
2. 设置内容分级。
  点击“设置”，按实际情况填写调查问卷，填写完成将获取当前应用的年龄分级结果。具体操作可参考[配置内容分级](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-app-rating-0000002313511005)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/HU38JRdDQCC1EOXdztMUBg/zh-cn_image_0000002748609709.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=D49917681493F3EA85AEAEAFD71745D39E8BEF67B68EF2D468956343BEEC7B41)
3. 配置隐私声明。
  HarmonyOS应用支持选择自定义隐私政策或者使用隐私声明托管服务生成隐私声明，元服务仅支持使用隐私声明托管服务生成隐私声明。
  - 自定义隐私政策
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/RBTNrXslReSmT0U07TvbVw/zh-cn_image_0000002719089734.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=E40B57F1935118E893FBEC93AE5FF28D2291B64DF41FC82B6CC95A4D137ABD69)
    - 隐私政策网址：该网站将供用户访问，从而了解服务是如何处理敏感的用户数据和设备数据。
    - 隐私权利：提供用户实施其权利的相关网站，例如：删除、修改、导出个人数据的入口。
  - 使用隐私声明托管服务生成隐私声明
    使用隐私声明托管服务，可基于HarmonyOS 开发者中心提供的标准化模板生成隐私政策和用户协议。请先点击“协议服务”前往对应菜单生成隐私政策或者用户协议，具体操作可参见[管理隐私声明](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-privacy-policy-overview-0000002316881805)。隐私政策或者用户协议生成后，您才可在“隐私政策”或者“用户协议”下拉框中选择到。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/aiBCFpdVTj-uQrKT6Oqe1Q/zh-cn_image_0000002718929806.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=D1292DB2F618A119D628CECC4F2155453F79DC552591B9E1C72829CEB25915A5)

1. 录入隐私标签信息。
  只有支持手机、PC/2in1或平板的HarmonyOS应用才需配置隐私标签信息录入。
  您可以根据应用是否收集用户的信息数据选择是否在华为应用市场的应用详情页展示隐私标签，告知用户您的应用如何使用个人数据。具体操作可参考[配置隐私标签信息](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-app-privacy-tag-0000002316420993)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/VbMrgCUVQGSR5JD1DQUtYA/zh-cn_image_0000002718929802.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=34E16771D7F36778E4A41B7F0684205C75EEB084B4FF3B0C56BAA922CE04B778)
2. 配置AI功能声明。
  按照法律法规要求，应用程序在上架或者上线审核时，应用程序服务提供者应说明是否提供人工智能生成合成服务。详细内容参见
  人工智能生成合成内容标识常见问题
  。
  - 如果软件包中不包含人工智能生成合成内容，“AI生成合成服务”选择“不涉及”，配置结束。
  - 如果软件包中包含人工智能生成合成内容，“AI生成合成服务”选择“涉及”，继续配置，选择涉及的AI生成合成服务类型并前往“版权信息>授权书及其他材料”上传AI生成标识材料和相关资质文件，具体要求请参见配置版权信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/d3axqng2SyOx6B1UQmIc0g/zh-cn_image_0000002748529637.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=54652E29FFB3A70BEF7475D58EE57465B4673792906127B1C5A22B1D048A4D9B)
3. 配置版权信息。
  在“版权信息”区域，上传发布所需的资质材料。具体操作可参考[配置版权信息](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-app-copyright-0000002278981450)。
  修改版权信息后，测试版本与全网版本的版权信息都会同步变更，请谨慎操作。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/Wi6F9HfGRR6e-kB2VBWLYg/zh-cn_image_0000002748609711.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=64FB3C2EF1EF8DD79E095A232D681758A5CE98A69A576557DB68CE32CA27C9E4)
4. 配置应用内商品。
  您可为应用/元服务添加数字商品，具体操作请参见[管理数字商品](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/digital-products-manage-0000001959074881)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/MnG-jU8nRRKrnqzFG3zBew/zh-cn_image_0000002748609691.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FFF43B418140629EA91C789E90A2A2001B94028DA68F776AB84629ED7BE94CA)
5. 配置备案信息。
  根据[《工业和信息化部关于开展移动互联网应用程序备案工作的通知》](https://www.miit.gov.cn/zwgk/zcwj/wjfb/tz/art/2023/art_920db564162e4312916a01bed6540ad8.html)要求，APP主办者应当依照[《中华人民共和国反电信网络诈骗法》](https://www.miit.gov.cn/jgsj/zfs/fl/art/2022/art_d30139b442a141f48f05775d8c0b3cee.html)第二十三条“设立移动互联网应用程序应当按照国家有关规定向电信主管部门办理许可或者备案手续”相关规定履行备案手续。未履行备案手续的，不得从事APP互联网信息服务。
  请您参考[APP核准（APP备案）指引](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/50130)，填写应用在工信部认证的备案信息。审核人员会对您填写的备案信息进行核验，核验通过后才允许上架，请如实填写。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/knZ1EAr7Se6NPgeeBBFylw/zh-cn_image_0000002748529623.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=FC4F958281D723F00D4B7CA449104C45C241150E241A59016DBF40CA6FD89FC0)
6. （可选）配置版号信息。
  如测试版本为游戏类HarmonyOS应用、且支持设备包含手机、PC/2in1或者平板，请按要求填写游戏版号信息。
  修改版号信息后，测试版本与全网版本的版号信息都会同步变更，请谨慎操作。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/2xR2yRGQT8GhYWMwOmjTxw/zh-cn_image_0000002748529625.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=07BFBE7B4E4F473F9B72E104AE222D459924FFD45F6B6BA52A48F1A2C6E20E49)
  - 版号信息：必填，您需要向相关单位申请游戏版号，版号不超过50字符。
  - 版号证明：必选，需上传“版号批文”或“版号授权书”，图片格式支持JPG、JPEG、PNG、PDF。默认展示三个图片上传框，您可点击虚线框内的“+”号继续添加。最多添加5张图片，每张图片不超过4MB。如您的版号资质图片超过了最大支持数量，建议您将图片进行拼接后再上传。若您上传了版号授权书，还需填写“授权书有效期”。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/6l8yUFYLRruvaBZ3iGG0QA/zh-cn_image_0000002748609695.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F92BAB4BE0DD4895F20DFD48E0C8AD499C0698EDAD40203FA8685E67AC2E378)
7. 填写应用审核信息。
  在“应用审核信息”栏，填写审核相关的信息。该部分信息仅会展示给审核人员查看。
  - 您可在“备注”栏填写对审核过程会有所帮助的、有关您服务的额外信息，包括在测试中需要的特别设置等。
  - 如审核过程涉及身份验证，还需提供测试账号供华为审核人员完成服务中登录、查看、购买等功能的审核。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/4OGVhswnQBGGZU0Bh7OtuA/zh-cn_image_0000002718929792.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3B13B30A0858BDBCB4F69D96165435CA866EB6096F637DEBCBD5B16BF79447D)
8. 配置联系方式。
  账号归属地为中国大陆地区的开发者，还需预留应用负责人的联系方式，以便于华为审核人员与您联系沟通。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/wL51wyJ_TwG1M21fYP8mDw/zh-cn_image_0000002748529621.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=0A4D193EB0C31050935AF8D1EB399237A51FC919B36D920E1BF06AC3CAF6DF48)
9. 配置测试发布。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/GHrsRX92S3-qWlBgCZDzIA/zh-cn_image_0000002775006291.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B83656F364B973B677F8EAF6072A7DD09140C8F835409FDD2B8C3127C072E8B)
  | 参数 | 说明 |
  | --- | --- |
  | 下载安装人数 | 自定义下载人数，上限1000万。 注意： 下载安装人数达到上限后，公开测试版本将不在"应用尝鲜"专区可见。 下载安装人数按华为账号去重统计。同一华为账号在多台设备上登录并下载同一测试应用，仅计为 1 个下载安装人数。 |
  | 发布方式 | 测试版本的发布方式，支持多选。 AppGallery客户端测试专区：测试版本将在AppGallery客户端测试专区（即“应用尝鲜”专区）面向全网所有用户展示。 生成分享链接：可通过分享链接下载安装测试版本。测试版本提交审核后，分享链接会显示在此处。 |

1. 点击页面右上角“提交”，将测试版本提交审核。提交成功后，可在“测试版本列表”页面查看版本审核状态。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/6R5iLHX5QfezQkOT8rKBwA/zh-cn_image_0000002772924665.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=A3335AE9F32A47532411DF4FE0D8AEB26C4255A802949F162063B893BB999FB4)
  版本状态共包含以下几种：
  - 正在审核：测试版本提交成功之后的状态。您可以撤销审核，撤销审核后，版本状态变为“准备提交”。
  - 等待生效：审核通过后，还没到测试时间，状态为“等待生效”，下方展示测试时间。您可以手动停止测试，停止测试后，状态变为“已失效”。
  - 正在测试：审核通过后，到达测试时间，状态为“正在测试”，下方展示测试时间。您可以主动停止测试，停止测试后，状态变为“已失效”。
  - 审核不通过：测试版本审核驳回后，状态为“审核不通过”，状态旁会显示审核不通过的原因。
  - 已失效：开发者手动停止测试、华为运营后台停止测试、或者到达测试截止时间时，状态会变为“已失效”，状态旁会显示已失效的原因。
  当创建了多个测试版本时，“测试版本列表”页面会将各测试版本按VersionName归类展示。
  - 未上传软件包的测试版本全部归类在“VersionName 未知”栏。
  - 上传软件包之后，HarmonyOS 开发者中心根据包VersionName将测试版本归类到对应的“VersionName”栏。例如，包VersionName为3.0.0的测试版本展示在“VersionName 3.0.0”栏。
  - 每个“VersionName”栏下展示各个测试版本的VersionCode。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/NfC0cBUcREebxG_Y0tJYuQ/zh-cn_image_0000002772764853.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=E95E5EA70CCB4D8D82B674A2212F182C1D700A4A385BE59D111063771411D491)
  已失效状态的测试版本可批量删除，勾选需要删除的公开测试版本后点击“批量删除”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/3kmVOGrfQ8C8nEeOF6Qwew/zh-cn_image_0000002743245722.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F46771855B4FCA46AB8C8F2AE965253CD0DB6744C9C320310FD8B0F9331C4F8)

#### （可选）修改测试时间

当测试版本的状态为“等待生效”或“正在测试”时，您还可修改测试时间，如提前启动测试，延长测试时间等。

1. 在左侧导航栏选择“应用测试/元服务测试 > 测试版本列表”，进入“测试版本列表”页面，点击需要修改测试时间的测试版本。
2. 在“基础信息”栏，点击“测试时间”后的“修改”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/DZAVT2zuRU2XCPugv5ZXBw/zh-cn_image_0000002775063403.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=69F122D3782E5E6E64C1E3801EC97E30E6FB33F91B8184305AC6659714E5A86A)

1. 在弹出的“修改测试时间”窗口，选择新的测试开始时间和测试结束时间，点击“保存”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/15XJuiYSSkKsD_t7Gz2yqw/zh-cn_image_0000002719089728.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=35FD776A8F1571FC4E4A10DD5BE25813BAF579F18A18222171C650041A0FE1CE)
  - “正在测试”状态的测试版本不支持修改测试开始时间。
  - 若将“等待生效”状态的测试版本的测试开始时间修改为当前时间之前，点击“保存”后，测试版本的状态会立即变为“正在测试”。
  - 公开测试最大有效期为30天，若测试时间已达30天，则无法再延长。

#### （可选）修改下载安装人数

当公开测试版本的状态为“等待生效”或“正在测试”时，支持修改下载安装人数。

1. 在左侧导航栏选择“应用测试/元服务测试 > 测试版本列表”，进入“测试版本列表”页面，点击需要修改的公开测试版本。
2. 在公开测试版本详情页“测试发布”栏，点击“下载安装人数”后的“修改”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/JDTJvI0wR9Om4VIJby65KQ/zh-cn_image_0000002733780952.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7E691BAA5B333249ED6895D7BB454A66BEB498ED56290989C8C8E8BB5D0A79B)

1. 在弹出的“修改下载安装人数”窗口，输入新的下载安装人数，点击“保存”。修改立即生效。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/WaeUZ4BtQYmXZOOy-571Sw/zh-cn_image_0000002733621332.png?HW-CC-KV=V1&HW-CC-Date=20261205T121348Z&HW-CC-Expire=31536000000&HW-CC-Sign=35D45E3B985EADF50C9EDB19AE748C0C7BECAC9B8289629C6883DA5AFAC8E73D)
