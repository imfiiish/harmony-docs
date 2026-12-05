---
title: "SVG标签解析能力增强"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-image-svg2-capabilities
fileName: ts-image-svg2-capabilities
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > ArkTS组件 > 图片与视频"
updated: "2026-11-30 07:20:31"
---
# SVG标签解析能力增强

从API version 21开始，当Image组件的[supportSvg2](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-image#supportsvg221)属性设置为true时，将启用SVG标签解析能力增强功能，该增强功能主要包含SVG1.1规范中的以下功能。

- 易用性提升：SVG图源颜色默认解析格式从#ARGB变更为符合SVG标准规范的#RGBA；引用的URL类型进行严格校验；Image组件的[colorFilter](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-image#colorfilter9)属性对整个SVG图源生效；Image组件的[fillColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-image#fillcolor20)属性不对SVG图源中fill = 'none'的元素填充颜色。
- 仿射变换能力扩展：支持变换全局中心点可配置；支持rotate旋转的局部中心点；支持矩阵(matrix)转换方式；支持非法值的校验；裁剪路径内支持仿射变换操作；组合场景支持仿射变换操作。
- 解析能力扩展：[viewBox](#viewbox属性支持对齐和缩放规则可配置)属性支持对齐和缩放规则的自定义配置；支持裁剪路径单元的解析；支持渐变单元的解析；支持遮罩单元和遮罩内容单元的解析；支持图案单元和图案内容单元的解析；支持滤镜单元和原语单元解析。
- 显示效果扩展：分组标签g元素中透明度opacity对整个分组下的多层子元素生效；增强g标签内clip-path裁剪路径规则的处理；pattern增强平铺效果和偏移值处理；线性渐变和径向渐变增强平移和缩放效果；mask和filter的参数异常时默认效果变更。

#### SVG标签解析能力增强对SVG图源标签和属性的影响

启用增强的解析处理能力后，影响的SVG元素和属性说明如下：

| 元素 | 属性 | 说明 |
| --- | --- | --- |
| clipPath | clipPathUnits | clipPathUnits裁剪路径单元，指定裁剪路径的坐标系统基准。 clipPathUnits属性可取值： userSpaceOnUse（基于绝对坐标系）、objectBoundingBox（被应用元素的边框作为基准的坐标系）。 |
| filter | filterUnits primitiveUnits x y width height | filterUnits滤镜单元，定义滤镜效果（如模糊、阴影）的坐标和尺寸基准。 primitiveUnits滤镜原语单元，定义滤镜内元素效果的坐标和尺寸基准。 filterUnits和primitiveUnits两个属性均可取值： userSpaceOnUse（基于绝对坐标系）、objectBoundingBox（被应用元素的边框作为基准的坐标系）。 x：滤镜区域x轴偏移分量，默认值：-10% y：滤镜区域y轴偏移分量，默认值：-10% width：滤镜区域宽，默认值：120% height：滤镜区域高，默认值：120% |
| mask | maskUnits maskContentUnits x y width height | maskUnits遮罩单元，指定遮罩的坐标系统参考基准。 maskContentUnits遮罩内容单元，指定遮罩内元素的坐标系统参考基准。 maskUnits和maskContentUnits两个属性均可取值： userSpaceOnUse（基于绝对坐标系）、objectBoundingBox（被应用元素的边框作为基准的坐标系）。 x：遮罩区域x轴偏移分量，默认值：-10% y：遮罩区域y轴偏移分量，默认值：-10% width：遮罩区域宽，默认值：120% height：遮罩区域高，默认值：120% |
| radialGradient | gradientUnits | gradientUnits渐变单元，决定渐变（线性/径向）的坐标参考系。 gradientUnits属性可取值： userSpaceOnUse（基于绝对坐标系）、objectBoundingBox（被应用元素的边框作为基准的坐标系）。 |
| linearGradient | gradientUnits | gradientUnits渐变单元，决定渐变（线性/径向）的坐标参考系。 gradientUnits属性可取值： userSpaceOnUse（基于绝对坐标系）、objectBoundingBox（被应用元素的边框作为基准的坐标系）。 |
| pattern | patternUnits patternContentUnits | patternUnits图案单元，指定图案整体（<pattern>）的坐标系统参考基准。 patternContentUnits图案内容单元，指定图案内部元素的坐标系统参考基准。 patternUnits和patternContentUnits两个属性均可取值： userSpaceOnUse（基于绝对坐标系）、objectBoundingBox（被应用元素的边框作为基准的坐标系）。 |
| g | opacity clip-path | opacity透明度：对整个分组下的多层子元素生效，取值范围[0,1]，0表示完全透明，1表示完全不透明。超出范围时自动钳制到边界值。 clip-path裁剪路径：对整个分组下的多层子元素生效。 |
| 通用 | transform | 用于对SVG元素进行2D变换（如平移、旋转、缩放、倾斜等）。 translate(x, y)‌：沿X/Y轴平移元素。 ‌ rotate(angle, [cx], [cy])‌：旋转元素（可选参数指定旋转中心）。angle参数单位为deg（度）。 ‌scale(sx, [sy])‌：缩放元素（单参数时X/Y轴等比缩放）。 ‌skewX(angle)/skewY(angle)‌：沿X/Y轴倾斜元素。 ‌ matrix(a, b, c, d, e, f)‌：通过矩阵定义复杂变换。 |
| 通用 | transform-origin | 用于定义变换的基准点。需和[transform](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-transformation#transform)属性配合使用。 当配置transform-origin时，按照全局中心点（transform-origin）属性指定的坐标偏移(x,y)作为变换中心点进行仿射变换。 |

#### SVG易用性提升

SVG图源颜色默认解析格式从#ARGB变更为符合SVG标准规范的#RGBA；引用国际化资源标识（IRI）类型严格校验；调整Image组件的[colorFilter](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-image#colorfilter9)属性生效范围；调整Image组件的[fillColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-image#fillcolor20)属性生效范围。

#### 颜色解析格式变更

当Image组件的SVG图源使用十六进制格式的颜色时，颜色默认解析格式从#ARGB变更为符合SVG标准规范的#RGBA，涉及的SVG属性包括fill、stroke、stopColor、stop-color。

SVG图片最终显示效果受Image组件的objectFit参数值影响，为了确保SVG图形完整且正确的显示，文档中用例图片都配置了objectFit(ImageFit.Contain)，开发者需要根据实际显示效果正确配置[objectFit](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-multimedia-movingphotoview#objectfit)参数。

SVG图源属性设置8位十六进制格式的颜色时，示例图源和效果如下：

```
<svg width="200" height="200" xmlns="http://www.w3.org/2000/svg">
        <rect x="10" y="10" width="180" height="80" fill="#ff000030" />
</svg>
```

| 提升前 | 提升后 |
| --- | --- |
| 系统会把8位的十六进制颜色当#ARGB格式解析并显示。 例如fill="#ff000030"的矩形显示效果。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/AE4-Kky-TKmcc8epd7SLMQ/zh-cn_image_0000002797993820.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A3427651FF6C0F244FA4EF6B3EA2D64545B20A74C4C8108F7BAA4FAD455CEB0) | 系统会把8位的十六进制颜色当#RGBA格式解析并显示。 例如fill="#ff000030"的矩形显示效果。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/ZQV3FsqdTtKs7RzdzQ7Y-w/zh-cn_image_0000002826633691.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=66ECEC9EE4F913096D45B0EC02FE088466953026534F12EF8E5292535A5038D8) |

SVG图源属性设置7位十六进制格式的颜色时，示例图源和效果如下：

```
<svg width="200" height="200" xmlns="http://www.w3.org/2000/svg">
        <rect x="10" y="10" width="180" height="80" fill="#BB88990" />
</svg>
```

| 提升前 | 提升后 |
| --- | --- |
| 系统会把7位的十六进制颜色当#ARGB格式解析并显示。 例如fill="#BB88990"的矩形显示效果。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/hF86QjSzQ4eoZVWmexUkdw/zh-cn_image_0000002826513753.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B86B83FC3D0745A8CC6010D9D723EC35FB343AF34305F73C1D197675008E0E1) | 系统会把7位十六进制颜色解析成默认黑色并显示。 例如fill="#BB88990"的矩形显示效果。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/M0bp946cSTKikNMlhiqt4A/zh-cn_image_0000002798153756.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=1364A049003DC07F97F949942A1F20B24605A1DE58144D84D8BEA4F164C56F80) |

SVG图源属性设置4位十六进制格式的颜色时，示例图源和效果如下：

```
<svg width="200" height="200" xmlns="http://www.w3.org/2000/svg">
        <rect x="10" y="10" width="180" height="80" fill="#0000" />
</svg>
```

| 提升前 | 提升后 |
| --- | --- |
| 系统会把4位的十六进制颜色当#ARGB格式解析并显示。 例如fill="#0000"的矩形显示效果。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/gOQizubDRASVrH0df0iseg/zh-cn_image_0000002797993822.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4499DA415431EC4A2EAA7C320F73F34142EBA6F3F65CED29D1B7EDF11EB0216) | 系统会把4位的十六进制颜色当#RGBA解析并显示。 例如fill="#0000"的矩形显示效果（全透明）。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/l5H_1FdfRnGdKOjEjU83wg/zh-cn_image_0000002826633693.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=EFA6F7004CA468343A31CB401519A1345C6915A6861EF332CB1D0E4B6389E846) |

#### 引用国际化资源标识（IRI）类型严格校验

严格校验filter滤镜/clip-path裁剪路径/mask遮罩引用的URL类型，避免引用类型不匹配。

SVG图片最终显示效果受Image组件的objectFit参数值影响，为了确保SVG图形完整且正确的显示，文档中用例图片都配置了objectFit(ImageFit.Contain)，开发者需要根据实际显示效果正确配置objectFit参数。

| 提升前 | 提升后 |
| --- | --- |
| 滤镜/裁剪路径/遮罩引用的URL类型不匹配，导致错误的显示效果。 | 滤镜/裁剪路径/遮罩引用的URL类型不匹配时，不显示对应效果。 例如，mask、clipPath、filter、pattern、渐变等标签都有各自的id，filter、clip-path和mask属性绑定其它类型的标签id时，对应效果不生效。只有mask属性绑定mask标签id、clip-path属性绑定clipPath标签id和filter属性绑定filter标签id时，对应效果才生效。 |

当URL类型不匹配时，遮罩效果不生效，示例图源如下：

```
<svg width="200" height="100" xmlns="http://www.w3.org/2000/svg">
  <!-- 定义遮罩 -->
  <defs>
    <clipPath id="myClipPath">
      <circle cx="50" cy="50" r="40"/>
    </clipPath>
    <mask id="myMask">
      <rect x="0" y="0" width="100" height="100" fill="red"/>
    </mask>
  </defs>

  <!-- 使用遮罩 -->
  <rect x="10" y="10" width="180" height="80" fill="blue" mask="url(#myClipPath)"/>
</svg>
```

#### 调整colorFilter生效范围

Image组件的[colorFilter](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-image#colorfilter9)属性从只对stroke边框生效调整为对整个SVG图源生效。

SVG图片最终显示效果受Image组件的objectFit参数值影响，为了确保SVG图形完整且正确的显示，文档中用例图片都配置了objectFit(ImageFit.Contain)，开发者需要根据实际显示效果正确配置objectFit参数。

| 原始图源 | 提升前 | 提升后 |
| --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/WLZarYa8Q5mL-6YRF3xzRQ/zh-cn_image_0000002826513755.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=1AE400E4012F6B837E9F2F8FBCAB3474043033BCA1F6BC3510E42A1D32284D00) | Image组件的colorFilter属性只对图源的stroke边框起作用。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/3KzJR_udTyCo-bqBjDgFBw/zh-cn_image_0000002798153758.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=47A7711BC1490B8AAAB4F58B4FBAE579DE7951CB96B3FB86B0AF4941D86744E7) | Image组件的colorFilter属性对整个SVG图源起作用。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/lI7zYQdVQuSd3FJbMOpkDA/zh-cn_image_0000002797993824.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=03EA36E89F2CDEE49BE63675340F38BD41CAF0AD942CDFE1318119D9CFD6D6F1) |

示例图源和示例代码如下：

```
<svg width="200" height="200" xmlns="http://www.w3.org/2000/svg">
    <!-- 矩形 -->
    <rect x="10" y="10" width="180" height="80" stroke="gray" stroke-width='16' fill="orange"/>
</svg>
```

```
@Entry
@Component

struct Index {
  build() {
    Row() {
      Column() {
        Image($rawfile('image111.svg'))
          .width(220)
          .height(220)
          .colorFilter(
            [ 0.6, 0,   0,   0, 0,
              0.2, 0.8, 0,   0, 0,
              0.2, 0.2, 1.2, 0, 0,
              0,   0,   0,   1, 0 ]
          )
          .supportSvg2(true)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

#### 调整fillColor生效范围

当SVG图源中元素的fill属性为none时，Image组件的[fillColor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-image#fillcolor20)属性从填充颜色变更为不填充颜色。

SVG图片最终显示效果受Image组件的objectFit参数值影响，为了确保SVG图形完整且正确的显示，文档中用例图片都配置了objectFit(ImageFit.Contain)，开发者需要根据实际显示效果正确配置objectFit参数。

| 提升前 | 提升后 |
| --- | --- |
| Image组件的fillColor属性只对SVG图源中fill='none'的元素仍然填充颜色。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/-lOBe2pqTL-szd9X9Gk62g/zh-cn_image_0000002826633695.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E8E5BE1B2509DDD8A37BBF4A48BE246FCA0B280AE859070A7F14FA214ABEF0F) | Image组件的fillColor属性对SVG图源中fill='none'的元素不填充颜色。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/u6qWEyHvQzitVHiuNVs9Dg/zh-cn_image_0000002826513757.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=4E51AB9B2961D195F154FB2F44B316D26255981C5E7A73EAC75872E43B2E09B6) |

示例图源和示例代码如下：

```
<svg width="200" height="200" xmlns="http://www.w3.org/2000/svg">
  <!-- 矩形 -->
  <rect x="10" y="10" width="180" height="80" fill="none"/>
</svg>
```

```
@Entry
@Component

struct Index {
  build() {
    Row() {
      Column() {
        Image($rawfile('image11.svg'))
          .width(220)
          .height(220)
          .fillColor('blue')
          .supportSvg2(true)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

#### 仿射变换能力扩展

对于[transform](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-transformation#transform)属性：支持变换全局中心点可配置；支持rotate旋转的局部中心点；支持矩阵(matrix)转换方式；支持非法值的校验；裁剪路径内支持仿射变换操作；组合场景支持仿射变换操作。

#### 支持变换全局中心点配置

SVG支持解析transform-origin属性来配置全局中心点的能力，前后效果对比如下表格说明：

SVG图片最终显示效果受Image组件的[objectFit](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-image#objectfit)参数值影响，为了确保SVG图形完整且正确的显示，文档中用例图片都配置了objectFit(ImageFit.Contain)，开发者需要根据实际显示效果正确配置objectFit参数。

| SVG场景 | 扩展前 | 扩展后 |
| --- | --- | --- |
| SVG基本图形配置变换功能和transform-origin属性。 | 固定按照SVG的ViewPort左上角坐标点(0,0)作为变换中心点进行仿射变换。 | 按照全局中心点（transform-origin）属性指定的坐标偏移(x,y)作为变换中心点进行仿射变换。 |
| transform属性设置rotate旋转功能，同时配置transform-origin属性。 全局中心点值为图形元素右下角，如:'transform="rotate(30)" transform-origin="150 150"'。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/Nyb9rp-MThu8nsT3x3ZmXg/zh-cn_image_0000002798153760.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A0C845AD714E1F7C87F24985B7AB6D8169FF7A9F047B3FCF5F48F55CEB83A07) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/l_VidWugSZGTlkmNdT7CPg/zh-cn_image_0000002797993826.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=9777CD0F7F3689180C9799DB660ACA9FE770C57CDDAD235B05813072C3BB7764) |
| transform属性设置scale缩放功能，同时配置transform-origin属性。 全局中心点值为图形元素右下角，如:'transform="scale(0.77)" transform-origin="150 150"'。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/DiLzdMXkRbe0wBQDmUOErA/zh-cn_image_0000002826633697.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9FD1A37D6B8132E2D65DD9AF4BA69F8FEE876638513A15F0182E7AB65CA504D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/yZu8cqxGRYq6qTw5ma7YrA/zh-cn_image_0000002826513759.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=0FEA0E2D9ABF52ED783ECD8C94B30401533F0AF84B37969733478445CCF3F087) |
| transform属性设置skewX按x轴倾斜的功能，同时配置transform-origin属性。 全局中心点值为图形元素右下角，如:'transform="skewX(30)" transform-origin="150 150"'。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/uU_eXQHDS4COVpsg0sxwHg/zh-cn_image_0000002798153762.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0871A465CCE11FC1BE3B11C44480D5D85842C0D8BE2B20E3D8C03D7C4FF9535) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/YW3OopWJRneaScHVImD5OQ/zh-cn_image_0000002797993828.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C152639E7CE39EC0639B3DDDB6BCCCADA635ED6E608BF31A6500F40180CBC95) |
| transform属性设置skewY按y轴倾斜的功能，同时配置transform-origin属性。 全局中心点值为图形元素右下角，如:'transform="skewY(30)" transform-origin="150 150"'。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/0WQKu5XdQ6Cr3UwMhn--ig/zh-cn_image_0000002826633699.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=DBE21094A309FAA796784B8FB80BE51045190A7C94D39FD9E58ED0953673908C) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8c/v3/qimUkc6tSnWIO6-N6i5c1Q/zh-cn_image_0000002826513761.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=D43234FFB1D57A2404D72F52D15BE89879010BB5F3042B9C65EE2F47FC3A1740) |
| transform属性设置translate平移功能，同时配置transform-origin属性。 全局中心点值为图形元素右下角，如:'transform="translate(30,30)" transform-origin="150 150"'。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/nltNBzmrTZ-UN3EpE8elKw/zh-cn_image_0000002798153764.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=E910B2480E391C45EB279A142F323782CCE52E00B289A88CC7FC888D78E60C90) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/9BtY6I-aS5WdvJFzBUftsQ/zh-cn_image_0000002797993830.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6E9828231732E8A7171EC4CA549A5E3B738242A5BC13D77F0662E150A7E75F6) |
| transform属性链式调用多个功能，同时配置transform-origin属性。 全局中心点值为图形元素右下角，如:'transform="translate(10,10) rotate(10) scale(0.5) skewX(10)" transform-origin="150 150"'。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/xqDuhC6sQZKd2A0DsiWU8g/zh-cn_image_0000002826633701.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=41E27A88A220818EF45DEB685016BA5DE7D5D193B301E23121DECAF08385810D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/z-UnOX9uSH26E2P9VHl4HA/zh-cn_image_0000002826513763.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=E17B552E1CFA588DF200A9E6470304258D78370D130CF6C3858B4152B54EB1B1) |

