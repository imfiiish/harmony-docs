---
title: "HarmonyOS Symbol"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/system-icons-0000001929854962
fileName: system-icons-0000001929854962
lang: cn
section: "设计 > 应用设计 > 通用设计基础 > 视觉风格"
updated: "2026-07-14 01:58:51"
---
# HarmonyOS Symbol

#### HarmonyOS Symbol

HarmonyOS Symbol 代表了 HarmonyOS 系统图标设计的一次重要演进。它通过简化的图形和直观的语义表达，不仅易于识别，同时融入了更多年轻化的设计理念，使得整体的视觉风格更加年轻和时尚。同时 HarmonyOS Symbol 还具备了字体属性，使其能够与系统字体无缝对接，确保了文本与图标的排版一致性。此外，它能够根据文本的粗细变化进行智能适配，确保了在不同文本粗细下，图标能够灵活适应，保持视觉的连贯性和一致性。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/Td-JJgEETlKd6nTp6NDAbw/zh-cn_image_0000001957013613.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=B38CD7707223D14AB4D846C8013F4799977C345DBD03DB45AA0F3D05FAF3BAFA)

#### 字体属性

HarmonyOS Symbol 具备字体的属性，与文本混排时可以很好地与字体基线对齐。同时，它支持粗细无极变化，允许开发者根据具体的设计需求，选择适合的图标粗细，以确保图标在不同使用场景下的风格一致性和视觉协调性。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/4Amm78mHS4SzBzX7u2tFgg/zh-cn_image_0000001957093793.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D844A1DF1E197309FDA9CF4C6C234FA9785111C1E305CD997E66063FFB10E57)

#### 颜色渲染

HarmonyOS Symbol 的设计采用了灵活的分层结构，确保图标在不同场景下的视觉一致性。图标的每个图层都可以独立设置颜色和不透明度，提供了高度的个性化定制能力，以实现个性化的 UI 设计效果。

**渲染策略：单色 (SINGLE)**

可生效用户指定的一种颜色，当输入多个颜色时仅生效第一个颜色。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/iJSITOPIQhygpUWTkdTydg/zh-cn_image_0000001930014342.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=16D40EACBC06151C8986C7ADDCEC478FBCAEFDCC66B2FBF80D0BDDFB6D885311)

**渲染策略：分层 (MULTIPLE_OPACITY)**

默认为黑色，可以设置一个颜色。当用户设置多个颜色时，仅生效第一个颜色。不透明度与图层相关，第一层 100%、第二层 50%。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/aZILFPqjQfe-v1HJY9YC6Q/zh-cn_image_0000001929854966.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=631FC64E068265996E4EE081CF1D672363E73B02BC8403A55BB7A2E26B214E18)

**渲染策略：多色 (MULTIPLE_COLOR)**

可生效用户指定的两种颜色，当用户只设置一个颜色时，修改第一层颜色，其他颜色保持默认颜色。颜色设置顺序与图标分层顺序匹配，当颜色数量大于图标分层时，多余的颜色不生效。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/6f8Oy7DnQn-kFq7aXoHOoQ/zh-cn_image_0000001957013617.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=0653A5FEE2B7FB67819146581D2A4E8BF1C918F2C2273F1F6B0874DE3B59266C)

#### 动效策略

HarmonyOS Symbol 超越了传统的静态图标功能，集成了 7 种动态效果。开发者可以将这些动画效果与用户操作紧密结合，例如点击、长按、输入和数据传输等，使 HarmonyOS Symbol 成为互动性强的组件。动画的响应性为用户提供了直观的反馈，有效增强了交互体验。

HarmonyOS Symbol 支持 9 种动效策略，分别为出现、消失、弹跳 、缩放 、替换、快速替换、脉冲、可变颜色、禁用，其中默认为无动效策略。

|  |
| --- |
| 消失 |
|  |
| 出现 |
|  |
| 替换 |
|  |
| 快速替换 |
|  |
| 禁用 |
|  |
| 可变颜色 |
|  |
| 弹跳 |
|  |
| 缩小 |
|  |
| 脉冲 |
|  |

