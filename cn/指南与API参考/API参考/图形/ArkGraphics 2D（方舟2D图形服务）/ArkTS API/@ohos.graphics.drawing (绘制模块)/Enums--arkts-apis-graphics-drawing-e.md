---
title: "Enums"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-graphics-drawing-e
fileName: arkts-apis-graphics-drawing-e
lang: cn
section: "指南与API参考 > API参考 > 图形 > ArkGraphics 2D（方舟2D图形服务） > ArkTS API > @ohos.graphics.drawing (绘制模块)"
updated: "2026-11-30 07:15:34"
---
# Enums

- 本模块首批接口从API version 11开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。
- 本模块使用屏幕物理像素单位px。
- 本模块为单线程模型策略，需要调用方自行管理线程安全和上下文状态的切换。

#### BlendMode

混合模式枚举。混合模式会将两种颜色（源色、目标色）以特定的方式混合生成一种新的颜色，通常用于叠加、滤镜和遮罩等图形操作场景。混合操作会分别作用于红、绿、蓝三个颜色通道，采用相同的混合逻辑，而透明度（Alpha通道）则根据各模式的定义另行处理。

为简洁起见，我们使用以下缩写：

s : source 源的缩写；d : destination 目标的缩写；sa : source alpha 源透明度的缩写；da : destination alpha 目标透明度的缩写。

计算结果用如下缩写表示：

r : 如果4个通道（透明度、红、绿、蓝）的计算方式相同，用r表示。 ra : 如果只操作透明度通道，用ra表示。 rc : 如果操作3个颜色通道，用rc表示。

以黄色矩形为源图像，蓝色圆形为目标图像，各混合模式枚举生成的效果示意图请参考下表。

**系统能力：** SystemCapability.Graphics.Drawing

