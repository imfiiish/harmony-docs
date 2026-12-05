---
title: "实况窗"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/system-features-live-view-0000001955186861
fileName: system-features-live-view-0000001955186861
lang: cn
section: "设计 > 应用设计 > 系统特性&能力 > 系统特性"
updated: "2026-05-26 01:52:57"
---
# 实况窗

实况窗是一种帮助用户聚焦进行中任务、方便快速查看和即时处理的消息提醒。包含卡片态、胶囊态、沉浸态。

实况窗具有时效性、时段性、变化性、可视性（锁屏沉浸态）的特点。

**时效性**

实况窗的内容为正在进行或即时发生的进程，在特定时间段内，信息对用户有价值。例如，通话中、计时中等正在进行的用户活动，属于实况窗；权限调用、功能待机等系统状态，不属于实况窗；2 天后的机票，在购买后不立即提醒，而在出发前提示，具体提醒时间根据业务实际情况确定。

**时段性**

该事件或服务需要持续一段时间，有明确的开始和结束，而非单点的提醒或信息。例如，打车、外卖等从事件开始到结束需要经历一段时间，属于实况窗；天气提示、电影票等单点提醒，则不属于实况窗。

**变化性**

实况窗展示内容应当保持动态更新，确保用户获取实时状态信息。例如，航班登机口变更、打车时司机取消订单等突发情况，都需要在实况窗中及时告知用户。

**可视性（锁屏沉浸态）**

锁屏沉浸态支持在锁屏以可视化形式表现更多数据情况，并进行动态刷新，帮助用户在锁屏聚焦进行中的任务。例如打车时车辆当前的位置情况、点外卖时外卖员的派送情况、播放歌曲时专辑封面更新等，便于用户快速获取关键信息并执行关键操作。

#### 提醒方式

实况窗能够在锁屏、通知中心等位置显示卡片。除此之外，还支持：

1. 在状态栏显示胶囊状态，以及在状态栏点击胶囊后展开悬浮卡片；
2. 在锁屏显示胶囊状态和卡片态，以及长按或点击卡片头图进入锁屏沉浸态。

多种显示方式能够将信息即时触达到用户，避免用户反复进出应用或服务的页面。在不同的显示位置中，通知中心顶部会显示全量实况窗，其他显示位置则根据用户的设置及业务的重要程度进行呈现。

1. 同一个事件活动在不同场景下仅出现一个形态，如当前事件所承载的落地页在前台，则当前无胶囊；如当前为通知中心/锁屏，则不显示状态栏胶囊。
2. 通知中心的实况卡片会默认显示在顶部，需避免滥用对用户造成打扰。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/tkVd4--9QPa4Tpqw2eqhhQ/zh-cn_image_0000002319444096.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=70A7C50FB3574EBA2267F5BA8383661A46311565F5BF06D4CD664C8F25D9552C)

#### 适用场景

1. 用户在特定时段内非常关注该活动，且需要即时查看或快捷操作。
2. 该活动有明确的开始和结束时间，且总时长较短。
3. 用户对于接收到该活动的实况信息有明确的预期，通常为用户主动行为触发。
4. 需要确保展示内容对用户有足够的价值。

#### 设计原则

**内容设计**

- 展示价值信息：提供当前事件的重要信息，在胶囊显示最精简的重要内容，在卡片上显示用户关注的关键内容。
- 避免重复发送：展示实况窗后，避免对同一事件发送内容重复的普通通知。
- 隐私信息脱敏：避免在实况窗上展示涉及用户隐私的信息，如必须展示，建议进行脱敏处理。
- 避免广告营销：避免将实况窗用于营销、广告等场景。

**交互设计**

- 自动清理信息：为每个实况窗活动设定明确的结束事件，并在用户进程结束后一个合理的时间内自动清理消息。
- 提供快捷操作：必要时，为用户提供快捷操作按钮，满足便捷操作的诉求。

**视觉设计**

