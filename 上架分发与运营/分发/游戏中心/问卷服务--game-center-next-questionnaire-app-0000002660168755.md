---
title: "问卷服务"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/game-center-next-questionnaire-app-0000002660168755
fileName: game-center-next-questionnaire-app-0000002660168755
lang: cn
section: "上架分发与运营 > 分发 > 游戏中心"
updated: "2026-10-14 08:50:09"
---
# 问卷服务

为了改善用户体验，现HarmonyOS 开发者中心开放问卷服务，您可以在不同的使用场景下自定义问卷内容，快速向用户分发问卷并在线收集问卷结果，提升您的工作效率。

#### 前提条件

- 您已经提前准备好若干问卷题目。
- 若需要在“联运调研”场景的问卷内容说明、问卷题目或题目选项中进行配图，请提前准备不超过2MB且不带有违规内容的图片。

#### 操作流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/8FO9Tc9TRXCYpqJXGNLjtQ/zh-cn_image_0000002660644847.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=D592C4BAA889FE823C7F86967F77DE43721D5A2143FCE45D3F8D13AF95A0E63E)

#### 创建问卷

#### 进入调查问卷页面

1. 登录HarmonyOS 开发者中心，选择“应用管理”，点击应用名称右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/dX-MY85nTbqTYzOXA9p1RQ/zh-cn_image_0000002740143706.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=E43FA6DB3ABFAEDDE78A751693CBE7787F9BB23445C1B2A249CE8B20367BEAA4)，在筛选列表选择想要创建问卷的应用。
2. 选择“分发 > 更多服务 > 问卷服务”，在页面右侧点击“新建”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/qulvgvPRRYWDFCd_uNkmZQ/zh-cn_image_0000002769543553.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=62A24113D5A70BE10E8781F03588BF9B8D37EBADF2CB1BA4DC00E553D7C508C2)

#### 填写基础信息

在“调查问卷”页面的“问卷基础信息”区域根据提示填写信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/0hFni5rzSnSYKz3a3fF5rw/zh-cn_image_0000002769544483.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=81F86B1390A72F4235A604F44AD13B126C9DB3E5AB00D0BF14FDA196085F3583)

| 配置项 | 说明 |
| --- | --- |
| 问卷ID | 问卷首次保存时系统将自动分配唯一问卷ID，该ID在问卷发布后保持不变。 |
| 问卷URL | 问卷保存或发布后，每个问卷会自动生成访问URL。您可以将URL链接复制给用户，或二维码图片下载给用户。 |
| 使用场景 | 请选择问卷使用的场景： 先锋测试：问卷可以运用于先锋测试服务中，该场景的问卷无需审核即可上线。联运调研：问卷可以运用于联运模式场景下，例如品类运营、联合推广等。 |
| 问卷答复登录方式 | 请选择用户登录的方式： 免登录：表示用户可以无需登录，直接答复问卷。华为账号登录：表示用户使用华为账号登录后答复当前问卷。先锋测试仅支持“华为账号登录”方式。 |
| 是否允许重复填写 | 请选择是否允许用户重复提交当前问卷： 是：允许用户在最多次数范围内重复多次提交问卷。否：仅允许用户提交一次问卷。 |

#### 添加问卷题目

在“调查问卷”页面的“问卷内容设置”区域填写问卷标题、上传提前准备的问卷说明配图并添加问卷题目。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/Fo1yyR-WS-aB1Cn98q1N3w/zh-cn_image_0000002740146118.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=9398A0661A846DFE8F68BDDE176E183FE4FF393A0DD613DE81CA8479C6C76879)

问卷题目中请勿出现涉黄、涉恐、涉毒、敏感字等信息，否则将无法提交问卷或发布问卷。

- 点击“添加题目”，您可以单次仅添加一道问卷题目。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/e-Ngy62MRrS7qXMF5oNJ7A/zh-cn_image_0000002739986386.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=57B46F0AD22783963809DB6CF00E52932A3649F29DC150E53D2690BEBA617B6F)
  | 配置项 | 说明 |
  | --- | --- |
  | 题目类型 | 您可以选择如下题目类型： 单选多选单项填空多项填空 |
  | 题目 | 您可以决定当前题目是否必填。您可以编辑当前题目的提示说明。您可以预览当前题目在手机端或PC端的效果。针对“联运调研”场景，您可以上传提前准备的题目配图。 |
  | 选项 | 若题目类型为“单选”或“多选”时：您可以编辑每个选项的提示说明，并决定是否允许用户填写问卷内容。您可以批量添加选项，并任意调整选项的顺序。您可以决定上线后的选项排列方式是“竖向排列”或“横向排列”。针对“联运调研”场景，您可以上传提前准备的选项配图。 若题目类型为“单项填空”或“多项填空”时，您可以对用户填写的内容进行校验，可支持“长度校验”、“数字校验”、“邮箱校验”、“微信号校验”。 |
