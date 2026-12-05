---
title: "设置云端配置项"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/remoteconfig-hos-arkts12-setcloudconfig-0000002694843251
fileName: remoteconfig-hos-arkts12-setcloudconfig-0000002694843251
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 远程配置"
updated: "2026-10-09 13:46:05"
---
# 设置云端配置项

您可以在HarmonyOS 开发者中心创建新的云端配置项，根据所需的条件逻辑，将配置的值覆盖应用内的值。

对于每个配置项，您可以设置默认值（最终将覆盖相应的应用内默认值），还可以设置条件值，不同条件下相同配置项可以设置不同的值。

#### 前提条件

您需要已[开通远程配置服务](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/remoteconfig-hos-arkts12-prep-0000002694843247#section978592912250)。

#### 配置项管理

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 左上角筛选需要设置配置项值的应用。
3. 左侧导航栏选择“推广运营 > 增长运营 > 远程配置”。
4. 选择“配置项管理”页签，点击右侧“添加配置项”，添加新的配置项内容。
  配置项的名称需与应用中对应的配置项保持一致。配置项可以配置多个条件值，即不同条件下，设置不同值，条件值设置请参见[配置条件管理](#section68961021184118)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/lzD99PTTSM2f3LvQc5xCSQ/zh-cn_image_0000002748610053.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB87F2332471E381BC75911E2B66D1D8881984BD8449D7D047AC5F9AF9F8F8B0)
  若您的参数需要配置为复杂实体，HarmonyOS 开发者中心提供了一个JSON编辑工具，供您在编辑远程配置参数时使用。使用控制台时，点击![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/pGFDDmTNS5ex6rWSwTh9Jg/zh-cn_image_0000002719090068.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=14473E67035DA2171CA6CAD05318412A8C0F6A82B5D008039C61768C88DC7F99)即可打开编辑器。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/lhJk1c8xRLuDr0_iOc5XNQ/zh-cn_image_0000002719090074.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=EFF97025A23D9659FCDB3D9ABD959A6EA26DA54F24E013D2CD8DE66F45FE51D8)
5. 点击“保存配置项”保存当前配置。
6. 点击“发布”使当前配置和条件生效，若点击“取消”将舍弃对配置和条件的更改。
7. 在“配置项管理”页签下，可以查看所有配置项列表。
  点击配置项右上角的“![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/XO0eQBJ1RSyh4FQHBqftHA/zh-cn_image_0000002719090060.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=40E00E49D8EA42F0EEE319C49E59D4988E6245432EA0027D04542F925E1F1B63)”：您可以查看、修改、删除配置项，还可以通过复制方式快速添加配置项。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/Y4C_j13nSzGNYVGoQyYbpg/zh-cn_image_0000002748529963.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=7375984FB19851725E392756BDA1A4C5144A3601A49084B0EFA03A44F95414FE)

#### （可选）配置条件管理