#### 如何使用

HarmonyOS 图标符号是系统内置的一套图标资源库。开发者可以通过图标的资源名称，利用 Symbol 组件高效索引并使用相应的图标。使用 HarmonyOS Symbol ，开发者不仅可以轻松地通过图标名称引用图标资源，从而简化开发流程。还能够确保其应用程序在视觉上与系统的设计风格保持一致，从而提升用户界面的专业性和准确性。

#### 查询图标

模块开发可以通过图标的资源名称来索引，从而从资源框架中获取相应的图标。例如，如果要使用 “加号” 图标，就需要从 Symbol 网站上找到该图标，并标注其 Symbol name ID 为 plus 。通过 Symbol 图标网站，你可以轻松查看到 Symbol 图标的资源名称。

图标的命名是依据其形状进行描述的。图标名称请查阅 [HarmonyOS Symbol 图标库](https://developer.huawei.com/consumer/cn/design/harmonyos-symbol/)。

#### 属性标注

Symbol 图标支持与字体样式一致的属性，包括但不限于大小 (font size)、粗细 (font weight)。此外，Symbol 图标还支持自定义的颜色渲染策略和动效策略，以实现更加丰富静态和动态的视觉效果。

**SymbolGlyph**

SymbolGlyph 组件则适用于独立图标的展示。开发者可以为图标设置字号大小和字体粗细，此外，SymbolGlyph 组件还支持自定义颜色渲染策略，允许开发者根据应用的主题或用户偏好调整图标颜色。同时，组件还支持动效策略，使得图标在用户交互时能够展现出生动的动画效果。

在默认情况下，Symbol 图标的尺寸与其字号大小保持一致，例如，设定为 24vp 的字号，其图标的宽高也将为 24*24vp。这样的设计确保了图标与字体在视觉上的和谐统一。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/cyBNocfFSz-Yl5LZ8MaQwA/zh-cn_image_0000001987674953.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=38D4E74109CD6216E0D1944B77AEDAEFAD2B8861F0269A29FD12028E98F70782)

在底部页签控件中使用 SymbolGlyph 组件时，可以充分利用 Symbol 的分层颜色样式，为每个页签提供独特的视觉识别。当用户点击页签进行切换时，可以使用 Symbol 的通用动效——弹跳效果，增强用户操作的反馈和愉悦感。

开发指南请参阅 [SymbolGlyph 开发指导文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-symbolglyph)。

**SymbolSpan**

SymbolSpan 组件专为图标与文本混排的使用场景设计，它能够与文本共享相同的样式属性，包括基线对齐、字号大小和字体粗细。这种设计确保了图标与文本在视觉上的一致性和协调性，使得混排内容更加协调。

当图标的粗细属性设置为 “fp”(font-pixels) 时，它将自动与系统字体的大小同步调整，实现图标与文本的视觉统一，从而实现更加灵活和适应性强的界面设计。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/WYSMk0GiRZi5f05mExTzBg/zh-cn_image_0000001930014354.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=78B0D4F3FF21942B08F2A70B036A511D5FF4ED423D1909A1E56232A4E3351629)

开发指南请参阅 [SymbolSpan 开发指导文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-symbolspan)。

#### 图标设计

HarmonyOS系统图标追求精致简约、独特考究的设计原则，主要运用几何型塑造图形，精简线条的结构，精准把握比例关系。在造型和隐喻上增加年轻化的设计语言，使整体风格更加年轻时尚。避免尖锐直角的使用，在情感表达上给用户传递出亲近、友好的视觉体验。

#### 基础图标设计原则

为保障图标体量一致性，可参考标准网格布局进行绘制，确保所有图标在统一尺寸、比例和视觉风格上保持一致，同时遵循清晰的像素对齐和简洁的设计原则，以提升整体识别性和适应性。