#### 支持rotate旋转功能局部中心点配置

SVG支持解析rotate旋转的局部中心点功能，例如'rotate(30, -10, -10)'的'30'是旋转角度，后2个参数'-10, -10'是旋转的局部中心点坐标。支持rotate局部中心点前后效果对比如下表格说明。

SVG图片最终显示效果受Image组件的objectFit参数值影响，为了确保SVG图形完整且正确的显示，文档中用例图片都配置了objectFit(ImageFit.Contain)，开发者需要根据实际显示效果正确配置objectFit参数。

| SVG场景 | 扩展前 | 扩展后 |
| --- | --- | --- |
| SVG基本图形同时配置两个属性： 局部中心点和transform-origin，如'transform="rotate(30, -10, -10)" transform-origin="150 150"'。 | 按照局部中心点：rotate功能的最后2个参数指定的坐标偏移(x,y)作为变换中心点进行旋转。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/2rlhCiCqRCK-idT4fGiomQ/zh-cn_image_0000002798153766.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=02EEE146EED662246E2C68F0B5DC613AE711415284C2F14672C49B6B965E4E69) | 按照全局中心点transform-origin属性指定的坐标偏移(x,y)加局部中心点坐标偏移的和作为变换中心点进行旋转。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/uDQD8RpKRbygrkp7LsFFJQ/zh-cn_image_0000002797993832.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5894A434466EFCD26967705834D03F60CC017BBE924D84DD8A890E903CFF4DE) |