| 名称 | 值 | 说明 | 示意图 |
| --- | --- | --- | --- |
| CLEAR | 0 | 清除模式，r = 0，设置为全透明。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/renKBPM3SpmqEv4-IyC0lg/zh-cn_image_0000002797994594.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2E4683AD044382B975F4323EC0AF275090C6E17B96197EE4195A99A9E204EAB) |
| SRC | 1 | r = s，result的4个通道都等于source的4个通道，即结果等于源。使用源像素替换目标像素。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/ZcmCHckUROGPxXWuH5oYSw/zh-cn_image_0000002826634461.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF880FFC423A25C2A224BBD194A606C2957888A3B3AAB7673B940E49965B0091) |
| DST | 2 | r = d，result的4个通道都等于destination的4个通道，即结果等于目标。保持目标像素不变。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/se0w-zb6REyg6-sv19EoDw/zh-cn_image_0000002826514523.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=4346973730168ED925037D74306B72F5C1123C8F95352CB92B0A0985E23A5C07) |
| SRC_OVER | 3 | r = s + (1 - sa) * d，在目标像素上方绘制源像素，考虑源像素的透明度。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/SeHK3xRkRWuaNC9kPHVvEw/zh-cn_image_0000002798154528.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=991570B4DC32357ABF21BA64EA0D60313D9F506B95A40B23B5619D2095213C60) |
| DST_OVER | 4 | r = d + (1 - da) * s，在源像素上方绘制目标像素，考虑目标像素的透明度。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/vFB3SLrlRe6V-GiWLMyuMQ/zh-cn_image_0000002797994596.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=7952178F45663E5E193ED7C1923DAFCDBFE8016871DEF07AF27EA2FAECB23C02) |
| SRC_IN | 5 | r = s * da，仅保留源像素与目标不透明部分的交集。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/udDDJph7ShyrV1l4nmo9vw/zh-cn_image_0000002826634465.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=721F220363ACAACA4358DE045E7F8A8EBEE2B6E68A3D35790A178341256C2F45) |
| DST_IN | 6 | r = d * sa，仅保留目标像素与源不透明部分的交集。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/Wg8C-_7UQeyUWobNLa3quw/zh-cn_image_0000002826514525.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C004A0A8A4B2EC122C702700FFF2CB9A76ECDE3990F87994951063D4159F67D) |
| SRC_OUT | 7 | r = s * (1 - da)，保留源像素中不与目标重叠的部分。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/hLYAJdfUSmqa9IzoXgcJAg/zh-cn_image_0000002798154530.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=E6B9AFE3798E344A1F80F797FE8E4B4BEEC590A4DDD92A477FE9EBAE122788DE) |
| DST_OUT | 8 | r = d * (1 - sa)，保留目标像素中不与源重叠的部分。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/2PJqvzXiRcygA_ePIymHhg/zh-cn_image_0000002797994598.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=E17C00DBD44308D218572A462CC1A01A5FAA2E69A7121CAB633B9D6610E10D1C) |
| SRC_ATOP | 9 | r = s * da + d * (1 - sa)，源像素覆盖在目标像素上，仅在目标不透明部分显示源像素。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/-O08IxKDQ3KjIb8B_8B6Ag/zh-cn_image_0000002826634467.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=E167D4DF67282F017BD2F6AFC6EAAEC4B7F0D7F36E868B899D3D3010176E6359) |
| DST_ATOP | 10 | r = d * sa + s * (1 - da)，目标像素覆盖在源像素上，仅在源不透明部分显示目标像素。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/uR7P4417T5uSETVxTfIknw/zh-cn_image_0000002826514527.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=43F75A83755C37CE58BE8EC0F9AAAF286834050A556EF255A8467CCDF065632B) |
| XOR | 11 | r = s * (1 - da) + d * (1 - sa)，仅显示源像素和目标像素中不重叠的部分。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/zTq26S5fSrmoSMXeLePE6Q/zh-cn_image_0000002798154532.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=34D6DA799170944FEF3EBAD06ADE1900EC6C7375340C6155F259E89A371E03E5) |
| PLUS | 12 | r = min(s + d, 1)，源和目标像素的颜色值相加。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/W_HFCptsT_OXXyp4mhzuZw/zh-cn_image_0000002797994600.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE2696F6247010BA92BCFB169227066D225E5FE37B44C7ED158F10647482E498) |
| MODULATE | 13 | r = s * d，源和目标像素的颜色值相乘。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/OEg1QTfET6y5NEFc4G74yA/zh-cn_image_0000002826634469.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=C59E97329C17752694C08C6526399980D5920B9B8BB446F54FCB40C5F059192C) |
| SCREEN | 14 | 滤色模式，r = s + d - s * d，反转源和目标像素的颜色值，相乘后再反转，结果通常更亮。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/zjBwWsDBScOUJ8ZDKZHXcg/zh-cn_image_0000002826514529.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=111FA4B3F529A725AC36DFD96A0E580A3A8203B2E871446A03F169F3D3285855) |
| OVERLAY | 15 | 叠加模式，根据目标像素的亮度，选择性地应用MULTIPLY或SCREEN模式，增强对比度。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/DPZYdlXxQzCME8bTz0s8Dw/zh-cn_image_0000002798154534.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=9ADF15BA98628EB65794A97875DBA28936D8E9BB3CFFB3DAD5DCCA4D3A84934F) |
| DARKEN | 16 | 变暗模式，rc = s + d - max(s * da, d * sa), ra = s + (1 - sa) * d，取源和目标像素中较暗的颜色值。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/9IfHDysIR0SJ75_OopO-Ww/zh-cn_image_0000002797994602.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=D31997A7CD26CE79680E57D03B69E7EB31A2B5613F6752D884A57DBE6527F071) |
| LIGHTEN | 17 | 变亮模式，rc = s + d - min(s * da, d * sa), ra = s + (1 - sa) * d，取源和目标像素中较亮的颜色值。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/Sy6hzkMRRjm5yr1_WhJlvQ/zh-cn_image_0000002826634471.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=9A716F384AFF1F25CEABE8CB5E06396BDA422798428825492E4ED26D030EFE84) |
| COLOR_DODGE | 18 | 颜色减淡模式，通过减小对比度使目标像素变亮以反映源像素。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/r3MJAhlaSx2LMGEqehmEtg/zh-cn_image_0000002826514531.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=64ACD065F20CFF019021DB8FED01672BE52385D8E6B422DBC57F273F5B1638D0) |
| COLOR_BURN | 19 | 颜色加深模式，通过增加对比度使目标像素变暗以反映源像素。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/JrDJ_c94QomOf7J6lmycHA/zh-cn_image_0000002798154536.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=09DA513433E24ACCB60A0A5896ABE79021735F2514A550016E1A096AE8CC4AD8) |
| HARD_LIGHT | 20 | 强光模式，根据源像素的亮度，选择性地应用MULTIPLY或SCREEN模式。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/6uDzar5RQ1aS8lyPoeGZqw/zh-cn_image_0000002797994604.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B13F41F9E573DF82AD4076D7A60F671BF8BEE6FF258826A12FD34E25ED2AC0C) |
| SOFT_LIGHT | 21 | 柔光模式，根据源像素的亮度，柔和地变亮或变暗目标像素。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/YgIGKZYyQ8-Y-TLyNtFAuA/zh-cn_image_0000002826634473.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE5E7849FE1D923AC97CFA7A239924EB2AF8B12FB18637EF6E49C9DFFAB6E601) |
| DIFFERENCE | 22 | 差值模式，rc = s + d - 2 * (min(s * da, d * sa)), ra = s + (1 - sa) * d，计算源和目标像素颜色值的差异。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/YTS5RqtBR1C1vUimC6b7UQ/zh-cn_image_0000002826514533.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=AED599B165E2C132219B70505141903522583664A7BE45C5FEB3EE3E1659454B) |
| EXCLUSION | 23 | 排除模式，rc = s + d - 2 * (s * d), ra = s + (1 - sa) * d，类似于DIFFERENCE，但对比度较低。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/BoTKjR82S7aEwycVQqqQgw/zh-cn_image_0000002798154538.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=78B2CBC5BCB8BF5D09E39ED108C3407BE716BCF936E7AB7F1C642185409921B8) |
| MULTIPLY | 24 | 正片叠底，r = s * (1 - da) + d * (1 - sa) + s * d，源和目标像素的颜色值相乘，结果通常更暗。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/BWGtY9KEQiOU5V8QimImew/zh-cn_image_0000002797994606.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=D42DF7E1F5B159D4245C3CFEF515FA52EBD6435B5BA23DC9227361909CF46DD5) |
| HUE | 25 | 色相模式，使用源像素的色相，目标像素的饱和度和亮度。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/XtNcmYwGRBuHraBX0D5xBA/zh-cn_image_0000002826634475.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=3013C72FC38117E8AB2FF49740BC7FF0FC29D741E8849219DFFC77CFA204216F) |
| SATURATION | 26 | 饱和度模式，使用源像素的饱和度，目标像素的色相和亮度。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/FUSHpIHFQzagzkxaEo2CgQ/zh-cn_image_0000002826514535.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5742DE092B725F29C0540D3D51E5F0C1C7E24FAA813E9486F959E78450365CD) |
| COLOR | 27 | 颜色模式，使用源像素的色相和饱和度，目标像素的亮度。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/2LjLPaJrQru5ZehnHWRpKQ/zh-cn_image_0000002798154540.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=562E3279912C0DDEF86D3D08CA82B57505AC75DC6FF3972963771F11BD21733A) |
| LUMINOSITY | 28 | 亮度模式，使用源像素的亮度，目标像素的色相和饱和度。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/VBn9AeQKSeCTPzxT3CkO-A/zh-cn_image_0000002797994608.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=66A9169920FA0E6E3171246D265C13202DB97D594DA5B96D5A2866A0641B224B) |

