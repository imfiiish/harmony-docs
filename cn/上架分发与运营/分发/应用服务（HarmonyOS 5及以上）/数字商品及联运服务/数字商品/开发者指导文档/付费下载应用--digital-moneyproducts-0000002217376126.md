---
title: "付费下载应用"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/digital-moneyproducts-0000002217376126
fileName: digital-moneyproducts-0000002217376126
lang: cn
section: "上架分发与运营 > 分发 > 应用服务（HarmonyOS 5及以上） > 数字商品及联运服务 > 数字商品 > 开发者指导文档"
updated: "2026-10-16 01:26:16"
---
# 付费下载应用

如果您想要在鸿蒙应用市场上架付费下载的HarmonyOS应用，您可以在[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)中发布应用时将应用设置为付费应用。

若您需要开通付费下载功能，请您先[开通商户服务](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/open-0000001959074873)并通过官方渠道[联系我们](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/service-0000001959074917)签署《华为数字商品及联运服务协议》。

如您有Harmony OS 5以下或安卓应用，与 Harmony OS 5及以上的应用相对应，需要做用户的权益映射（已有权益的用户无需重复购买），请联系客服developer@huawei.com。

- 邮件标题：申请付费下载应用权益平移
- 邮件正文：
  | 开发者ID | Harmony OS 5及以上的应用名称及APPID | Harmony OS 5 以下或 安卓的应用名称及APPID |
  | --- | --- | --- |
  | - | - | - |

儿童表应用暂不支持付费下载，设置后也无法在儿童表端的应用市场里展示。

#### 创建应用

您可以在[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)上，参考[创建项目和HarmonyOS应用](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/business-activation-0000001958955081#section104021121114213)完成HarmonyOS应用的创建，从而使用各类服务。

#### 设置应用价格

- 设置您的应用在鸿蒙应用市场内为付费下载应用，应满足如下条件：
  - 请确保软件包的API level必须大于10。
  - 设置分发的软件包须加密。
    针对FA模型开发的“智能手表”应用，在设置付费下载功能和提交上架时，校验和弹出提示您无法进行加密，可能存在版权风险，由您自行解决；点击“同意”后可在软件包无加密的情况下，上架发布为付费下载应用。
  - 版本发布类型仅支持设置为“测试发布/分阶段发布/全网发布”。
    当应用版本状态为**【已上架】**，且软件包为“不加密”，无法设置为付费下载应用。
    必须创建新的版本并且选中软件包加密（除FA模型开发），新版本发布成功后再设置为付费下载应用。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/HezINKdlTKG4dPp-nsVhAw/zh-cn_image_0000002517493779.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE8DA63112E9CBCB0E92091A61B7E39C228011E0A98DDDAA09727C04F42E28C9)

**1、登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，进入"应用管理"**。

**2、****选择您要设置的应用**。

**3、在“价格与销售范围”栏切换至"付费"状态**。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/2ISHU1YtRiyb1c1Q7UPVIw/zh-cn_image_0000002535399687.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C8F8FA204638C42BF3A54FB23C0F550951E913E5313AA14D6CECA13CDB782A6)

**4、****设置应用的全球销售价格**。

勾选“汇率换算基准价格”类型，选择国家和币种，配置基准价格，根据使用需要勾选排序规则，在列表中选择使用汇率刷新价格的国家/地区，点击 “刷新”同步更新应用的用户支付价格（含税）。

- 当您在设置完“汇率换算基准价格”并点击刷新后，系统会自动根据汇率（及税率）和相应币种美化/更正规则计算出所选国家/地区应用的用户支付价格（含税），具体请参考换算规则描述。
- 您还可以根据不同国家/地区的应用价格策略，手动编辑应用价格表中指定国家/地区的价格，保存后将以此价格作为应用在该国家/地区的用户支付价格（含税）。
- 在使用汇率刷新不同国家/地区应用的用户支付价格（含税）时，如出现币种兑换查无汇率的警告，则您需要手动填写该国家/地区应用的用户支付价格（含税）。
- 华为汇率每日刷新，但是不会更改您已经保存的应用价格，如果您需要刷新应用价格，可以手动根据当前最新汇率刷新。
- 税率只与不同国家/地区相关，如果某国家/地区没有税率，则表示税率为0，不含税价即等同于含税价，页面展示为横线“-”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/bKze57FXSLWIUljaEnk5UA/zh-cn_image_0000002536961365.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC21A8740BDF9C9AB39CC22BA73A6089BFB465386F1F73269C745AFA31345643)