- 兼容深浅模式：图片、强调色需要考虑其深色模式和浅色模式下的显示效果，确保两个模式下用户能清晰看到关键信息。
- 统一强调色值：在各个显示界面中采用相同的强调色，推荐使用应用的品牌色，若出现品牌色不适合文本阅读的场景可提供相近的色值，确保用户能够快速抓取应用特征记忆。

#### 基础交互

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/WcaVAdUWT7ikLcbNGEFdzQ/zh-cn_image_0000002353268329.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=F45B9820E41D9322561BB8B2E9C7D90EE76174087652403FFEC2764D6D32EC3B)

点击单个胶囊，呼出悬浮卡片，胶囊消失；点击卡片空白处，进入对应详情页。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/aosf783uRlGTk8LYUWpkZA/zh-cn_image_0000002062017414.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=8138958F042DF5E73E85F087DA3182033F4499C36AF37769A35D23CEFDAC8246)

进入沉浸态：锁屏后默认进入；点击锁屏卡片态头图；点击锁屏胶囊态。

退出沉浸态：侧边back手势退出，返回至展开前状态；下拉收起至胶囊态；上滑进入锁屏卡片态。

#### 通用卡片模板

为了帮助用户聚焦进行中任务、方便快速查看和即时处理，实况窗提供了更丰富的卡片模板，可以显示更可视化的进程信息以及简要操作。

- 卡片内需满足绝大部分用户使用需要，提供详细进程信息及高频操作。
- 卡片用于悬浮状态、锁屏、通知中心的显示。

#### 模板结构

卡片支持固定区、辅助区、扩展区三个板块，其中固定区为必选，辅助区和扩展区为可选。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/af_m8MuJSkCaP4wa0FWKHw/zh-cn_image_0000001955186865.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=82F6FE839E78B4BF83812074C3B933BED36C816B036CFA9245FADBA47C64A930)

|  |  |
| --- | --- |
| **固定区** 左侧应用图标：表示实况窗来源，系统将直接展示应用桌面图标主文本：简要概述当前进展副文本：描述当前进展的详情或信息补充主副文本超长会截断显示，不支持跑马灯，合理控制字数 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/Ge3B3xPEQSSsTPL-8YdFJw/zh-cn_image_0000001928187338.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=88E7081C4427940D79F1019C6679B2415E99FD69113E2FF7E67E92F53ACF3DF2) |
| **辅助区** 辅助区区域：44*44vp，支持展示：图片、胶囊带文字、icon & logo、纯文本支持应用在规定区域内，上传自定义元素大小、对齐方式的资源；不推荐截断显示文本大小推荐：8-12vp (默认 10vp)拓展按钮位: 44vp*70vp(宽度)；要求按钮在区域内右对齐；系统默认: 10vp字体(可选择8-12vp)，胶囊高度22vp & 纯色背景 若选择辅助区，则会挤占固定区宽度，可根据需求自选。请注意确保深浅模式效果。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/Lh1Liu2DSjq1noDJeXC54Q/zh-cn_image_0000001928027974.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=7DD9989905CE78D55B1421A0546D4CAF7F7D04C830EC7F3983CA819F9EFB54A0) |
| **扩展区** 支持进度可视化、强调文本、左右文本、赛事比分样式，具体根据业务类型和诉求进行详细设计。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/IjsochukSoKi3XixXAG8dQ/zh-cn_image_0000001956928701.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=B7567B07EB9B28E8F998B54D14255E661492B6A0438BA689CE1F0876A1881633) |

#### 模板类型

卡片模板类型目前包括基础模板、进度可视化模板、强调文本模板、左右文本模板、赛事比分模板、导航等。

*以下“应用色”均指代应用侧上传、可代表该应用品牌辨识度的色值。