#### PathMeasureMatrixFlags12+

路径测量中的矩阵信息维度枚举，常用于控制物体沿路径移动的动画场景。位置矩阵包含路径上某点的坐标平移信息；切线矩阵包含路径上某点切线方向的旋转变换信息；位置和切线矩阵同时包含位置和切线信息，提供完整的路径几何信息。

**系统能力：** SystemCapability.Graphics.Drawing

| 名称 | 值 | 说明 |
| --- | --- | --- |
| GET_POSITION_MATRIX | 0 | 获取位置信息对应的矩阵。 |
| GET_TANGENT_MATRIX | 1 | 获取切线信息对应的矩阵。 |
| GET_POSITION_AND_TANGENT_MATRIX | 2 | 获取位置和切线信息对应的矩阵。 |

#### SrcRectConstraint12+

源矩形区域约束类型枚举，用于在画布绘制图像时指定是否将采样范围（图像像素读取范围）限制在源矩形区域内。

**系统能力：** SystemCapability.Graphics.Drawing

| 名称 | 值 | 说明 |
| --- | --- | --- |
| STRICT | 0 | 严格限制采样范围在源矩形区域内，速度较慢。 |
| FAST | 1 | 允许采样范围超出源矩形范围，速度较快。 |

#### ShadowFlag12+