- 点击“批量创建题目”，您可以按照模板或提示单次添加若干问卷题目。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/MRHdeloUSMKaHYlohjNNYw/zh-cn_image_0000002769546045.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=B9719F6785F412647B6413B0A7E1963970DAFCE2D2513752BFC8EF56C4C4A2CF)

#### 编辑题目配置

成功添加问卷题目后，您可以管理已创建的若干题目或设置题目跳转逻辑。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/sb_QR9ymQdCOWqurZahUzA/zh-cn_image_0000002739995748.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3B96BC68D737EBF42FE78220E612E624F21F4781C3126FF28456E870465E9D4)

- 题目操作
  | 操作 | 说明 |
  | --- | --- |
  | 插入新题 | 您可以在当前题目之后添加新题目。 |
  | 编辑/复制/删除 | 您可以编辑/复制/删除当前题目。 |
  | 上移/下移 | 您可以将当前题目的位置向上/下调整。 |
  | 最前/最后 | 您可以将当前题目放置在问卷的最前/后。 |
- 跳转逻辑
  | 问卷题目类型 | 是否支持对应的跳题逻辑 |  |
  | --- | --- | --- |
  | 按选项跳题 | 无条件跳题 |  |
  | 单选 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/zKjlaOJUQXSDqYtu2QeOVg/zh-cn_image_0000002630245682.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=80133B75B02B235C9CADE49BF84E82A836E09DDA559F13D8E52B128AA761E326) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/nVJ3_0kDS0GwRD-klCn7lg/zh-cn_image_0000002660644851.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=72DB0BDF3AC9A75E44F086175AAAAC321FF4A84CAEC64EB3C482D05209778791) |
  | 多选 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/FGs7XEBzSh6MPat-KenMyA/zh-cn_image_0000002660524921.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F00E548BAF887DAF99A200EC2E08941F8D92CA22F1ADFF9DFA56002664B0349) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/zPIzCv2USxW8LwifZ3ykzQ/zh-cn_image_0000002630405598.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE6E7AFAE3BB50F1BCA5675ABC70E071AD66A64D955DA8FF960840AC1ADE6F8E) |
  | 单项填空 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/uNnoXNsYT96wz7ViGI3Jyg/zh-cn_image_0000002630245684.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4EA3D6CA2F932E95DD894DD47C23149F6ACE279D891B76BC15AF0D2F1210046) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/GtAddwHrTzuv03gSgpXwIw/zh-cn_image_0000002660644853.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD9B1A8F837D468B6A0C0F8CEA089D31A8E02CC0C127E90C22A0D7BAB2DA45B4) |
  | 多项填空 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/c3OrnX1xT2SSfVaLIZc2ig/zh-cn_image_0000002660524923.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE785B50CC170A5A04CBF725BF45C673AA33C437E6FDBD400A5C00BC2FBCF61B) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/G4djEImcTViUk9-bLS4ZpQ/zh-cn_image_0000002630405600.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=14A1F7CA0728EDD463F085E436206222013193C1502F6B1CD6321BFC94884D23) |
  - 若勾选“按选项跳题”，您可以设置当前题目中每个选项跳转的下一题。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/evDKntEpS_WlMt959rRZVg/zh-cn_image_0000002630245686.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=4FCFA4689873616FBF43E5F5E3364AE3201168BB04A9006CF6F838DD4F49CE12)
  - 若勾选“无条件跳题”，您可以直接设置当前题目跳转的下一题。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/zi22aDjwQ5q04gB8BWuQPQ/zh-cn_image_0000002660644855.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A901CF07ABA790E61F8B9DE01694F4C25AC7FEEBC8B800CF56619D094B1A9B5)

#### 预览问卷

完成问卷信息和题目的配置后，您可以在页面右上角点击“手机预览”或“PC端预览”进行实时预览。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/ogGsaBfYSsCRWSncKk8A7Q/zh-cn_image_0000002660524925.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=8621646D6CE90C6E4C8AA8F4BDEC61EB93B13F46B574E6C827CB8F5443428344)

问卷预览界面不能参与作答。

#### 编辑分组

完成问卷信息和题目的配置后，您可以点击“编辑分组”并在“编辑分组”页面填写分组标题并添加问题的范围，将配置的问卷题目进行分组。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/tDoHnT7VTA2bAmiWsi0IJw/zh-cn_image_0000002630405602.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=D050B3A6A2CA19E31DDB6E5D3EBCFBA5345AAC213F558F705F33C4DDEBB93958)