|  |  |  |
| --- | --- | --- |
| **基础模板** **适用于不需要扩展区的内容较少、简易操作场景** 当不填充扩展区内容时，仅显示1*4的卡片大小。图标、文本、辅助区规则与2*4一致。使用1*4时，请注意在辅助区提供必要的功能操作和引导。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/TjFwwE75TDeQmlib2DCikA/zh-cn_image_0000001929839544.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2607AF621F12827F2A1EA625E1B071FFB80D23C898AF959EC72B009F194A111) |  |
| **进度可视化模板** **适用于打车、外卖等需要呈现完整进程及当前节点的场景** 图标：支持表示来源的应用/服务图标文本：支持双行主副文本，显示当前节点阶段和详细信息，其中副文本可选关键词采用强调色，支持一种强调色，且需要与胶囊底色等其他自定义颜色一致；辅助区：支持添加辅助信息，如商品/商家图片等，挤占文本区域扩展区：支持进度和节点的可视化显示，节点数支持 2-5 个，进度条支持 3 个样式可选，并组合不同的图片展示样式。进度条可定义高亮色，建议与文本强调色、胶囊底色等保持一致。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/fw7Xvc_mT1iQbeS3kU3a1A/zh-cn_image_0000001929769428.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=205634AC6F6807A62D75DCABE4E8306DD55D6AD96AB440B78F32FB6C8FB9F200) |  |

**进度样式说明**

1. 应用可自定义活动进程节点个数 (最多 5 个)、节点 icon 和进度条搭配样式，进度条指示器 (pic 区域) 可在限定区域内展示派送员、车、派送物品等直观视觉样式。

2. 考虑卡片底板具有一定透明度及模糊材质，卡片内容会受到底部页面影响。应用设计时推荐使用圆形底板以增加对比度，节点底板颜色建议自定义高亮色。如未上传高亮色，已完成进度默认系统高亮蓝色 #317AF7，未完成进度显示系统黑白样式 (10% 黑/白)。若不需要圆形底板，也可选择设计有足够显色度、识别度的图标，展示在规定的图标区域内。已完成进度条和已完成进度节点背景色一致，未完成进度条和未完成进度节点背景色一致。

- 请注意使用系统圆形底板需上传 svg 格式图标；若自定义底板，需上传 png 格式。不推荐无底板的样式，会造成进度条连接处显示异常。

3. 使用样式二时，支持在固定区域内展示骑手等插画图形短暂覆盖进度条节点位置，但不可直接显示进度条头尾无节点。

- pic 可等比缩放，pic 区仅有最大高度限制，宽度根据需求自定义。不推荐扁而长的插画资源，会导致进度移动缓慢、比例失衡等问题。

样式一：采用圆点进度，已完成的进度条及节点底板推荐使用应用色

样式二：采用条状进度，已完成的进度条推荐使用应用色

样式三：采用较粗条状进度，已完成的进度条推荐使用应用色，也可搭配无 pic 场景突出进度条样式

图片类型：

1、气泡遮罩类：系统提供固定大小气泡，应用可替换裁切的为居中正圆区域，实际大小32*32vp。

2、自定义覆盖类：系统限制长宽区域，最大高度56vp，应用根据设计所需诉求提供对应资源。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/W-rD4pyeSBORhFH4pUqO1A/zh-cn_image_0000001928027986.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC958D3E43E51EDA92CF099F985E4BC09229DEE8A60EBC1D556D7011A7F8E816)