控制阴影绘制行为的枚举。

**系统能力：** SystemCapability.Graphics.Drawing

| 名称 | 值 | 说明 |
| --- | --- | --- |
| NONE | 0 | 不使用任何阴影处理选项。 |
| TRANSPARENT_OCCLUDER | 1 | 遮挡物是半透明的。 |
| GEOMETRIC_ONLY | 2 | 仅使用几何阴影效果。 |
| ALL | 3 | 使用所有可用的阴影处理选项，以生成组合阴影效果，包括半透明遮挡和几何阴影效果。 |

#### PathOp12+

路径操作类型枚举，可用于合并或裁剪路径等功能。

**系统能力：** SystemCapability.Graphics.Drawing

| 名称 | 值 | 说明 |
| --- | --- | --- |
| DIFFERENCE | 0 | 差集操作，保留第一条路径中不与第二条路径重叠的区域。适用于需要从路径中减去某些区域的场景。 |
| INTERSECT | 1 | 交集操作，保留两条路径重叠的区域。适用于需要获取路径交集部分的场景。 |
| UNION | 2 | 并集操作，合并两条路径的所有区域。适用于需要合并多个路径的场景。 |
| XOR | 3 | 异或操作，保留两条路径不重叠的区域。适用于需要获取路径非重叠部分的场景。 |
| REVERSE_DIFFERENCE | 4 | 反向差集操作，保留第二条路径中不与第一条路径重叠的区域。适用于需要反向减去路径的场景。 |

#### PathIteratorVerb18+

迭代器包含的路径操作类型枚举，可用于读取path的操作指令。常用于路径分析、路径转换、路径动画等需要解析路径构成的场景。

**系统能力：** SystemCapability.Graphics.Drawing

| 名称 | 值 | 说明 |
| --- | --- | --- |
| MOVE | 0 | 设置起始点。 |
| LINE | 1 | 添加线段。 |
| QUAD | 2 | 添加二阶贝塞尔圆滑曲线。 |
| CONIC | 3 | 添加圆锥曲线。 |
| CUBIC | 4 | 添加三阶贝塞尔圆滑曲线。 |
| CLOSE | 5 | 路径闭合。 |
| DONE | CLOSE + 1 | 路径设置完成。 |

#### TextEncoding

文本的编码类型枚举。

**元服务API：** 从API version 22开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.Graphics.Drawing

| 名称 | 值 | 说明 |
| --- | --- | --- |
| TEXT_ENCODING_UTF8 | 0 | UTF-8或ASCII编码，UTF-8使用1-4个字节表示字符，ASCII使用1个字节表示字符。 |
| TEXT_ENCODING_UTF16 | 1 | 使用2个字节表示大部分Unicode。 |
| TEXT_ENCODING_UTF32 | 2 | 使用4个字节表示全部Unicode。 |
| TEXT_ENCODING_GLYPH_ID | 3 | 使用2个字节表示glyph index。 |

#### ClipOp12+

画布裁剪方式的枚举。

**系统能力：** SystemCapability.Graphics.Drawing

| 名称 | 值 | 说明 | 示意图 |
| --- | --- | --- | --- |
| DIFFERENCE | 0 | 将指定区域裁剪（取差集）。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/ROmKpcV4QiSSqIuleU4y0Q/zh-cn_image_0000002826634477.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=04C0854B00EDDB47ABF82A93E625AA03F44D19DFEE487CE3BE2FDA662644F0D2) |
| INTERSECT | 1 | 将指定区域保留（取交集）。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/SA63FawyTSKo6nCjmaAtdw/zh-cn_image_0000002826514537.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=73BDC0739B7DE6DBA289D49FA732B87D8AE8F96C17EBF0FF5327E6D1B67D8BD8) |