**图标大小**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/N7U_gGmMS1ar069JfoRXPQ/zh-cn_image_0000002360102090.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=767B507C8F24EAF04662D99198EC38CA56A8087B7924F350AD218409D556BB3F)

标准图标为24*24vp，图标主题物应保留在蓝色区间内（22*22vp)，网格布局主要作用为体量参考，部分图标可根据图形体量感突破网格界限。

**图标形状**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/BwbBcVILQLCfssz3VGvYeg/zh-cn_image_0000002393742233.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=4FAFCD83F570090D02977A5E4AF1AE006A5AA4FACD5603DEAE8F4F55744EBFE4)

**图标细****节**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/unhcztrzRASGTHA19SWPsw/zh-cn_image_0000002395377793.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=A71EE8F8F5C9C104C308DC2E93724FDD67AC8E7911ACB9398EA3F1A7E35BFFAE)

**1.** 描边粗细：1.5vp ； **2.**终点样式：圆头 ； **3.**断口宽度：1.3vp ； **4.**外圆角：3vp ；内圆角：1.5vp

**复杂形状**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/v_RMJLW_QMW0-lZyHH5ymw/zh-cn_image_0000002395383117.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC41074B58E44E5A24F8C0EBD47EDC824961B376F8A0A1F16B6D27ED8A9E2CC1)

描边粗细为1.3vp

如果图标需要复杂的细节，可以进行细微调整以提高其可读性。这些调整称为视觉校正。任何视觉校正都应使用所有其他图标所基于的几何形状，而不会歪曲或扭曲这些形状。

有圆形底板组合需求，因而视觉重心呼应圆形，略微偏高。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/_bxknNY6T6ergCpo9G-2TQ/zh-cn_image_0000002395223737.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C49CF66CB539B13BBC9DBA929ABD5CE58D9FCB1F3772FAC3B451003589A5CD6)

右图外部实线为外框线条

导出样式：1.必须包含外框线条，作为字库化的大小标准 2.必须以 SVG 的格式导出。

#### 图标扩展一致性

**角标规则**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/BArbQGobTTOcQK3NODF-2g/zh-cn_image_0000002395386509.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=92B1A7599CB918ECFE2B4AAA4A79A5D5C1A5091B3DE6CCA1E4A9F11232DA57C5)

1. 表示物体状态，例如加、减、乘、除、对号等，通过圆形背板形式进行表达；

（角标是面性图形时，如设置、提醒铃铛、爱心等，无需添加圆形背板，但绘制标准需要遵循角标绘制规范大小8vp）

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/P6Tfq5DiTdCEdBjIPi2nDg/zh-cn_image_0000002361708674.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=68E5E5D933B52305CFF758924C3DD3A551762F74F8AF52E3FA26812017890D38)

2. 用于语意组合的两个图标组合，无需使用背板；

（语意组合表达含义较丰富，要根据主标与角标之间的关系进行绘制，无固定位置；若角标图形使用线性，去掉背板后较为单薄，需根据实际情况增加背板）

**切断规则**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/1-nn80sdSdG2kmQEAi-rsQ/zh-cn_image_0000002395231777.png?HW-CC-KV=V1&HW-CC-Date=20261205T121135Z&HW-CC-Expire=31536000000&HW-CC-Sign=5F56AB73C22CE2C82DB12A40CA74D82215ECBB8209BF03B4E1B602FCDF26775D)

1.切断效果：两边留白 ； 2. 端口宽度：1.3vp ； 3. 切断面应保持平直的被切效果 ；4. 斜线从左上至右下，角度为45度 ； 5. 根据图标视觉效果，等量切段。

附资源样例：

（1）[HMSymbol truetype 字体资源样例文件](https://gitcode.com/openharmony/global_system_resources/blob/master/fonts/HMSymbolVF.ttf)

（2）[HMSymbol json 图形分层资源样例文件](https://gitcode.com/openharmony/global_system_resources/blob/master/fonts/hm_symbol_config_next.json)