|  |  |  |
| --- | --- | --- |
| **强调文本模板** **适用于取餐、排队等需要强调部分文本信息的场景** 图标：支持表示来源的应用/服务图标文本：支持双行主副文本，显示当前节点阶段和详细信息，其中副文本可选关键词采用强调色，支持一种强调色，且需要与胶囊底色等其他自定义颜色一致辅助区：支持添加辅助信息，如商家图片等，挤占文本区域扩展区：支持强调文本 (例：72988；请注意此处文本较大，为保证协调性更推荐英文字母和数字) 和标记辅助文本 (例：取餐码)；强调文本下划线可自定义颜色以及是否显示，右侧支持显示相关详情图；强调文本区和图片区共用卡片宽度a. 下划线的颜色：建议使用应用色，若出现应用色不易浏览的场景可提供相近的色值，确保用户能够快速抓取应用特征记忆。下划线长度略长于文本 b. pic 区域内：可提供通知相关的图片或矢量插画等，应用可选择在区域内展示位置 (如居中或居右等) *为平衡卡片视觉重心，避免卡片信息左重右轻，需在强调文本模板的辅助区或扩展区（二选一即可）上传内容。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/Ke-xNTMzTBKfXJfs6Oh8wA/zh-cn_image_0000001929610056.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=66A885CD644686628C7700C9FCC9FA525FDB79533056E6B77944A4C4A8B94C5F) |  |
| **左右文本模板** **适用于高铁、航班等左右信息对称的场景** 图标：支持表示来源的应用/服务图标文本：支持双行主副文本，显示当前节点阶段&对应节点的重要信息，其中副文本可选关键词采用强调色，支持一种强调色，且需要与胶囊底色等其他自定义颜色一致辅助区：支持添加辅助信息，如高铁/航班号，选择后会挤占文本区宽度扩展区：支持行程出发地/出发时间，目的地/到达时间；可根据业务类型替换居中图形样式 (如飞机、高铁等)。a. 传递矢量图类型，会默认显示 18*18vp 的大小，左右会分别显示 3 个小圆点。 b. 传递非矢量图类型，则直接按应用传递的图片大小进行居中显示，最高不超过 32vp，否则按最大高度对图片进行等比缩放。 c. 请注意图形区域有最大高度限制，且需验证在深浅模式的卡片上的易读性，不推荐与卡片颜色相近的较白或黑灰。 *拓展区支持强调型和均衡型两种样式，区别在于文本使用组合的大小不同，强调型主体字号更大能够突出内容，均衡型字号相对小一些能够展示相对更多文本。 可通过[左右文本样式类型](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/liveview-liveviewmanager#section1181383342218)字段设置子样式类型，默认为强调型子样式。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/01A6BQhVRPOzH0uHvdU_sA/zh-cn_image_0000001956928705.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=08A73FB16C1F70E05B406542EBD42A90772ECA37D652B6F6440602137CFD0970) 强调型 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/bbJsHF67Qx2Z1hKnCpDO7Q/zh-cn_image_0000002522733695.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=0EF8B0D9DB3F415B1530AC235EE351224198654ED89AB941A2BEF16F21B28857) 均衡型 |  |
| **赛事比分模板** 图标：支持表示来源的应用/服务图标文本：支持双行主副文本，显示比赛的当前节点&详细信息扩展区：支持队名/队徽图片，比分显示，中间可选择显示当前比赛辅助信息或“VS”a.pic 队徽：推荐使用无底板 png 图片 b.中间元素 (小节、时间、赛名等) 由赛事自定义 c.队伍名称可采用简写等方式，长度不可超出限制区域，超过后会直接截断 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/VWi6J91GRcGs7d0WJLDA_g/zh-cn_image_0000001956768901.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=C9FCF72F11A20F73C5EA621753D29921B5732885616CA246E0E4A90A60BF6E42) |  |
| **导航定制模板** 左侧大图：显示当前导航主要引导方向。右侧辅助区56*36vp：默认展示该应用的logo图标，位置如右图(默认)；也可选择传入其他资源，默认居中右对齐，或通过透明边框等形式控制资源效果(ex.1-2)扩展区：支持1-11个车道信息，间距将根据车道个数均等分。请注意提供的资源区分主次车道颜色，便于用户理解。为确保系统深浅模式显示效果，系统将对资源做赋色能力。1）提供车道信息资源时尽量使用png、svg格式，若上传jpg等其他格式则保留原样显示不支持赋色。2）资源输出时: 主要路径与次要路径的需使用同色不同透明度，不支持双色，否则易造成图标资源信息丢失等问题。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/eiwL3U5qRASAIROu_cb_tQ/zh-cn_image_0000001929769432.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=B84A4F5DF6016305F9B41FAF2B532F609F0565BD9ECC91D116C818DCC302FCBC) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/23oXgczdTB-YAg5wZh8ung/zh-cn_image_0000002356192842.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE7E4E388FCE749FDE422E56626DE31BE0B4CBEFA8B2D0515A27C0DAFAEE5249) |  |