示意图展示了以INTERSECT方式裁剪一个矩形后，使用不同枚举值继续裁剪一个圆形的结果，绿色区域为最终的裁剪区域。

#### FilterMode12+

过滤模式枚举。

**系统能力：** SystemCapability.Graphics.Drawing

| 名称 | 值 | 说明 |
| --- | --- | --- |
| FILTER_MODE_NEAREST | 0 | 邻近过滤模式，使用最近的像素点进行采样。 |
| FILTER_MODE_LINEAR | 1 | 线性过滤模式，使用周围像素点的加权平均值进行采样。 |

#### PathDirection12+

添加闭合轮廓方向的枚举。

**系统能力：** SystemCapability.Graphics.Drawing

| 名称 | 值 | 说明 |
| --- | --- | --- |
| CLOCKWISE | 0 | 顺时针方向添加闭合轮廓。 |
| COUNTER_CLOCKWISE | 1 | 逆时针方向添加闭合轮廓。 |

#### PathFillType12+

定义路径的填充类型枚举。

**系统能力：** SystemCapability.Graphics.Drawing

| 名称 | 值 | 说明 |
| --- | --- | --- |
| WINDING | 0 | 绘制区域中的任意一点，向任意方向射出一条射线，对于射线和路径的所有交点，初始计数为0，遇到每个顺时针的交点（路径从射线的左边向右穿过），计数加1，遇到每个逆时针的交点（路径从射线的右边向左穿过），计数减1，若最终的计数结果不为0，则认为这个点在路径内部，需要被涂色；若计数为0则不被涂色。 |
| EVEN_ODD | 1 | 绘制区域中的任意一点，向任意方向射出一条射线，若这条射线和路径相交的次数是奇数，则这个点被认为在路径内部，需要被涂色；若是偶数则不被涂色。 |
| INVERSE_WINDING | 2 | WINDING涂色规则取反。若最终的计数结果不为0，则认为这个点在路径内部，不涂色；若计数为0则涂色。 |
| INVERSE_EVEN_ODD | 3 | EVEN_ODD涂色规则取反。若这条射线和路径相交的次数是奇数，则这个点被认为在路径内部，不涂色；若是偶数则需要被涂色。 |

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/DvD5ue5XR4a-kZZaqDTx0g/zh-cn_image_0000002798154542.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=691B164B6FC10EFB280F8FA5FC1C00BA3B046348EE3D751FFC44AF9DCCCE3018)

如图所示圆环为路径，箭头指示路径的方向，p为区域内任意一点，蓝色线条为点p出发的射线，黑色箭头所指为对应填充规则下使用蓝色填充路径的结果。WINDING填充规则下，射线与路径的交点计数为2，不为0，点p被涂色；EVEN_ODD填充规则下，射线与路径的相交次数为2，是偶数，点p不被涂色。

#### PointMode12+

绘制点数组的方式的枚举。

**系统能力：** SystemCapability.Graphics.Drawing

| 名称 | 值 | 说明 |
| --- | --- | --- |
| POINTS | 0 | 分别绘制每个点。 |
| LINES | 1 | 将每对点绘制为线段。 |
| POLYGON | 2 | 将点阵列绘制为开放多边形。 |

#### FontEdging12+

字型边缘效果类型枚举。

FontEdging不支持位图字体（如点阵字体、emoji等）。

**元服务API：** 从API version 22开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.Graphics.Drawing

| 名称 | 值 | 说明 |
| --- | --- | --- |
| ALIAS | 0 | 无抗锯齿处理。 |
| ANTI_ALIAS | 1 | 使用抗锯齿来平滑字型边缘。 |
| SUBPIXEL_ANTI_ALIAS | 2 | 使用次像素级别的抗锯齿平滑字型边缘，可以获得更平滑的字型渲染效果。 |

#### FontHinting12+

字型轮廓效果类型枚举。

**元服务API：** 从API version 22开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.Graphics.Drawing

| 名称 | 值 | 说明 |
| --- | --- | --- |
| NONE | 0 | 不修改字型轮廓。 |
| SLIGHT | 1 | 最小限度修改字型轮廓以改善对比度。 |
| NORMAL | 2 | 修改字型轮廓以提高对比度。 |
| FULL | 3 | 修改字型轮廓以获得最大对比度。 |