#### 支持矩阵(matrix)转换

SVG支持解析transform属性的matrix矩阵转换能力。matrix允许对元素进行复杂的线性变换，包括平移、旋转、缩放和倾斜等，例如matrix(a, b, c, d, e, f)。其中各个字段的元素作用如下：a‌控制元素在x方向上的缩放，b‌控制元素在y方向上的倾斜，c‌控制元素在x方向上的倾斜‌，d‌控制元素在y方向上的缩放‌，e控制元素在x方向上的平移‌，f控制元素在y方向上的平移。

SVG图片最终显示效果受Image组件的objectFit参数值影响，为了确保SVG图形完整且正确的显示，文档中用例图片都配置了objectFit(ImageFit.Contain)，开发者需要根据实际显示效果正确配置objectFit参数。

| SVG场景 | 扩展前 | 扩展后 |
| --- | --- | --- |
| transform属性设置matrix矩阵变换，同时配置transform-origin属性。 全局中心点值为图形元素右下角，如:'transform="matrix(0.812,0.278,0.139,0.763,5.000,5.000)" transform-origin="150 150"'。 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/Vtku_D4gSWiqDi4BZ_vmIA/zh-cn_image_0000002826633703.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B770B8E46464A3E8B4858BB889B4ADDC34801809D631688A98851D9A97D406A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/LpZwoojdRnOQDs_Hb3AwVQ/zh-cn_image_0000002826513765.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D14F9C722DA6EA6C736FD16AF21699B057957A8BD020213B78F0D1E37034AB3) |

#### 支持非法值校验

SVG支持校验transform属性非法值的能力。对于transform属性，当设置参数为非法值或者参数个数非法时，按如下表格说明处理：

SVG图片最终显示效果受Image组件的objectFit参数值影响，为了确保SVG图形完整且正确的显示，文档中用例图片都配置了objectFit(ImageFit.Contain)，开发者需要根据实际显示效果正确配置objectFit参数。

| SVG场景 | 扩展前 | 扩展后 |
| --- | --- | --- |
| 当变形功能参数为非法值，如rotate旋转功能的角度参数为非法值：'transform="rotate(30deg)"'。 | 按照第一个参数可解析出的数值(30)作为旋转角度进行旋转。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/52LO4BmzTqexkAZlaLV8WA/zh-cn_image_0000002798153768.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=8ADC4C28BB2A3497D401E457A77460CAD684328E407B96B18B3A6B97A6573493) | 不做旋转。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/OErXDyWWSdi9Cq84eYjrKQ/zh-cn_image_0000002797993834.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B2C0F521A3228A40F03F36314588F30BEFBD405437854D30C662AAD6BD15A83) |
| 当变形功能参数为非法值，如rotate旋转功能的局部中心点参数为非法：'transform="rotate(30,abc,abc)"'。 | 按照SVG的ViewPort左上角坐标点(0,0)作为变换中心点，并根据旋转角度30度进行旋转。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/-GlGCLPITT2kS892wWuwCQ/zh-cn_image_0000002826633705.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAF984DEE586E48A2DFA8B76A0832A62399D2CA7B61B5BB390B2045FE6DEB0D9) | 不做旋转。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/w3TxYpSPR4eQ4WWLfmiSAQ/zh-cn_image_0000002826513767.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=06599668B0F022DF4149FAADD11651981121FCA687D18E1223C5907FE64AB0B1) |
| 当变形功能参数数量为非法时，如scale功能的参数个数为非法：'transform="scale(0.5, 0.5, 0.5)"'。 | 取前2个合法参数作为x轴和y轴的缩放比例(0.5,0.5)缩放。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/KMwUEuLCTlSjJAqat1BQfQ/zh-cn_image_0000002798153770.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF57641AA7485548630FF13134E0FECBB2BC69C8AF120254022BD4DD69EE8999) | 不做变形。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/9EARe7PnSDy4yy6AkV72kw/zh-cn_image_0000002797993836.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=0A04EE82950F3ACC1020FEAAC1CC4D824376AAB2A741840259F82D098ADE325F) |
| 当链式调用多个变形功能，其中某个功能参数为非法，如'transform="rotate(30) skewX(abc) scale(0.5, 0.5)"'。 | 不处理非法的变形功能skewX，处理合法的变形功能rotate和scale。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/-QJyzMePS8OAmnTa7dRwLg/zh-cn_image_0000002826633707.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=8416C95410BEE1CCBED2F42F6D40E7803C597E702DBE55140FE66D975563D5B9) | 所有的变形功能均不处理。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/1j3MkfQfSYiy-4AGicO31A/zh-cn_image_0000002826513769.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2F51A23F6675863564163BC3686D8C140D6A8AC6BF8145FE7286F3A171724F2) |

#### 裁剪路径内支持仿射变换操作

支持clip-path裁剪路径内的transform仿射变换操作。

SVG图片最终显示效果受Image组件的objectFit参数值影响，为了确保SVG图形完整且正确的显示，文档中用例图片都配置了objectFit(ImageFit.Contain)，开发者需要根据实际显示效果正确配置objectFit参数。

```
<svg width="300" height="300" xmlns="http://www.w3.org/2000/svg">
  <!-- 定义一个ID为circleClip的clipPath，使用objectBoundingBox单位 -->
  <defs>
    <clipPath id="circleClip" clipPathUnits="objectBoundingBox">
      <!-- 圆心在(50,50)，半径为40，经translate(50 50)平移 -->
      <circle cx="50" cy="50" r="40" transform="translate(50 50)" />
    </clipPath>
  </defs>

  <!-- 应用clipPath到一个矩形上 -->
  <rect x="10" y="10" width="250" height="250" fill="blue"
        clip-path="url(#circleClip)" />
</svg>
```

| 扩展前 | 扩展后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/oNTU8ignRCO3akgTY7q4IQ/zh-cn_image_0000002798153772.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=87C2F1F0FEF70EF19E1B148E7B69881EB2A4104BC677E9591233B10B1B4CE95A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/iaWbR7R8S3KJZzTWgIM8RA/zh-cn_image_0000002797993838.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=633050A0F10B57B0F352F0B47DBCB01B7AD9DA81D0E2108E6C92137F553B34F7) |

#### 组合场景支持仿射变换操作

支持多种元素组合场景的仿射变换操作。

SVG图片最终显示效果受Image组件的objectFit参数值影响，为了确保SVG图形完整且正确的显示，文档中用例图片都配置了objectFit(ImageFit.Contain)，开发者需要根据实际显示效果正确配置objectFit参数。

transform操作在use中，use对象也在相同的mask元素内。

```
<svg width="300" height="300" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
  <defs>
    <mask id="mask1"  width="1" height="1" maskContentUnits="objectBoundingBox">
      <use xlink:href="#rect1" transform="translate(0.6, 0.000000) scale(0.5 0.5)" />
      <rect id="rect1" x="0" y="0" width="0.5" height="0.5" fill="red"  />
    </mask>
  </defs>
  <rect x="0" y="0" width="300" height="100" fill="red"  mask="url(#mask1)" />
  <rect x="0" y="0" width="300" height="100" fill="none"  stroke="black" stroke-width="2" />
</svg>
```