相关参数如下表所示：

| **参数** | **说明** |
| --- | --- |
| 汇率换算基准价格 | 应用价格的汇率换算基准价格。目前，支持填入“含税”或“不含税”两种类型的基准价格，默认为“含税”类型。 含税：汇率换算基准价格中含有税额。不含税：汇率换算基准价格中不含税额。 说明： 系统会根据汇率换算基准价格计算出应用的用户支付价格（含税），具体请参考[换算规则描述](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/describe-0000001958955133)。 由于不同国家/地区的币种不同，系统会根据您输入的汇率换算基准价格进行如下规则的自动调整： 通用币种要求国家/地区：支持整数或小数（均保留两位小数）作为输入价格，如输入1.34，则将1.34作为该应用的输入价格；特殊币种要求国家/地区（详见下表）： – 仅支持整数（保留两位小数）的国家/地区，以整数或向上取整的值（均保留两位小数）作为输入价格，如输入5.02，则默认选取6.00作为该应用的输入价格。 – 仅以五分之一为最小单位（保留两位小数）的国家/地区，以整数或向上取符合五分之一要求的数值（均保留两位小数）作为输入价格，如输入1.23，则默认选取1.40作为该应用的输入价格。 |
| 排序规则 | 国家/地区的排序规则。 按字母A-Z顺序排序按地理区域分组排序 |
| 置顶国家/地区 | 置顶汇率换算国家/地区，方便您查看或编辑应用价格，可选。 当国家/地区按字母A-Z顺序排序时，您可以在下拉选项中选择您要置顶的国家/地区。当国家/地区按地理区域分组排序时，您可以在下拉选项中选择您要置顶的区域。 |

特殊币种要求国家/地区详见[应用管理国家/地区、语言、币种表](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/countries-overview-0000002071714318)。

**5、****价格调整**

**全球自定价格调整：主要使用场景为针对该应用设置新的全球定价，并在未来某个时间点开始持续生效**。仅支持设置生效日期、不支持设置结束日期，不支持设置特定国家/地区，价格调整设置后，全球国家/地区对应的**应用**价格会在生效日期开始自动刷新为新价格。

**临时价格调整：主要使用场景为针对应用在特定国家或地区，设置一段时间的促销价或临时涨价**。支持设置价格调整的开始和结束日期，以及生效的国家或地区。价格调整设置后，所选国家/地区对应的**应用**价格会在生效时间段内自动刷新为新价格；价格调整期结束后，将会恢复到原价格。

**修改应用当前生效价格：**价格与销售范围-点击“编辑”按钮。**编辑此处应用价格为当前立即生效、且无结束日期的“价格调整”。**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/Y1ulGFKlRNCGXhn-flf3IA/zh-cn_image_0000002503519906.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=05E2F4045BB6EBDAA0770D4FAE8E1996DA9692025202EEFCFE25EDB7FD0F7D48)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/iGQVTUJVRRmzekenYIda_Q/zh-cn_image_0000002503679842.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=91B11B0053CAD5525856287BBC89D81167CD1D89CC984346E9ABF7F06DB9FDA5)

全球自定价格调整：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/JRmCQOcORWm-Mg6pjg_qow/zh-cn_image_0000002535399901.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B16472495D1F1471438F8952FE682495E705071468357EFAFB3EBE2836BF0B7)

临时价格调整：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/MAQ77uv3TKSuako1mPXSxg/zh-cn_image_0000002503680284.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=9194D9256A812967255D5E225AAA0FE6E2813D7E8260C1B062A4AA02BC40188E)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/0qs8oOOYRWi33oNILeHmeA/zh-cn_image_0000002535360375.png?HW-CC-KV=V1&HW-CC-Date=20261205T121350Z&HW-CC-Expire=31536000000&HW-CC-Sign=91710E70E666BE17ED4CDC610E059A422A31DE9925C35C4590CCFCAC56B9CFA0)

#### 提交版本审核

设置完成后，需要通过“版本信息”栏提交“版本审核”，审核通过后即可成为付费下载应用并发布到鸿蒙应用市场。

如您的应用已上架并通过上述步骤设置为付费下载应用，无须再次提交版本审核，付费下载应用功能将在10min内生效。

**应用上架后由免费转为付费，在免费上架期间下载安装过的用户则不需要付费，即可再次打开和更新应用。**