#### FontMetricsFlags12+

字体度量标志枚举，指示字体度量中的各字段数据是否有效。常用于精确文本布局、自定义文本渲染等需要获取字体详细度量信息的场景。

**元服务API：** 从API version 22开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.Graphics.Drawing

| 名称 | 值 | 说明 |
| --- | --- | --- |
| UNDERLINE_THICKNESS_VALID | 1 << 0 | 表示[FontMetrics](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-graphics-drawing-i#fontmetrics)结构中的underlineThickness（下划线厚度）字段有效。 |
| UNDERLINE_POSITION_VALID | 1 << 1 | 表示[FontMetrics](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-graphics-drawing-i#fontmetrics)结构中的underlinePosition（下划线位置）字段有效。 |
| STRIKETHROUGH_THICKNESS_VALID | 1 << 2 | 表示[FontMetrics](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-graphics-drawing-i#fontmetrics)结构中的strikethroughThickness（删除线厚度）字段有效。 |
| STRIKETHROUGH_POSITION_VALID | 1 << 3 | 表示[FontMetrics](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-graphics-drawing-i#fontmetrics)结构中的strikethroughPosition（删除线位置）字段有效。 |
| BOUNDS_INVALID | 1 << 4 | 表示[FontMetrics](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-graphics-drawing-i#fontmetrics)结构中的边界度量值（如top、bottom、xMin、xMax）无效。 |

#### RectType12+

定义填充网格的矩形类型的枚举，用于在图像分割绘制时指定各个矩形区域的填充方式。仅在[Lattice](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-graphics-drawing-lattice)中使用。

**系统能力：** SystemCapability.Graphics.Drawing

| 名称 | 值 | 说明 |
| --- | --- | --- |
| DEFAULT | 0 | 将图像绘制到矩形网格中。 |
| TRANSPARENT | 1 | 将矩形网格设置为透明的。 |
| FIXEDCOLOR | 2 | 将[Lattice](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-graphics-drawing-lattice)中fColors数组的颜色绘制到矩形网格中。 |

#### PathDashStyle18+

路径效果的绘制样式枚举。

**系统能力：** SystemCapability.Graphics.Drawing

| 名称 | 值 | 说明 |
| --- | --- | --- |
| TRANSLATE | 0 | 不会随着路径旋转，只会平移。 |
| ROTATE | 1 | 随着路径的旋转而旋转。 |
| MORPH | 2 | 随着路径的旋转而旋转，并在转折处进行拉伸或压缩等操作以增加平滑度。 |

#### TileMode12+

着色器效果平铺模式的枚举。

**系统能力：** SystemCapability.Graphics.Drawing

| 名称 | 值 | 说明 |
| --- | --- | --- |
| CLAMP | 0 | 如果着色器效果超出其原始边界，剩余区域使用着色器的边缘颜色填充。 |
| REPEAT | 1 | 在水平和垂直方向上重复着色器效果。 |
| MIRROR | 2 | 在水平和垂直方向上重复着色器效果，交替镜像图像，以便相邻图像始终接合。 |
| DECAL | 3 | 仅在其原始边界内渲染着色器效果。 |

#### JoinStyle12+

定义线条转角样式的枚举，即画笔在绘制折线段时，在折线转角处的样式。

**系统能力：** SystemCapability.Graphics.Drawing

| 名称 | 值 | 说明 | 示意图 |
| --- | --- | --- | --- |
| MITER_JOIN | 0 | 转角类型为尖角，如果折线角度比较小，则尖角会很长，需要使用限制值（miter limit）进行限制。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/R1E2YPX7SqS7wNaFiHv07g/zh-cn_image_0000002797994610.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E8AF67D34F7B5CE725077E660A8EFAA139E17BF707B4D3A5C19E39EA3D27658) |
| ROUND_JOIN | 1 | 转角类型为圆头。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/eFceBBygRYeMjpRmsy3SOw/zh-cn_image_0000002826634479.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C69FD64C7AC3F07A31DFEF82E61CFB57BAF60BBA0077FC92AFE76151BDC58EC) |
| BEVEL_JOIN | 2 | 转角类型为平头。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/rVthlgTAS8yk1yieyx-WEA/zh-cn_image_0000002826514539.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=A03D1F8E9B2E2D7289A2496AC1C44966F83CA2387BF5AC9F9950B2D89F160CE5) |

#### CapStyle12+

定义线帽样式的枚举，即画笔在绘制线段时，在线段头尾端点的样式。

**系统能力：** SystemCapability.Graphics.Drawing

| 名称 | 值 | 说明 | 示意图 |
| --- | --- | --- | --- |
| FLAT_CAP | 0 | 没有线帽样式，线条头尾端点处横切。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/PNhoxVFXS1SdaUwOSr0Zzw/zh-cn_image_0000002798154544.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3885564581EFE6F8661BAB7B629F36B21030E6DA1028A3A78252C4440729E05) |
| SQUARE_CAP | 1 | 线帽的样式为方框，线条的头尾端点处多出一个方框，方框宽度和线段一样宽，高度是线段宽度的一半。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/doJFQEfgRJWNjMFWwgWF2w/zh-cn_image_0000002797994612.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D8D101C2BAEBCC0D67FCC8DA0F8EC7849148CEB54298ABF76688D5695CF4FF7) |
| ROUND_CAP | 2 | 线帽的样式为圆弧，线条的头尾端点处多出一个半圆弧，半圆的直径与线段宽度一致。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/qgCW66c8Q4ychPydrxbHyQ/zh-cn_image_0000002826634481.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=024D61B0FBAACBC6D86CB56331CEAA259ED4F858F99BC746DA5F1807A5C7EE97) |