| 扩展前 | 扩展后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/c0GeimBgR3CDEZAAPCK4XA/zh-cn_image_0000002826633709.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6E2EFA5B3A49C7D499C36B906E44BCD028EA1055E9EDBDAEF4983931C50CAB9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/wDmoiwVmTvWgqx8ZkDrn-g/zh-cn_image_0000002826513771.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=C933234B6BA465573974334DED99264A776D8FC9720669819ECD389FB3397A6E) |

transform操作在g标签中，且不包含scale操作。

```
<svg width="300" height="300" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
  <defs>
    <mask id="mask1"  width="1" height="1" maskContentUnits="objectBoundingBox">
        <g transform="translate(0.6, 0.000000)">
      <rect id="rect1" x="0" y="0" width="0.5" height="0.5"  fill="red"  />
      </g>
    </mask>
  </defs>
  <rect x="0" y="0" width="300" height="100" fill="red"  mask="url(#mask1)" />
  <rect x="0" y="0" width="300" height="100" fill="none"  stroke="black" stroke-width="2" />
</svg>
```

| 扩展前 | 扩展后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/8fULcpQCQG6f-6fyNQ7E5Q/zh-cn_image_0000002798153774.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A9B462F4B4836128214835F29A9058C3117731138EAE062D8685B565C72FD21) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/WlNMv4JZTUenQ2hJhyM4hg/zh-cn_image_0000002797993840.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=88D916AB0D37CE12F74D0FEBEBB6741710C23807AAC21D3BE7A22D669B471E8C) |

#### SVG解析能力扩展

[viewBox](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-image-svg2-capabilities#viewbox属性支持对齐和缩放规则可配置)属性支持对齐和缩放规则的自定义配置；支持裁剪路径单元的解析；支持渐变单元的解析；支持遮罩单元和遮罩内容单元的解析；支持图案单元和图案内容单元的解析；支持滤镜单元和原语单元解析。

#### viewBox属性支持对齐和缩放规则可配置

viewBox主要用来控制在SVG动态拉伸效果，可以通过参数preserveAspectRatio来控制内容区显示的对齐和缩放规则。

SVG图片最终显示效果受Image组件的objectFit参数值影响，为了确保SVG图形完整且正确的显示，文档中用例图片都配置了objectFit(ImageFit.Contain)，开发者需要根据实际显示效果正确配置objectFit参数。

SVG包含“preserveAspectRatio”属性且值为“none”，示例图源和行为变更如下：

```
<svg width="200" height="100" viewBox="0 0 100 100" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">
  <circle cx="50" cy="20" r="20" fill="red"/>
  <line x1="0" y1="0" x2="0" y2="500" stroke="black" stroke-width="2" /> <!-- y 轴 -->
  <line x1="0" y1="0" x2="500" y2="0" stroke="black" stroke-width="2" /> <!-- x 轴 -->
</svg>
```

| 参数值 | 扩展前 | 扩展后 |
| --- | --- | --- |
| none | 按宽高比最小值进行统一缩放。 同时将SVG元素的viewBox属性的X的中点值与视图的X的中点值对齐， 将SVG元素的viewBox属性的Y的中点值与视图的Y的中点值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/id6Cggj6S6upz8bopabcUQ/zh-cn_image_0000002826633711.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=03D0594632588BC2A8E70DC0C2BD30DAFA6E8E2F8113F395FB0299BCBD6C905F) | 缩放元素的图形内容，使元素的边界完全匹配视图矩形。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/DieiBDlfRi6xFOHQhKz5oA/zh-cn_image_0000002826513773.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0EF027CE2C5FCFA5DCB7B2F6A96B7F66F046DD95FEDCD4C5C2BAA3EB20052EC) |

SVG包含“preserveAspectRatio”属性且值为“<align> [<meetOrSlice>]”，示例图源和对齐方式、缩放比例变更如下：

```
<svg width="200" height="100" viewBox="0 0 100 100" preserveAspectRatio="xMinYMin meet" xmlns="http://www.w3.org/2000/svg">
  <circle cx="50" cy="20" r="20" fill="red"/>
  <line x1="0" y1="0" x2="0" y2="500" stroke="black" stroke-width="2" /> <!-- y 轴 -->
  <line x1="0" y1="0" x2="500" y2="0" stroke="black" stroke-width="2" /> <!-- x 轴 -->
</svg>
```