您可以为配置项设置条件属性，在不同的条件下为配置项设置不同的值，从而使应用在不同条件下提供差异化的功能。

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 左上角筛选需要设置配置条件的应用。
3. 左侧导航栏选择“推广运营 > 增长运营 > 远程配置”。
4. 选择“配置条件管理”页签，点击“添加配置条件”，添加新的条件内容。
  | **过滤条件** | **运算符** | **条件****值** | **说明** |
  | --- | --- | --- | --- |
  | 应用版本 | 包含不包含等于包含正则表达式 | 输入一个或多个应用版本号（1-128个字符）。 | 对应应用的VersionName。 当选择的运算符为 “包含”、“不包含”或“等于”时，可以采用以逗号分隔的值列表。 当选择的运算符为“包含正则表达式”时，您需要输入RE2格式的正则表达式。您不仅能够通过正则表达式匹配目标版本字符串的全部文本，还能够利用^和$定位点来匹配目标字符串的开头、结尾部分或文本的全部。关于如何书写正则表达式，请参考[Syntax](https://github.com/google/re2/wiki/Syntax)。 运算符“包含”为模糊匹配，目标值的列表中只要有1个值是实际值的子字符串，则返回True。例如：目标值列表为“1.0,2.0,3.0”，那么实际值为2.0.1返回True，为4.0.1时返回False。 运算符“不包含”指，目标值的列表中没有1个值是实际值的子字符串，则返回True。例如：目标值列表为“1.0,2.0,3.0”，那么实际值为2.0.1返回False，为4.0.1时返回True。运算符“等于”为完全匹配，目标值的列表中只要有1个值是实际值，则返回True。例如：目标值列表为“1.0,2.0,3.0”，那么实际值为2.0时返回True， 为4.0时返回False。运算符“包含正则表达式”指，如果目标值（即RE2正则表达式）与实际值匹配，则返回True。 |
  | OS版本 | 包含不包含等于包含正则表达式 | 输入一个或多个操作系统版本号（1-128个字符）。 | 输入HarmonyOS版本号。 多个版本号以逗号分隔，且区分大小写，例如“HarmonyOS 2.1.0,HarmonyOS 3.1.0”。 OS版本支持正则表达式匹配，关于如何书写正则表达式，请参考[Syntax](https://github.com/google/re2/wiki/Syntax)。 关于OS版本选择的运算符的具体说明，请参考“[应用版本](#ZH-CN_TOPIC_0000002748608855__zh-cn_topic_0000001056587179_p89421715163518)”条件的说明。 |
  | 语言 | - | 选择一种或多种设备语言。 | 如果安装了该应用的设备使用的语言是所选择语言之一，则此规则的判断结果为 True。 |
  | 国家地区 | - | 选择设备所在的一个或多个国家或地区。 | 如果安装了该应用的设备设置的国家/地区是所选择出国家/地区之一，则此规则的判断结果为True。 |
  | 省级行政区 | - | 选择设备所在的一个或多个省级行政区。 | 系统会根据用户端侧请求消息的IP地址判断是否满足设备在对应的省级行政区内。 |
  | 用户百分比 | <=> | 0.000001~100 | HarmonyOS 开发者中心会根据随机数（默认值为default，您可以自定义）将每个应用实例映射到一个固定的整数或小数上面（0.000001~100的范围），这样每个应用实例到服务器来获取数据时就能识别出是否满足当前的条件。 如果您想要一个应用实例被映射成多个数字，则需要添加多个此类型的条件，每个条件使用不同的随机数。 |
  | 时间日期 | 晚于早于 | 选择具体的日期和时间，也可以指定具体的时区。 | 将设备的当前时间与配置的条件值进行比较。 |
  | 设备芯片 | 包含不包含等于包含正则表达式 | 输入一个或多个设备芯片型号（1-1024个字符）。 | 设备芯片型号，多个芯片型号之间以逗号（,）作分隔符进行分隔，且字母区分大小写，例如“Kirin920,Kirin990”。 说明： 若芯片型号中存在逗号，则无需输入。如果需要精确匹配设备芯片型号，例如，Qualcomm Technologies, Inc MSM8998型号的设备芯片，需配置为Qualcomm Technologies Inc MSM8998。 设备芯片型号支持正则表达式匹配，关于如何书写正则表达式，请参考[Syntax](https://github.com/google/re2/wiki/Syntax)。 关于设备芯片选择的运算符的具体说明，请参考“[应用版本](#ZH-CN_TOPIC_0000002748608855__zh-cn_topic_0000001056587179_p89421715163518)”条件的说明。 关于设备芯片型号，您可从Android或HarmonyOS设备的/proc/cpuinfo文件最后一行读取Hardware信息。 CPU variant : 0x3 CPU part : 0xd40 CPU revision : 0 Hardware : **vendor Kirin990** |
  | 自定义参数 | 文本： 包含不包含等于包含正则表达式 数字： <<==!=>=> 日期： 早于晚于 | 选择参与实验的自定义参数。 如需使用“自定义参数”条件，请先创建[自定义参数](#section762714105268)。 | 关于文本运算符的具体说明，请参考“[应用版本](#ZH-CN_TOPIC_0000002748608855__zh-cn_topic_0000001056587179_p89421715163518)”条件的说明，输入值要求1~128个字符。当采用数字运算符作为条件时，我们会把相应自定义参数的值转换成整数/浮点数后再进行比较。当选择日期类型作为条件，需要传入的是时间戳，精确到毫秒。 |
5. 点击“保存配置条件”保存当前条件。
6. 在“配置条件管理”页签下，可以查看所有的配置条件列表。
  点击配置条件右上角的“![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/TFgnd8EwQaeZBM8fIDC9aA/zh-cn_image_0000002718930148.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=A36E68FA205AA2C787EDD05CBA08DFA225954FCA71A14E23C58F947556941D97)”：您可以查看、修改、删除配置条件，还可以通过复制方式快速添加配置条件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/YCK2zyvDSwGgFepT3M5B2w/zh-cn_image_0000002748529975.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=E82668D578A177399E911DF33FAF8F79BECBDAC44D0D8B64FFFD57E6541B47E7)
  配置条件排列顺序影响配置条件的优先级，排序靠前的配置条件优先级更高，存在多个条件时，鼠标悬停于![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/8QeFIesaQNGdkVQeh7RoRA/zh-cn_image_0000002748610055.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=0EC62DA2246522B6FE6D8165D6827B0DC2E7966D02F503165A5F5F00791F23D1)，可以拖动条件卡片，调整条件顺序。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/-HaN7v8kQUesMzrYC5cK1w/zh-cn_image_0000002748529969.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=C95A7026C3C779CADE07EE80C76FBD9814154D869CF50B250BB0B72004801C9C)

#### （可选）自定义参数

当您为配置项设置条件属性时，除了使用系统内置的条件外，您还可以自定义参数作为条件，使应用可以在更多条件场景下提供差异化的功能。

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 左上角筛选需要设置参数值的应用。
3. 左侧导航栏选择“推广运营 > 增长运营 > 远程配置”。
4. 选择“自定义参数”页签，并点击“添加自定义参数”。
  最多可添加255个自定义参数项。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/xSyVZlrmTe2X_H4REMI23A/zh-cn_image_0000002718930140.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B2AECF0CBF9EB150547A520C586F2AA7215C39640C2A252DED56D53C8CB476A)
5. 设置完自定义参数内容，点击“确定”保存当前自定义参数项。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/Y8DFl_dDTlmhj-VSbo79yg/zh-cn_image_0000002719090072.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=36D5F7E24BE660D2FC69D9358027188DE945A7A689DDB19FCCE3CF74B58ECBEA)
  | 参数 | 说明 |
  | --- | --- |
  | 参数ID | 用于定义一个参数的标识，由数字、字母、下划线组成，且不能以数字、下划线开头，要求不超过255个字符。 |
  | 参数类型 | 支持的运算符包括文本、数字和日期类型： 文本：包含、不包含、等于、包含正则表达式。数字：<、<=、=、!=、>=、>。日期类型：早于、晚于。 |
  | 参数说明 | 对应属性的内容说明，要求不超过1000个字符。 |
6. 在“自定义参数”页签下，可以查看所有自定义参数。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/d9CHKjB5RBq-Z1JHn9Afqw/zh-cn_image_0000002748529981.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=687763B722D9169C41062A89CA94423AE7B870A09070C539629D17C8F2E0187B)
  - 您可以点击右侧操作列中的“编辑”，对已创建的参数进行修改。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/FFcwU4tvT_GJJf_X-K42aA/zh-cn_image_0000002718930142.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=19B1F3D5C7AA18C84DB2B8D7F683DB18A844E8C8342A015310BD4DC2AE2147F0)
    当前仅支持修改参数说明。
  - 您可以点击右侧操作列中的“删除”，并在弹出的“删除确认”对话框中，点击“确认”删除已添加的参数。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/6QEaJw0CRRula8y0xxJrMA/zh-cn_image_0000002748610047.png?HW-CC-KV=V1&HW-CC-Date=20261205T121354Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9D55490E02F6E8448D77AD620D9FC3207A6EFAEAA7256F2751472E7A2045886)