#### BlurType12+

定义蒙版滤镜模糊中操作类型的枚举。蒙版用于定义图像的可绘制区域，滤镜用于应用模糊等视觉效果。该枚举控制模糊效果如何应用到蒙版定义的区域内。

**系统能力：** SystemCapability.Graphics.Drawing

| 名称 | 值 | 说明 | 示意图 |
| --- | --- | --- | --- |
| NORMAL | 0 | 全面模糊，外圈边缘和内部实体一起模糊。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/OxfyWzBpTVm4G1Cj3oW6FQ/zh-cn_image_0000002826514541.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=B575CAB0FE7AE5F7B91F2B2BEA5C84F2BB3FED0296316D8F9D96E93B7CE97F6C) |
| SOLID | 1 | 内部实体不变，只模糊外圈边缘部分。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/KJgLOXd1Si-cAjoNjuJ5Bw/zh-cn_image_0000002798154546.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=C6A70537AAA2FD0994AD6BCBAFF0611C33E5C2F51C98BE733057474C072A5C59) |
| OUTER | 2 | 只有外圈边缘模糊，内部实体完全透明。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/ZwxfaJ6HTUuQpQUVZruMjQ/zh-cn_image_0000002797994614.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C2E318661CF15EA0104F3ECE3196DA8F6BBF96AE03C6A3D4AFCCA8FCE79CE38) |
| INNER | 3 | 只有内部实体模糊，外圈边缘清晰。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/aQdoryq2Tj2XkeqTQ9q0OA/zh-cn_image_0000002826634483.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=0BAE781D398D6A5CC95A5A03725A0169F0EE51104183883C76A31C5A632483CB) |

#### ScaleToFit12+

源矩形到目标矩形的缩放方式枚举。

**系统能力：** SystemCapability.Graphics.Drawing

| 名称 | 值 | 说明 |
| --- | --- | --- |
| FILL_SCALE_TO_FIT | 0 | 将源矩形缩放以填充满整个目标矩形，可能会改变源矩形的长宽比。 |
| START_SCALE_TO_FIT | 1 | 保持源矩形的长宽比进行缩放，并对齐到目标矩形的左上方。 |
| CENTER_SCALE_TO_FIT | 2 | 保持源矩形的长宽比进行缩放，并居中对齐到目标矩形。 |
| END_SCALE_TO_FIT | 3 | 保持源矩形的长宽比进行缩放，并对齐到目标矩形的右下方。 |

#### RegionOp12+

两个区域合并时的操作的枚举。常用于图形编辑、裁剪区域计算等需要组合多个区域的场景。

**系统能力：** SystemCapability.Graphics.Drawing