#### 通用卡片模板使用说明

业务可以基于任务的不同节点，在上述模板中选择最适合展示的样式。

示例：打车场景，业务可使用强调文本类模板展示车牌号信息，待乘客上车后再以进度可视化模板展示距离终点的进度变化；

同样地，业务也可以全程使用进度可视化模板来展示。

示例一：对于不同时段的信息获取侧重不同，则可使用不同模板

司机接驾时突出：车辆颜色、车牌

行程开始后突出：距离目的地路程、时间

示例二：将信息整合，在同一卡片内刷新替换

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/iGTirCRFRbmIHr4TOWjfJA/zh-cn_image_0000001955306697.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F25D33D67018848CB817749CA8006D29DE636304BD23FD78A185D5EB25D6C20)

#### 通用胶囊模板

实况窗将在挖孔居中的设备上进行软硬结合的显示。与状态栏固定元素（时间、信号、电池等）共存，产生联动与挤压。

胶囊内需显示最精简、最重要的内容，保证用户一瞥即得。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/dQw8QpEbRBWplkuzsY6gUQ/zh-cn_image_0000002354672629.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=60CA6C8B1FE1B099D25F934419569D00E530331E6204619BC5CBFB0D34BB4EEA)

**胶囊场景类型**

胶囊与居中挖孔的设备软硬结合居中展示，在侧边挖孔或无孔场景下则居左展示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/lCxJBymFQ8mxx13Yq7aoqg/zh-cn_image_0000002319297918.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=43256BF7D55564DE7EA0819D56A0F055CBC64BE8F4266F105707A85AE605A3D0)

**通用胶囊****组成元素**

1、胶囊：由系统提供默认黑色微渐变 / 纯黑透明度样式（#000000），根据场景自适应

2、图标：用于表示业务来源，需传入业务定制图标或应用logo，提升胶囊的易读性和辨识度

3、文本：支持传入1-2段文本内容，尽量精简避免冗余和超长跑马灯；颜色为#FFFFFF，不支持定制

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/5yMMABA7RXC5T7Ih_gdImw/zh-cn_image_0000002353197093.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=3BAC8E1B54EF1E40437DECA1ECB53C3D9E448C61688F86B341BB7167444CC323)

4、辅助图标区：提供右侧圆形槽位（系统裁切），支持例如红绿灯倒计时等其他可视化次要信息。

* 需注意挤占关系：副文本会被右侧槽位挤压，可用空间不足时文本则渐隐展示。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/Xu_0BpDDQTOKyZHYKXJhcw/zh-cn_image_0000002413963729.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=4488C59D90B7F8143EB880D323C56D7B61B6978DD1B3D42B4FDE6FA0922B4287)

**图标规则**

1、为确保胶囊一致性及美观性，系统将裁切图标形成同心圆效果，具体资源要求及裁切效果如下：

矢量图标资源：需预留裁切安全边距，避免出现关键图形被裁切；

应用图标：不预留额外边距，保证完整填充，避免裁切出成多边形

2、默认将传入的品牌色生成圆形底板置于图标下方，如有其他色彩展示诉求，需导出在图标资源中

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/dPJfGpPBRSCRRuJQRxUH0g/zh-cn_image_0000002319391626.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C67725D7FBBCCF8029406E06D7854815D61426B6A806B2C25B367AB1E70AF68)

**文本布局规则**

单文本时，图标单独显示在左侧，文本单独显示在右侧；双文本时，图标和主文本显示在左侧，副文本显示在右侧。

为确保胶囊整体美观性、信息效率等综合体验：

1、建议接入双文本

2、建议将单段超长文本拆解为双文本

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/SkXZ7NtITfyGr-4S7C514w/zh-cn_image_0000002319501196.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3B0D3C9F0BA6EE59ACDAF572B018BCAD76D70EBA4E64F6F2F587AA3E9590F44)

**文本长度规则**

考虑到多设备场景适配（包含单孔、多孔屏上的显示）