| 参数值 | 扩展前 | 扩展后 |
| --- | --- | --- |
| xMinYMin meet | 按宽高比最小值进行统一缩放。 SVG元素的viewBox属性的X的中点值与视图的X的中点值对齐， SVG元素的viewBox属性的Y的中点值与视图的Y的中点值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/PjThsLyJRWKc5Yl3qUSKSA/zh-cn_image_0000002798153776.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=C1D82209E3FBC75D94D5521FEC301205C8945394BACB421FE7BE91988F36E1A6) | 按宽高比最小值进行统一缩放。 SVG元素的viewBox属性的X的最小值与视图的X的最小值对齐， SVG元素的viewBox属性的Y的最小值与视图的Y的最小值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/AgyycQ1_QXqstcPG1rpIUw/zh-cn_image_0000002797993842.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=731B484119E825B59135C00FBB70AA13A42966A020738E76E48CDF09FE41108D) |
| xMaxYMin meet | 按宽高比最小值进行统一缩放。 SVG元素的viewBox属性的X的中点值与视图的X的中点值对齐， SVG元素的viewBox属性的Y的中点值与视图的Y的中点值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/xzrteIegStCYVfwzfkosfw/zh-cn_image_0000002826633713.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=CAAD8AFAA43A60D3A3B15068908C60DD7E5125F28F5BB1E06BFB2462269634C5) | 按宽高比最小值进行统一缩放。 SVG元素的viewBox属性的X的最小值+元素的宽度与视图的X的最大值对齐， SVG元素的viewBox属性的Y的最小值与视图的Y的最小值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/96vnsluQTgOlf2OC_wvYgw/zh-cn_image_0000002826513775.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=5EE7328FA7AC53CA459543241085BB735892011506DF56A9ED0F3E8745FA1D93) |
| xMinYMid meet | 按宽高比最小值进行统一缩放。 SVG元素的viewBox属性的X的中点值与视图的X的中点值对齐， SVG元素的viewBox属性的Y的中点值与视图的Y的中点值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/MOys6LLTRbi4h20HZhDSTw/zh-cn_image_0000002798153778.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=74F48826DB9738526F67E75E698B39BAFC9E9A628BEB5D8AE7A88CF7CA6768E5) | 按宽高比最小值进行统一缩放。 SVG元素的viewBox属性的X的最小值与视图的X的最小值对齐， SVG元素的viewBox属性的Y的中点值与视图的Y的中点值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/d3MHt5hyT3OYRVFc7ksXCA/zh-cn_image_0000002797993844.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB141B161EBF7629AF805AD134642F29089D3EA34D6CE42782AD7791FE09A5DB) |
| xMaxYMid meet | 按宽高比最小值进行统一缩放。 SVG元素的viewBox属性的X的中点值与视图的X的中点值对齐， SVG元素的viewBox属性的Y的中点值与视图的Y的中点值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/PzLQS_6jThm4yLQ-vBi2TQ/zh-cn_image_0000002826633715.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=0EC055B3565F3AF611BD4878520E4AC2127F96A658BF83B1B88BDEEA63F2CB56) | 按宽高比最小值进行统一缩放。 SVG元素的viewBox属性的X的最小值+元素的宽度与视图的X的最大值对齐， SVG元素的viewBox属性的Y的中点值与视图的Y的中点值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/xDFEJYvFQy2sTrApWI8qBg/zh-cn_image_0000002826513777.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=DAC98A37ABECBF6DFE8412EB5A627CB26199D9744857F14DEF78471203B2483D) |
| xMinYMax meet | 按宽高比最小值进行统一缩放。 SVG元素的viewBox属性的X的中点值与视图的X的中点值对齐， SVG元素的viewBox属性的Y的中点值与视图的Y的中点值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/VDaEjF3vTEK9Nn_L5DNE-A/zh-cn_image_0000002798153780.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=3CF5FF6172F952D103579B7FB97DC63B50EBFD14B8BCCED5F98EBC6A046D0009) | 按宽高比最小值进行统一缩放。 SVG元素的viewBox属性的X的最小值与视图的X的最小值对齐， SVG元素的viewBox属性的Y的最小值+元素的高度与视图的Y的最大值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/lvF6hu6TTvemcUv54Q7_pQ/zh-cn_image_0000002797993846.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=96E4578286C6526ABF433623858D8ED8513D231DF6C96B383ADE5FC39F49D14A) |
| xMaxYMax meet | 按宽高比最小值进行统一缩放。 SVG元素的viewBox属性的X的中点值与视图的X的中点值对齐， SVG元素的viewBox属性的Y的中点值与视图的Y的中点值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/J-J8bUJ1QOCdjDOMuvc8sg/zh-cn_image_0000002826633717.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=6804E88097D8D349CA9C1D37A8BDFD54074B7EE84BCF08C4D5FE837C929AD1AD) | 按宽高比最小值进行统一缩放。 SVG元素的viewBox属性的X的最小值+元素的宽度与视图的X的最大值对齐， SVG元素的viewBox属性的Y的最小值+元素的高度与视图的Y的最大值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/hM53CGJeRTeywBbmOOEISA/zh-cn_image_0000002826513779.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=E472BAC7927402B302A69A8ED23538F4641C1FC4C94BFFCB92CEA3460DE67CD8) |
| xMinYMin slice | 按宽高比最小值进行统一缩放。 SVG元素的viewBox属性的X的中点值与视图的X的中点值对齐， SVG元素的viewBox属性的Y的中点值与视图的Y的中点值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/u63_mH14QwSAhVuIhv772w/zh-cn_image_0000002798153782.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=14A7104067466ACE6BB251263F9773951E3FFEA635FED8F469375A773972B95B) | 按宽高比最大值进行统一缩放。 SVG元素的viewBox属性的X的最小值与视图的X的最小值对齐， SVG元素的viewBox属性的Y的最小值与视图的Y的最小值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/ylUcnmIsRUyA39pLht-OOA/zh-cn_image_0000002797993848.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=A608EB4155338096B7DDD787CBC9F456C4057DF8328480F166C368F5F07D4510) |
| xMidYMin slice | 按宽高比最小值进行统一缩放。 SVG元素的viewBox属性的X的中点值与视图的X的中点值对齐， SVG元素的viewBox属性的Y的中点值与视图的Y的中点值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/QAZDaI7bSRC5La5SzWhYJg/zh-cn_image_0000002826633719.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=028FA0A25203A4DE4DDC66F5BF2A95D6446EA1CDF81C208F215EAA226EB00772) | 按宽高比最大值进行统一缩放。 SVG元素的viewBox属性的X的中点值与视图的X的中点值对齐， SVG元素的viewBox属性的Y的最小值与视图的Y的最小值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/qDjO1vWbRbCyF6CsHaCzvQ/zh-cn_image_0000002826513781.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=08D592B85FA727B0D7A3026FE3E60C957F76831851F73B9816F294A6A70B0FF9) |
| xMaxYMin slice | 按宽高比最小值进行统一缩放。 SVG元素的viewBox属性的X的中点值与视图的X的中点值对齐， SVG元素的viewBox属性的Y的中点值与视图的Y的中点值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/LccttUmeTB-BoHxPeEaqJg/zh-cn_image_0000002798153784.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=55CE76F33E0EE7299B6C5AB7A9B24092F36F8EB7A1698B4239D23097DA014F72) | 按宽高比最大值进行统一缩放。 SVG元素的viewBox属性的X的最小值+元素的宽度与视图的X的最大值对齐， SVG元素的viewBox属性的Y的最小值与视图的Y的最小值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/4EieukpFQNW0BU8_zbog-w/zh-cn_image_0000002797993850.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=8446CFF0A606BE4094DAD9FC208010A4069A9E50705F55312C7F76C1274D11C1) |
| xMinYMid slice | 按宽高比最小值进行统一缩放。 SVG元素的viewBox属性的X的中点值与视图的X的中点值对齐， SVG元素的viewBox属性的Y的中点值与视图的Y的中点值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/2IV0t48HT8uEtBagDJUPWA/zh-cn_image_0000002826633721.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=D23A5BF40FDCB982C10CEFD682829C1D75A864EF4F5C74310EE77796EA262052) | 按宽高比最大值进行统一缩放。 SVG元素的viewBox属性的X的最小值与视图的X的最小值对齐， SVG元素的viewBox属性的Y的中点值与视图的Y的中点值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/PmO9rmIDT9WvU2suzjVziw/zh-cn_image_0000002826513783.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=88BAEE904D149D6E220B805E19A5BF1916CC5A800831C39FCF9660C36660207A) |
| xMidYMid slice | 按宽高比最小值进行统一缩放。 SVG元素的viewBox属性的X的中点值与视图的X的中点值对齐， SVG元素的viewBox属性的Y的中点值与视图的Y的中点值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/TU0r4-N3RaWQzHW22HsnwA/zh-cn_image_0000002798153786.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C2854F890669120B29C9EB29EFED07AC2851BD123926EA08589CC11159FC958) | 按宽高比最大值进行统一缩放。 SVG元素的viewBox属性的X的中点值与视图的X的中点值对齐， SVG元素的viewBox属性的Y的中点值与视图的Y的中点值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/zE40jO14RwarRnvTayPbPQ/zh-cn_image_0000002797993852.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=354431B210D4F8BF352E5449EF22E323936BEAD69BD499C7F74C022C34906DE5) |
| xMaxYMid slice | 按宽高比最小值进行统一缩放。 SVG元素的viewBox属性的X的中点值与视图的X的中点值对齐， SVG元素的viewBox属性的Y的中点值与视图的Y的中点值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/59_uYMU2RjeiaMWr9GgrqA/zh-cn_image_0000002826633723.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=E81B2FAD1942E2BFA06DE115785ACF941A8A0A2D4DE7F857DEF58C42C7CC93DC) | 按宽高比最大值进行统一缩放。 SVG元素的viewBox属性的X的最小值+元素的宽度与视图的X的最大值对齐， SVG元素的viewBox属性的Y的中点值与视图的Y的中点值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/yYH2JU05R4u53LE4akKFTw/zh-cn_image_0000002826513785.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CB2511E96F21873D5F5E04D0B45C89C19ACA495CEE42467EA0ABA004143B2D4) |
| xMinYMax slice | 按宽高比最小值进行统一缩放。 SVG元素的viewBox属性的X的中点值与视图的X的中点值对齐， SVG元素的viewBox属性的Y的中点值与视图的Y的中点值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/_W9XAKPETOC9T-XtqecRuw/zh-cn_image_0000002798153788.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=854EAC4C7462C0CC8142DE09316F679D2F280DB3ACFA1F5A3D600F0558D1925D) | 按宽高比最大值进行统一缩放。 SVG元素的viewBox属性的X的最小值与视图的X的最小值对齐， SVG元素的viewBox属性的Y的最小值+元素的高度与视图的Y的最大值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/mJ4wTdo2Ra2h68ALrzYR1w/zh-cn_image_0000002797993854.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD98C818C2E17D524EBA78D81322C499A655052223B980D2CB74AABC7F5C8E27) |
| xMidYMax slice | 按宽高比最小值进行统一缩放。 SVG元素的viewBox属性的X的中点值与视图的X的中点值对齐， SVG元素的viewBox属性的Y的中点值与视图的Y的中点值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/kBLC6wJyQuW0FS4fFuT8bg/zh-cn_image_0000002826633725.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB38D48348CE527BE449953913ACC736180900FA78D1EDC0E5F27F8D169A3E66) | 按宽高比最大值进行统一缩放。 SVG元素的viewBox属性的X的中点值与视图的X的中点值对齐， SVG元素的viewBox属性的Y的最小值+元素的高度与视图的Y的最大值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/fsX3v0smRXSE87buUjQXlg/zh-cn_image_0000002826513787.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=8E738CE0685B5DC4E8C99A75CBF8058BC354C881760D0CC5ED5DB327364118AD) |
| xMaxYMax slice | 按宽高比最小值进行统一缩放。 SVG元素的viewBox属性的X的中点值与视图的X的中点值对齐， SVG元素的viewBox属性的Y的中点值与视图的Y的中点值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/w-GKs9d_Sc6gCSuBJAF-UA/zh-cn_image_0000002798153790.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC9100460A5A3530AD324D30D978BB16F4EAD73A2D9B1E3DC317B9FED96BCE54) | 按宽高比最大值进行统一缩放。 将SVG元素的viewBox属性的X的最小值+元素的宽度与视图的X的最大值对齐， SVG元素的viewBox属性的Y的最小值+元素的高度与视图的Y的最大值对齐。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/c911uQwUTz-oc0HfEgy2ew/zh-cn_image_0000002797993856.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CF0F80E418D7CF0BE470A2BF6757B3FFEBF41D35F4F9C2562449BA5EC0AC892) |

#### 支持裁剪路径单元的解析

支持裁剪路径单元值clipPathUnits的解析，增加clipPathUnits为objectBoundingBox（被应用元素的边框作为基准的坐标系）场景的处理。

SVG图片最终显示效果受Image组件的objectFit参数值影响，为了确保SVG图形完整且正确的显示，文档中用例图片都配置了objectFit(ImageFit.Contain)，开发者需要根据实际显示效果正确配置objectFit参数。

下面图源示例当裁剪路径单元为"objectBoundingBox"时，长方形裁剪路径位于应用裁剪路径长方形图形左上角x,y乘以图形包围盒宽度和高度。尺寸为width乘以图形包围盒的宽度，height乘以图形包围盒的高度。

```
<svg width="200" height="200" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <clipPath id="clip1" clipPathUnits="objectBoundingBox">
      <rect x="0.2" y="0.2" width="0.7" height="0.6" />
    </clipPath>
  </defs>
  <rect x="10" y="10" width="100" height="100" fill="blue" clip-path="url(#clip1)" />
</svg>
```