编辑问题分组后，将无法新增、删减、移动题目顺序等操作。

#### 发布问卷

1. 您可以填写提交问卷后的话语，同时根据样例填写当前问卷的期望投放人群。
  “期望投放人群”仅对“联运调研”场景中“华为账号登录”方式显示。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/ymBV8YkMQueGae7P5CBBGA/zh-cn_image_0000002630245688.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=4789E1FB51ACD83CD83B4F33F65895537DDA10BA8A238779F698382FBAE29C00)
2. 问卷信息及问卷题目确定无误之后，您可以发布问卷。不同场景的问卷有不同的流程状态。
  - “先锋测试”场景的问卷无需审核，发布之后直接上线。
  - “联运调研”场景的问卷需等华为工作人员审核通过后才能上线。
  | 使用场景 | 所有的问卷状态 |
  | --- | --- |
  | 先锋测试 | 已上线已下线草稿 |
  | 联运调研 | 已上线已下线草稿上线审核中下线审核中待生效审核被拒 说明： 不能修改“审核被拒”问卷的“使用场景”和“问卷答复登录方式”。没有答复数量的“已下线”问卷支持重新编辑，但不允许修改“使用场景”和“问卷答复登录方式”。 |

#### 管理问卷

成功发布问卷后，您可以对不同状态的问卷进行管理操作。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/S9AdJwaKSEaD7IjByE5Jkw/zh-cn_image_0000002660644857.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=17CF2E34E5BA816A9683299D4B889AC7B551DC0A1E925763630F84CC468938AF)

#### 查看问卷内容

您可以点击“问卷内容操作”列的“查看”，进入“调查问卷”页面查看问卷信息和题目。若“联运调研”场景的问卷审核被拒，您可以根据“审核意见”重新编辑后发布问卷。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/ro1mucDTQcG-8OgaOd8aDg/zh-cn_image_0000002660524927.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C075965B63CE021EEE111F84703F91F2AAF8162496C7395DFB7FB6BF1A8194C)

#### 编辑问卷内容

您可以点击“问卷内容操作”列的“编辑”，对当前问卷的信息和题目进行重新编辑。处于“上线审核中”和“已上线”状态的问卷不支持“编辑”操作。

- 为了确保反馈结果统计准确，不允许对已有用户反馈的“已下线”问卷内容进行修改。
- 没有答复数量的“已下线”的问卷可以重新编辑，但不允许修改“使用场景”和“问卷答复登录方式”。

#### 导出问卷题目

您可以点击“问卷内容操作”列的“导出”，将当前问卷的所有题目，包括题目的图片导出Word至本地。

#### 下线问卷

您可以点击“问卷内容操作”列的“下线”，将当前问卷即刻下线。处于“已下线”状态的问卷支持“查看”、“编辑”、“导出”、“删除”和“复制”操作。

#### 复制问卷内容

您可以点击“问卷内容操作”列的“复制”，将复制当前问卷的所有题目，包括题目的图片。请在弹出的窗口填写新问卷的名称，复制后的问卷初始状态为“草稿”状态。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/CE9WJ33yRFCT40WrQrdPMA/zh-cn_image_0000002769676357.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A9CF86FB3FA2D71A21F98D800AFF576816BFCB1F1FB579992C64BC94ACE6B39)

#### 发送问卷

成功创建“先锋测试”或“联运调研”场景的问卷后，您可以将问卷定向发送给用户。待问卷上线后，用户可在问卷开始时间后填写问卷题目。

- 您可以复制问卷URL链接，用户打开链接后即可作答。
- 您可以下载二维码图片，用户扫描/识别二维码后即可作答。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/NpfqJJquRJmcAdlmcEzk-A/zh-cn_image_0000002630245690.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=21BF5345DECC7F33D1A0C52D078E0E5E3CCCAE21A559B13D4CF8D329E2A2EE16)

#### 查看问卷结果

您可以点击“结果统计”列的“查看”，查看问卷结果统计，后续可以根据选项权重制定有效的改进计划。您也可以将问卷结果导出至本地Word文件。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/HMFM_tB6QoGoAXhlZrjNNg/zh-cn_image_0000002660644859.png?HW-CC-KV=V1&HW-CC-Date=20261205T121351Z&HW-CC-Expire=31536000000&HW-CC-Sign=C5A7147F02DA8A57D2E95B5A2A07EBB6DA565C3D78232ECA5F4E7CBBF8CAA1E6)