1、推荐 主文本：1-3个中文字符；副文本：1-6个中文字符

2、如传入超长文本，在不同设备可用空间上，用渐隐效果展示，支持跑马灯

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/QcG2KwsqQZSuQD9EP0PXSA/zh-cn_image_0000002353323425.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=C015250483D9F1885DE320B74C5F3868218293775514237916E2A3430E9D5BFE)

**跑马灯规则**

1、为避免两端文本同时跑马造成使用困扰，仅支持胶囊右侧文本跑马灯

2、双文本时若主文本过长，有概率无机会完整显示；副文本超长则支持跑马灯两遍

综上所述：推荐主文本精简 + 副文本较长的字符组合方式，注意避免文本超长

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/KuzmyH4jTImtZwJB6wmAJg/zh-cn_image_0000002353327405.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B79764F10C565DE309FF60128994E35EE751B8FC566B21D4941796F10502C3D)

#### 锁屏模板

为了帮助用户聚焦进行中任务、方便快速查看和即时处理，实况窗提供了更丰富的卡片模板，可以显示更可视化的进程信息以及简要操作。

#### 锁屏胶囊态

锁屏胶囊态需显示最重要的内容和操作，用户可快速获取信息和操作关键任务。

显示固定区和辅助区内容，与实况窗卡片态的固定区和辅助区内容保持一致。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/bjq6Bch0Rken-oGi5GXKpw/zh-cn_image_0000001956933341.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD8B1DD49F4E95AF4F385D5A94C4125CDB5A65A4B679081CA8CCD9A807CA4906)

|  |  |
| --- | --- |
| **固定区** 左侧应用图标：表示实况窗来源或业务定制图标，如为来源，系统将直接展示应用桌面图标；如为定制图标（例如导航箭头），需上传 36*36vp，避免被圆形遮罩裁切主文本：简要概述当前进展副文本：描述当前进展的详情或信息补充主副文本超长渐隐截断显示，支持跑马灯 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/ZgCUIJ7lRT-T56O5Q5ICyg/zh-cn_image_0000001956773541.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=950972CD0C379BCA3C75133B55C2B175E4C41DE41B4652380E9F1DB6C702D821) |
| **辅助区** 辅助区区域：36*36vp支持展示：图片、胶囊带文字、icon & logo、纯文本 支持应用在规定区域内，上传自定义元素大小、对齐方式的资源；不推荐显示截断文本大小推荐：8-12vp (默认 10vp)若选择辅助区，则会挤占固定区宽度，可根据需求自选拓展按钮位: 36vp～70vp（宽度）；要求按钮在区域内右对齐a. 系统默认: 10vp字体（可选择8-12vp），胶囊高度22vp & 纯色背景； b. 也可自定义背景颜色和透明度，请确保深浅壁纸模式效果 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/Y_K49SyITey-TpJBXfbxwA/zh-cn_image_0000001929774074.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=CEFBE6828EFDC7C978B99AEAE4163AE39184487457B7F9B6DC0384F49C5E5CCE) |

#### 锁屏沉浸态

为了帮助用户在锁屏快速查看任务情况和快速操作，实况窗在锁屏状态以可视化形式呈现更多的数据情况以及提供更多快速操作。

锁屏沉浸大卡片支持可视化区、固定区、辅助区、扩展区四个板块，其中固定区、辅助区和扩展区与实况窗卡片数据情况保持一致，可视化区为锁屏沉浸大卡片必选板块。

**可视化区**

支持在锁屏实时更新进程。若不展示扩展区，可视化区域比例增大。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/OXh9sj3OR3GU95qj36ZiXA/zh-cn_image_0000001955306705.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=38D8A47497E4D69AEE4E37642DFB2B62FCC9D3D6391DA719A3B77C944EF377F2)

目前支持接入地图和静态图。地图类可视化区域支持地图拖动、缩放等交互操作，适用于导航、打车、外卖等场景；静态图类支持图片展示和刷新，适用于音乐、赛事等场景。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/kYnJZNhHTEyZNuCX_CohPg/zh-cn_image_0000001955186905.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=9185D677E7E0F25FB487A7705E5691BBF5B3FCE5310D9F29CD4B0ADD992F8793)