| 扩展前 | 扩展后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/UVtVwswFQMSnIAa28W4WRg/zh-cn_image_0000002826633727.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3DFD0FE513694F38792B6B250AC3FA62AC31D013FBD10C128E235F8538F6176) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/PwcwHrgcQtS2_qlo88C_OA/zh-cn_image_0000002826513789.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B63981900E660FD32F57E06B85AF527F580870EB8473E4523B2EB1156AA34A5) |

#### 支持渐变单元的解析

支持渐变单元值gradientUnits的解析，增加gradientUnits为objectBoundingBox（被应用元素的边框作为基准的坐标系）场景的处理。

SVG图片最终显示效果受Image组件的objectFit参数值影响，为了确保SVG图形完整且正确的显示，文档中用例图片都配置了objectFit(ImageFit.Contain)，开发者需要根据实际显示效果正确配置objectFit参数。

图源示例显示一个线性渐变从绝对坐标(10, 10)到(180, 180)的长方形范围内。

```
 <svg width="200" height="200" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="grad1" x1="10" y1="10" x2="180" y2="180"  gradientUnits="userSpaceOnUse">
      <stop offset="0%" style="stop-color:rgb(255,0,0);stop-opacity:1" />
      <stop offset="100%" style="stop-color:rgb(0,0,255);stop-opacity:1" />
    </linearGradient>
  </defs>
  <rect x="10" y="10" width="180" height="180" fill="url(#grad1)" />
</svg>
```

| 扩展前 | 扩展后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/EBOeZAyARS-n0kh-QNZm7w/zh-cn_image_0000002798153792.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8206464519CC27306EDB6787D18F9FB30EF1C329B3C2FEEF0547C4BFC8A691D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/eIlj4qAUQtugcGwZ1Duzyg/zh-cn_image_0000002797993858.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CD84BCC57344C1BF307A37FFD2212EF24E3670E37D5A991A19C60A8E39E9810) |

图源示例显示一个径向渐变从绝对坐标圆心(100, 100)开始，半径为90的渐变效果。

```
<svg width="200" height="200" xmlns="http://www.w3.org/2000/svg">
  <defs>
     <radialGradient id="grad2" cx="100" cy="100" r="90" gradientUnits="userSpaceOnUse">
      <stop offset="0%" style="stop-color:rgb(255,0,0);stop-opacity:1" />
      <stop offset="100%" style="stop-color:rgb(0,0,255);stop-opacity:1" />
    </radialGradient>
  </defs>
  <circle cx="100" cy="100" r="90" fill="url(#grad2)" />
</svg>
```

| 扩展前 | 扩展后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/QuRW4ivrT7K3f0A2ES7nVg/zh-cn_image_0000002826633729.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=B01AC10520E5CCB533A46685BD225CF914459FEE374D3EF776BAD939236E9469) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/h18lyRjeTkGTQyZzG4iOtA/zh-cn_image_0000002826513791.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=249F36D49B76B6E55021E98F65B274CD548F34EB637CA94E0AA126A398D44CA0) |

#### 支持遮罩单元和遮罩内容单元的解析

支持遮罩单元maskUnits和遮罩内容单元maskContentUnits的解析，增加maskContentUnits和maskUnits为objectBoundingBox（被应用元素的边框作为基准的坐标系）场景的处理。

SVG图片最终显示效果受Image组件的objectFit参数值影响，为了确保SVG图形完整且正确的显示，文档中用例图片都配置了objectFit(ImageFit.Contain)，开发者需要根据实际显示效果正确配置objectFit参数。

图源示例显示一个五角星遮罩范围从绝对坐标(10, 10)到(200, 200)，遮罩内容相对于应用矩形左上角，水平尺寸乘以图形包围盒宽度，垂直尺寸乘以图形包围盒高度。

```
<svg width="220" height="220" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <mask id="mask1" maskUnits="userSpaceOnUse" x="10" y="10" width="200" height="200" clip-rule="evenodd" maskContentUnits="objectBoundingBox">
        <path d="M 0.5,0.05 L 0.2,0.99 L 0.95,0.39 L 0.05,0.39 L 0.8,0.99 Z" fill="blue" fill-rule="nonzero"/>
    </mask>
  </defs>
  <rect x="10" y="10" width="200" height="200" fill="red" mask="url(#mask1)" />
</svg>
```

| 扩展前 | 扩展后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/5-pZ3OuAQZm-OITsqJDz1g/zh-cn_image_0000002798153794.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=77E65BC6C52B73093B78E2173A2F18734A393C9D3493A6B088936772F0DC758A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/5snwUXBOSGmdRBP0F_umTw/zh-cn_image_0000002797993860.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=23680E6DDA60B1E93A9102B4D6DE2D535C48B2B2D0E07A5275540887A862C075) |

#### 支持图案单元和图案内容单元的解析

支持图案单元patternUnits和图案内容单元patternContentUnits的解析，增加patternUnits和patternContentUnits为objectBoundingBox（被应用元素的边框作为基准的坐标系）场景的处理。

SVG图片最终显示效果受Image组件的objectFit参数值影响，为了确保SVG图形完整且正确的显示，文档中用例图片都配置了objectFit(ImageFit.Contain)，开发者需要根据实际显示效果正确配置objectFit参数。

示例图源图案单元位置尺寸为绝对坐标，图案内容位置、尺寸相对于应用图案的图形，横轴乘以图形包围盒宽度，纵轴乘以图形高度。

```
<svg width="220" height="220" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <pattern id="pattern1" patternUnits="userSpaceOnUse" x="10" y="10" width="100" height="100" patternContentUnits="objectBoundingBox" >
      <rect x="0" y="0" width="0.25" height="0.25" fill="red" opacity="0.5" />
      <rect x="0.25" y="0.25" width="0.25" height="0.25" fill="blue" opacity="0.5" />
    </pattern>
  </defs>
  <rect x="10" y="10" width="200" height="200"  stroke="red" stroke-width="2" fill="url(#pattern1)"/>
</svg>
```

| 扩展前 | 扩展后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/BU8-qIeDQz-oKEGgTyaJtg/zh-cn_image_0000002826633731.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=F877B8596198CE5EB85AF0948842D06CF33AE931999D19FE04A8EFA6F18B42AF) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/KJv6xjevTmGi2V6IfU0zOg/zh-cn_image_0000002826513793.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA8DBAA0ECAE7C063F831A41F6165CE7C013549E9BD8E2186D19827EB3941176) |

#### 支持滤镜单元和原语单元解析

支持滤镜单元filterUnits和原语单元primitiveUnits的解析，增加filterUnits和primitiveUnits为objectBoundingBox（被应用元素的边框作为基准的坐标系）场景的处理。目前支持到的原语有feFlood,feOffset,feGaussianBlur,feBlend,feColorMatrix,feComposite。

SVG图片最终显示效果受Image组件的objectFit参数值影响，为了确保SVG图形完整且正确的显示，文档中用例图片都配置了objectFit(ImageFit.Contain)，开发者需要根据实际显示效果正确配置objectFit参数。

图源示例：原语值为"objectBoundingBox"时，feGaussianBlur的模糊标准差X，Y轴的stdDeviation数值分别需要乘以应用滤镜图形包围盒的宽度和高度。滤镜原语子区间x，y坐标相对图形左上角分别乘以图形包围盒的宽度和高度，滤镜原语子区间尺寸的width，height参数分别乘以图形包围盒的宽度和高度。

```
 <svg width="400" height="400" xmlns="http://www.w3.org/2000/svg"> 
 <defs>
   <filter id="blend" primitiveUnits="objectBoundingBox">
     <feGaussianBlur in="SourceGraphic" stdDeviation="0.1, 0.1" x="25%" y="25%" width="50%" height="50%" />
   </filter>
 </defs>
 
 <g fill="none" stroke="blue" stroke-width="4">
    <rect width="200" height="200" fill="none"/>
    <line x2="200" y2="200"  stroke="blue" stroke-width="4" />
    <line x1="200" y2="200"  stroke="blue" stroke-width="4"/>
 </g>
 <circle fill="green" filter="url(#blend)" cx="100" cy="100" r="90"/>
 </svg>
```

| 扩展前 | 扩展后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/ZArXE2MWTi-7TzdDpuko4g/zh-cn_image_0000002798153796.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=3DEFEB047DFCE8B5A752991442A54960D96269F9F7B54C9DA7B3D9AC86A05A5A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/XUnz_AjTSeGTsddwirFbyg/zh-cn_image_0000002797993862.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE833A71E819E86B12765F76BB75999E98293366F4DE38B5C4B5C6800F13B194) |

#### 显示效果扩展

分组标签g元素中透明度opacity对整个分组下的多层子元素生效；增强g标签内clip-path裁剪路径规则的处理；pattern增强平铺效果和偏移值处理；线性渐变和径向渐变增强平移和缩放效果；mask和filter的参数异常时默认效果变更。

#### 分组标签中透明度

分组标签g元素中透明度opacity从对整个分组下的一层子元素生效到对整个分组下的多层子元素生效。