| 名称 | 值 | 说明 | 示意图 |
| --- | --- | --- | --- |
| DIFFERENCE | 0 | 两个区域的相减操作，从第一个区域中减去第二个区域。适用于需要裁剪掉特定区域的场景。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/tVZaPMAtRj2oGcPJHy4e5Q/zh-cn_image_0000002826514543.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=4CE772366683DA4607B5927E4345E8B361BD025548054813A7EF04CE99430C58) |
| INTERSECT | 1 | 两个区域的相交操作，保留两个区域重叠的部分。适用于需要获取公共区域的场景。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/PkLPmWEVQNu03yaS4ZWe5w/zh-cn_image_0000002798154548.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5873945A8CC73FED03A146FEEE49D69A32C3D87C22038E184D5876E136FED43) |
| UNION | 2 | 两个区域的联合操作，合并两个区域的所有部分。适用于需要合并区域的场景。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/n6kdec0jRWOVuHBHt1z2jg/zh-cn_image_0000002797994616.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F698DC4C7BDADBBAE756959F79AB66F92CA54704F69AAF49C126800DCF19768) |
| XOR | 3 | 两个区域的异或操作，保留两个区域不重叠的部分。适用于需要获取非重叠区域的场景。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/24N3jfNyTgWuGH5sQja0Bg/zh-cn_image_0000002826634485.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=E57A2A71D69E078A36F01DEAEFB895341CF66CCEE13509F71015FF255C6617AF) |
| REVERSE_DIFFERENCE | 4 | 两个区域的反向相减操作，从第二个区域中减去第一个区域。适用于需要反向裁剪的场景。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/H0H3DRkMQySFlCID4iT3CQ/zh-cn_image_0000002826514545.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=AF6C40243AE1837BA1AA34753671E24CA08BE14CE322B656DA9E25DB347503F7) |
| REPLACE | 5 | 两个区域替换操作，用第二个区域完全替换第一个区域。适用于需要完全覆盖的场景。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/4YIZqNI9SpCg8F8IK685VQ/zh-cn_image_0000002798154550.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2CC53B695023C79830C385A9CE801CA44A7FEBFE189BDC9B71DE240DE796641) |

示意图展示了一个以红色区域为基础，使用不同枚举值与另一个蓝色区域合并后获得的结果，其中绿色区域为最终得到的区域。

#### CornerPos12+

圆角位置枚举。

**系统能力：** SystemCapability.Graphics.Drawing

| 名称 | 值 | 说明 |
| --- | --- | --- |
| TOP_LEFT_POS | 0 | 左上角圆角位置。 |
| TOP_RIGHT_POS | 1 | 右上角圆角位置。 |
| BOTTOM_RIGHT_POS | 2 | 右下角圆角位置。 |
| BOTTOM_LEFT_POS | 3 | 左下角圆角位置。 |

#### VertexMode23+

顶点绘制的连接方式枚举。

**系统能力：** SystemCapability.Graphics.Drawing

| 名称 | 值 | 说明 | 示意图 |
| --- | --- | --- | --- |
| TRIANGLES_VERTEXMODE | 0 | 顶点按顺序每三个一组，分别构成独立的三角形。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/7IFlfMkYRmG0_4oPqPKMgg/zh-cn_image_0000002797994618.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=164AB6E30F1C890026BFC44D1BC6A60A507F8CAE7B54777505A4B74FA8ABC325) |
| TRIANGLESSTRIP_VERTEXMODE | 1 | 连续的三角形共享一条边，对于连续表面效率高。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/eB9VGGBPSn6xR_yzvjbkBg/zh-cn_image_0000002826634487.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=428926C0A8EDF65096E5B5EFF87C109D36F3B420615E7603F72C8468F668368D) |
| TRIANGLESFAN_VERTEXMODE | 2 | 所有三角形共享一个顶点。适用于绘制圆形/扇形的场景。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/F_D26YMaSAae8nB6eNvQTA/zh-cn_image_0000002826514549.png?HW-CC-KV=V1&HW-CC-Date=20261205T121308Z&HW-CC-Expire=31536000000&HW-CC-Sign=E643483A3390EA507D627D12ED7E6D59D477C1D55A4D905B787EFEC4BE325094) |