#### 文本超长显示规则

根据卡片、胶囊的可用宽度及推荐文本长度，进行文本内容设计。

1. 建议完整显示字串，合理控制字数。
2. 不支持跑马灯，不支持换行，超过 1 行“…”截断。
3. 如有辅助区，则固定区文本可显示区域被挤占，显示文字变少。

#### 卡片固定区

无辅助区：主文本最多显示 23 个英文字符，或 16 个中文字。副文本最多显示 28 个英文字符，或 19 个中文字。

有辅助区：主文本最多显示 18 个英文字符，或 13 个中文字。副文本最多显示 22 个英文字符，或 15 个中文字。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/TU3-D3M9SviFNBPuOT4NqA/zh-cn_image_0000001928187390.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=1DD649E2331271E39E6032619B3F7065CC2A98C0472BEAC97E4CAC32829E27FA)

#### 卡片扩展区

强调文本模板：辅助文本最多显示 20 个英文字符，或 13 个中文字。强调文本最多显示 7 个英文字符，或 9 个数字。

左右文本模板：主文本显示时间 HH:MM。辅助文本最多显示 8 个英文字符，或 5 个中文字。

赛事比分模板：辅助文本最多显示 8 个英文字符，或 5 个中文字。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/mHvqqsPpS5iqb-F7pd-_WA/zh-cn_image_0000001928028026.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=33E71D6483E6E2EF54E08E9D2C33EEF800091E597DDED8D39D44D01F1A2121E8)

#### 锁屏模板

**锁屏胶囊态**

无辅助区：主文本最多显示15个英文字符，或10个中文字，辅助文本最多显示18个英文字符，或12个中文字；支持跑马灯，超过后渐隐截断。

有辅助区：主文本最多显示11个英文字符，或8个中文字，辅助文本最多显示14个英文字符，或9个中文字；支持跑马灯，超过后渐隐截断。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/5rVuzvduT-6Eowe5NYZH4A/zh-cn_image_0000001955306721.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=CDF3AFD230CA1F66D22D5C0620E94B4D1E6C102CFCF66027B307FD891914EF0E)

**锁屏沉浸态**

1）卡片固定区

无辅助区：主文本最多显示 19 个英文字符，或 14个中文字。副文本最多显示 26个英文字符，或 17个中文字。

有辅助区：主文本最多显示 15 个英文字符，或 11 个中文字。副文本最多显示 21 个英文字符，或 14 个中文字。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/Bfp8mqYUR5mnJhtWXWqdFw/zh-cn_image_0000001955186925.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF9FFD258E968B0693ECC7E4AE3113903E5463BB250ED59A4CBDB66CE4E64EF1)

2）卡片扩展区

强调文本模板：辅助文本最多显示 20 个英文字符，或 13 个中文字。强调文本最多显示 7 个英文字符，或 9 个数字。

左右文本模板：主文本显示时间 HH:MM。辅助文本最多显示 8 个英文字符，或 5 个中文字。

赛事比分模板：辅助文本最多显示 8 个英文字符，或 5 个中文字。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/88Gtq_ooQh6a8L56OQN-Ug/zh-cn_image_0000001928187406.png?HW-CC-KV=V1&HW-CC-Date=20261205T121136Z&HW-CC-Expire=31536000000&HW-CC-Sign=5797903D2C5C7E9DAD176038BF0E2669622E76CAB21EDB0E640341908E44256F)

#### 设计模版和资源

应用可以基于实况窗通知样式模版自行更改符合应用自身场景的相关内容。

[HarmonyOS+实况通知样式模板.zip](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260526095257.62012034758537981391449287211949:50001231000000:2800:A12D5883BD347E694B49CE9E77F4FE3CB53F8BCA92E924A601A18BB4C7D3D1D9.zip?needInitFileName=true)（.sketch）