SVG图片最终显示效果受Image组件的objectFit参数值影响，为了确保SVG图形完整且正确的显示，文档中用例图片都配置了objectFit(ImageFit.Contain)，开发者需要根据实际显示效果正确配置objectFit参数。

示例图源有两层分组标签嵌套，被裁剪路径截取的半圆形的透明度为0.4。

```
<svg  width="200" height="200" viewBox = "0 0 200 200" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <clipPath id="myClip" clipPathUnits="userSpaceOnUse">
      <rect x="25" y="0" width="60" height="60" />
    </clipPath>
  </defs>
  <g opacity="0.4" clip-path="url(#myClip)"  fill="red"  > 
    <g >
    <circle cx="25" cy="25" r="25"  />
    </g>
  </g>
</svg>
```

| 扩展前 | 扩展后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/9hp_spo6QB6y7ua_R7XPxw/zh-cn_image_0000002826633733.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=33238E7CA92F58F9125362FA1E5896E60BF13E0B4D369BCDDB04AA0E0771F864) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/hyUflkTYRr-NQUm-PJND6A/zh-cn_image_0000002826513795.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=06ABD2451AE4347F9F275F4137003B771A8BA2DCAFE4DF49E165FB641CE4F26A) |

#### 分组标签内引用裁剪路径规则

增强g标签内clip-path裁剪路径规则的处理。

SVG图片最终显示效果受Image组件的objectFit参数值影响，为了确保SVG图形完整且正确的显示，文档中用例图片都配置了objectFit(ImageFit.Contain)，开发者需要根据实际显示效果正确配置objectFit参数。

示例图源裁剪路径引用于g标签里，默认裁剪路径规则为"nonzero"，路径标签里的填充规则为"evenodd"，左图实际的填充规则为"evenodd"，右图的填充规则为裁剪路径的默认规则，也就是"nonzero"。

```
<svg width="200" height="200" xmlns="http://www.w3.org/2000/svg">
  <!-- 定义五角星裁剪路径 -->
  <defs>
    <clipPath id="heartClipPath" >
   <path d="M 100,10 L 40,198 L 190,78 L 10,78 L 160,198 Z" fill-rule="evenodd" /> 
    </clipPath>
  </defs>

  <!-- 应用裁剪路径到矩形 -->
  <g opacity="0.4" clip-path="url(#heartClipPath)" >
  <rect x="0" y="0" width="200" height="200" fill="red"  />
  </g>
</svg>
```

| 扩展前 | 扩展后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/pFIfFaP7RiSSAFPrc0PMzA/zh-cn_image_0000002798153798.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=46EA667BAE8E1FCB5A2B391F809EEB5CA0A75582AC15B3BF44157E363C12A676) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/Ho0F9__WTB2__jH7a7_8CA/zh-cn_image_0000002797993864.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF48C3FAF019B8F70B358DF7F5E7D1ADE6AB13D9CD030099E83382BB88BB816B) |

#### pattern支持平铺效果

pattern图案支持重复平铺效果。

SVG图片最终显示效果受Image组件的objectFit参数值影响，为了确保SVG图形完整且正确的显示，文档中用例图片都配置了objectFit(ImageFit.Contain)，开发者需要根据实际显示效果正确配置objectFit参数。

示例图源如下：

```
  <svg width="210" height="210" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <pattern id="pattern1"  x="0" y="0" width="0.5" height="0.5"  >
      <rect x="0" y="0" width="50" height="50" fill="red" />
      <rect x="50" y="50" width="50" height="50" fill="blue" />
    </pattern>
  </defs>
  <rect x="10" y="10" width="200" height="200" fill="url(#pattern1)" />
</svg>
```

| 扩展前 | 扩展后 |
| --- | --- |
| 图案不支持重复平铺。 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/rOOInkiDRKSFQZW0Dku5lQ/zh-cn_image_0000002826633735.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=87C24F04CA4D56D2E944528BBFB27A16A1D0C4CF7E9A038D2D0838D0D1040E45) | 图案支持重复平铺 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/eubVgKI2Q2-ZNaxphvYeBw/zh-cn_image_0000002826513797.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=92F39E8076FCCFBDC0EE2B8A7E2BFB9E9DB1A759B0C815537F0DF318E0F0D0C5) |

#### pattern偏移值处理

支持pattern图案在x，y参数非0时，扩展前仅显示按偏移量平移后的局部图案（部分被裁切）；扩展后完整显示平移后的图案（不再裁切），并支持重复平铺。

SVG图片最终显示效果受Image组件的objectFit参数值影响，为了确保SVG图形完整且正确的显示，文档中用例图片都配置了objectFit(ImageFit.Contain)，开发者需要根据实际显示效果正确配置objectFit参数。

```
<svg width="40" height="40" viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
  <rect width="40" height="40" fill="url(#pattern0_0_37)"/>
  <defs>
    <pattern id="pattern0_0_37" patternContentUnits="objectBoundingBox" x="0.5" width="1" height="1">
      <use xlink:href="#image0_0_37" transform="scale(0.00833333)"/>
    </pattern>
    <image id="image0_0_37" width="120" height="120" xlink:href="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAHgAAAB4CAYAAAA5ZDbSAAAACXBIWXMAACE4AAAhOAFFljFgAAABZWlDQ1BEaXNwbGF5IFAzAAB4nHWQvUvDUBTFT6tS0DqIDh0cMolD1NIKdnFoKxRFMFQFq1OafgltfCQpUnETVyn4H1jBWXCwiFRwcXAQRAcR3Zw6KbhoeN6XVNoi3sfl/Ticc7lcwBtQGSv2AijplpFMxKS11Lrke4OHnlOqZrKooiwK/v276/PR9d5PiFlNu3YQ2U9cl84ul3aeAlN//V3Vn8maGv3f1EGNGRbgkYmVbYsJ3iUeMWgp4qrgvMvHgtMunzuelWSc+JZY0gpqhrhJLKc79HwHl4plrbWD2N6f1VeXxRzqUcxhEyYYilBRgQQF4X/8044/ji1yV2BQLo8CLMpESRETssTz0KFhEjJxCEHqkLhz634PrfvJbW3vFZhtcM4v2tpCAzidoZPV29p4BBgaAG7qTDVUR+qh9uZywPsJMJgChu8os2HmwiF3e38M6Hvh/GMM8B0CdpXzryPO7RqFn4Er/QfBIQM2AAAHoklEQVR4Ae2dT2wUVRjAv5kFW5RkV1uFxNhuYmIbTbrQgx7AlR7kYihcPGhsXALcbMQEgocm0AQPhoMkcqvETXowkQu2t3oobOGgB2B7oiZqiyER0pLdBKRN2B3fN8uQZXb+bLfzZt/7+v0S2jLbbZv9zfvee99731sDAkjN5lKPE5CzADIGQBos8a9GGph2sGh/NOzPt4STIlTgyupQftHvCYbXxc7ZXNpKwI9C6D5glMcyIG9WYNxLtOm+0DGX+7Jqwk2Wqw+GJaKscNZRyB13P/ac4M653GmownnRrFPA6EZKNMrvXkCHdTwL0dhyUS4w+mPAV2vZ/Pnal1DrczEsc8slQ8mowm7sk+0QXU3AaZZLipQ9SBYY9ojZhL+BIce2KrxsQoJHy1TBHIZpWbALGJKIbjdjio8ZYEgiMpBpsy79yFDDQsEMaVBwGhiqcAumDgsmDgsmDgsmDgsmDgsmDgsmDgsmDgsmDgsmDgsmDgsmDgsmDgsmzhYgRG9nN2S2vwE9Hd2Q2vKifW1pbRmWVpehUFqAzYj2glHkF69/CCM79tqCg5j89xpM3r+2qWQbHVexeFBPxnoPCrn7n7XWZimUbsOxPy7aLZs6WgrGlnrp7VEY2N4DG+Hs0mXx7xegjHYhGuXODJwKDcfNMNZ7yP7sJxl/D0aH4sM7MP3gBkwt3wTdSGw5vOsMaEKUch2yqX77c6Hc2C8vra7AiZ6PxMCtBz5+9T27ny8/+Q/mH/0DuqDVNGnirSORynXAlpxN9jdcL5Rv2/21A/7uib6j8LPoHmT8HTLQRjC2Hqe1yWCi74jnda/wPdw9GHkkkYU2gnHELBOUNbJjT8N1bMUlEZa9vh8HeqqjheBm5rhR/R4vpldueF7HUbzsG2+jaCF4uGs3xAF2ARmPqReOov1oZR4eJ1oIfl9i3+smm+xruDZX9s98OZk0VVFeML6AcbaQgZcaW7BXH1yPX2hXAeUFD4jFgzhJbm28mcJSmjg+UDVM83Khi1SiNVGqTplYcEQkuQUz7YAFE4cFE4cFE4cFE0d5weUnj4FpHeUFh2WRomb+UWPeuZk5bjnmv7NZlBeMWaQ4JXtlrXo7uwKfg39f0IJEO9GiD56r21Uhm6LHdhyv/HQ9uGasKloIvhrTC1jbIN/4uz5IBq9mTS/fAFXRQvD0Sjy7GQs+kSJse26hrO5Gei0E+7WsqJm8f73hGm4ACBpkYbWEyhvotZkHT967DjLxu4m89mnVc/aO2hvntRGM+6JkjqaxysGLA12Dvs9RvfUi2ghGud9IKjNBSV4RIpvq8w3P+BzVWy+iVary+7szMC9hvunXesd6Dnlex5tt//y3WhSvaZeLPrpwMdJQbZeUerRebLl+G+0xkuhSmaidYEwlnvzzJ4gClHTyL++fhWUyXuANgZFEF7RcTZq8d23DZZ8oF8OsVzQIKpOZeqBuUsMLbZcLsd/cyNwYW6533rlb+WqF9aD1evCFFkMlLgxM+aQXL4VUDg6/4j9tUhGtBRdbrNP1G4njokLY7siRnXthVOFKBjdaC251s7nX5nYEB3B9v5+EYwvB53ece/NTabXKUaO14JHX9kArYLF30M2Bg7gw0diSF949Z9cJY0JEVbQ6wqEeDKcT/UehFTrNrbBjazJ0lQpb9IW7v9pHOeCig9dNUasr3mvfNLUzuVZAJbQ7Zcep5ouibNOZKjWbtECROMIOCs12ClOM8GUvjjSLNoKjFOtmvQek6SRaecEyxbrBefXZO5ebFo3JkLGeg4Fnh7RbtLKC4xTrhpJo5QS3U6yb9UpBwbhBIKggPG7RyghWSayb9Upx0p1hoqPIqYfRdsH4YmBm6DPxYqh8mAmyXtHDXYMiKfJJ6J4uPBhVFm0T3MxdrirrEd3M8YsyD0WNXTCeuTEqwrCOYt00KzpMMi5Z9ovMmYw9Z7EJxnQeboHJxngkUlw0IxozbzOZU77d0LGFH6QMvKTnop27d2bga5JyEeeQUsxN+22zraU9ZwJ/hgykCsa79rfBcbJi3Tii/bb7YF477mpJaYLtwzrfGVV+ZCwDXGnC0bMblHsh5v1c0gSH5WqpgwPJjEdVol92rPhITvmpFMHOEtpmZ2Rnc8cTY2p0WtLbBUh5z4ZscnP0uWFg2csJjy2+OOJ2ui58e4ApieWnUgSHVcRvFvy6KBxsxQWfskMcFkwcKYLjnuupigqvgxTB8w/1eV8hmahwdocUwTgVoP6WcWGoUj8sdbEBR5EHunZvumzW0tqK3XpVCNFav/soEw6PoonDgonDgonDgonDgonDgonDgonDgonDgonDgonDgonDgonDgonDgomDgheBocoit2DimGBwCyaLcGsaFiwBQxMLiqZlwC1gSGJU4Za5VoE8MFS5YsJQviRi9RVgSGEYkF8dytdG0UYFDlsAJWBIYLuswDh+bQtG04lq7QKjP6LvHUen+PWzefDjofx5gyVrjyUcrgmXzv8N9zdsm80dr5hwWjyQAkYbMCwbLrmI4fXNnbO5dNWEM+LBz4FRHgMHyWIc5YTl5x4LeiKKFp/2WSbsEj8kY1mQfvpQGph2sIgfjFr2cdGqQHEbQL6EMyEf/ge9rhOytvtnwQAAAABJRU5ErkJggg=="/>
  </defs>
</svg>
```

| 扩展前 | 扩展后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/axwU-bZuRAG8np_Cn7Z8LA/zh-cn_image_0000002798153800.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0660CB95CF9C8EFA78B7E5C43711C66AD8F63F49B691326AD4C113A58286F8E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/zMtnMBhvSIyw9WY74g-aNQ/zh-cn_image_0000002797993866.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0CD7B84A3B070669ACD9015BCFA97429431A48F0C3F4957FEC2A858B6CCB0D9) |

#### 线性渐变

linearGradient线性渐变支持做平移和缩放。

SVG图片最终显示效果受Image组件的objectFit参数值影响，为了确保SVG图形完整且正确的显示，文档中用例图片都配置了objectFit(ImageFit.Contain)，开发者需要根据实际显示效果正确配置objectFit参数。

```
<svg xmlns="http://www.w3.org/2000/svg" version="1.1">
    <defs>
        <linearGradient id="grad1" x1="50%" y1="0%" x2="0%" y2="50%">
            <stop offset="0%" style="stop-color:rgb(255,255,0);stop-opacity:1" />
            <stop offset="100%" style="stop-color:rgb(255,0,0);stop-opacity:1" />
        </linearGradient>
    </defs>
    <rect x="115" y="15" width="170" height="110" fill="url(#grad1)" />
    <line x1="200" y1="15" x2="115" y2="70" stroke="black" />
</svg>
```

| 扩展前 | 扩展后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/de/v3/w9duxX4RSSSsqci2q7olBQ/zh-cn_image_0000002826633737.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC78DAF5B1069EAD0B56680B994428D4D62FB64C55B592E617F26538417A7B0E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/Xn5KCCXETOuPsKwRhsFIaA/zh-cn_image_0000002826513799.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2051C0E8C117CF6A18C2A070B5BAD45F08BF88FAA187177A88AC811E0AEBB1D) |

#### 径向渐变

radialGradient径向渐变支持做平移和缩放。

SVG图片最终显示效果受Image组件的objectFit参数值影响，为了确保SVG图形完整且正确的显示，文档中用例图片都配置了objectFit(ImageFit.Contain)，开发者需要根据实际显示效果正确配置objectFit参数。

```
<svg xmlns="http://www.w3.org/2000/svg" version="1.1">
    <defs>
        <radialGradient id="grad1" cx = "50%" cy="50%" r= "50%" fx="40%" fy="40%"  >
            <stop offset="0%" style="stop-color:rgb(255,255,255);
      stop-opacity:0" />
            <stop offset="100%" style="stop-color:rgb(0,0,255);stop-opacity:1" />
        </radialGradient>
    </defs>
    <rect x="10" y="10" width="100" height="80" fill="url(#grad1)" />
</svg>
```

| 扩展前 | 扩展后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/K1sBTZofRtKNBP7n3Y-a3A/zh-cn_image_0000002798153802.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=81550CD6619E1641582CD4C675F2791A8F0EE062DF0FE4F727493E73A613C358) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/OiPrLwzJQem5J-LA86e98g/zh-cn_image_0000002797993868.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC5E7E73348F376106DDA59D2DE0C9DC5729C5CCF855F89EDD9AD6048611F28E) |

#### mask参数异常时默认效果变更

mask遮罩的x、y、width、height等参数允许是数字、百分数、小数，当参数赋予错误类型时，从取0值变更为取默认值{-10%，-10%，120%，120%}。

SVG图片最终显示效果受Image组件的objectFit参数值影响，为了确保SVG图形完整且正确的显示，文档中用例图片都配置了objectFit(ImageFit.Contain)，开发者需要根据实际显示效果正确配置objectFit参数。

```
<svg width="200" height="200" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <mask id="mask1" x="0%” y=“0%" width="100" height="100" maskUnits="userSpaceOnUse" maskContentUnits="userSpaceOnUse">
      <circle cx="50" cy="50" r="50" fill="red" />
    </mask>
  </defs>
  <rect x="0" y="0" width="200" height="200" fill="blue" mask="url(#mask1)"/>
</svg>
```

| 扩展前 | 扩展后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/rDJkyPXgQqu54mfihM9K5w/zh-cn_image_0000002826633739.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=4B7B1C43A326DC86262B1BD3D91A16BC8BA0B8578968833EB485D4B92D189381) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/pKYfZOKlTZCrOzljMIX05Q/zh-cn_image_0000002826513801.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA01C750798050B90AEB7076401C6081D301FFE812EABA5A775E829EFD4C4406) |

#### filter参数异常时默认效果变更

filter滤镜的x、y、width、height等参数允许是数字、百分数、小数，当参数赋予错误类型时，从取0值变更为取默认值{-10%，-10%，120%，120%}。

SVG图片最终显示效果受Image组件的objectFit参数值影响，为了确保SVG图形完整且正确的显示，文档中用例图片都配置了objectFit(ImageFit.Contain)，开发者需要根据实际显示效果正确配置objectFit参数。

```
<svg viewBox="0 0 300 300" xmlns="http://www.w3.org/2000/svg" width="300" height="300">
  <defs>
    <filter id="blurMe" x="0%” y=“0%" width="100%" height="100%">
      <feColorMatrix in="SourceGraphic" type = "hueRotate" values="180"/>
    </filter>
  </defs>
  <circle cx="60" cy="60" r="50" fill="blue" filter="url(#blurMe)"/>
</svg>
```

| 扩展前 | 扩展后 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/e_zwCouKS9SujfkfxBVvjA/zh-cn_image_0000002798153804.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=8DFF718599F8152264E486A56333DA125020EBFD001D8675806374D612CCBC37) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/GG9kISTERv6bQ_Ix_yMj6Q/zh-cn_image_0000002797993870.png?HW-CC-KV=V1&HW-CC-Date=20261205T121230Z&HW-CC-Expire=31536000000&HW-CC-Sign=D4F109FE8111E0FBB24B16B05F3B12C0996148950A0D1F696C20374EA2DBA455) |
