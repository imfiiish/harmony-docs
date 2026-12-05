---
title: "文本开发常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/text-faqs
fileName: text-faqs
lang: cn
section: "指南与API参考 > 指南 > 图形 > ArkGraphics 2D（方舟2D图形服务） > 文本"
updated: "2026-11-30 07:04:58"
---
# 文本开发常见问题

#### 如何对找不到字形的字符进行显示优化

目前对于找不到字形的字符默认显示为空白，可能让用户感到困惑。

系统提供开关，开启后，未找到字形的字符会显示为豆腐块。

- 在ArkTS环境中，可以使用setTextUndefinedGlyphDisplay接口开启开关，找不到字形的字符会强制显示为豆腐块。
  ```
  import { text } from "@kit.ArkGraphics2D";
  
  text.setTextUndefinedGlyphDisplay(text.TextUndefinedGlyphDisplay.USE_TOFU);
  ```
- 在C/C++环境中，可以使用OH_Drawing_SetTextUndefinedGlyphDisplay接口开启开关，找不到字形的字符会强制显示为豆腐块。
  ```
  #include "drawing/drawing_text_global.h"
  
  OH_Drawing_SetTextUndefinedGlyphDisplay(TEXT_NO_GLYPH_USE_TOFU);
  ```

上述两个接口控制同一个开关，使用其一即可。

以"\uffffHello World\uffff"文本为例，其中\uffff表示一个找不到字形的字符。

对比效果如下：

| 是否开启显示优化 | 示意效果 |
| --- | --- |
| 未开启 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/c32TWzl_QLGTqtuBJjRLgQ/zh-cn_image_0000002826632371.png?HW-CC-KV=V1&HW-CC-Date=20261205T121204Z&HW-CC-Expire=31536000000&HW-CC-Sign=1BA3746356A2945B920EF68B8EA322656B747CC373F0B75DF7E24AC4BBE95B0A) |
| 开启 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/Mtr5F3uHR1qdZyq1D_CEkg/zh-cn_image_0000002826512431.png?HW-CC-KV=V1&HW-CC-Date=20261205T121204Z&HW-CC-Expire=31536000000&HW-CC-Sign=2EE853F9F75BE892C661BEBA3B6EB82EFF38603091BC6F8115DA460E174D3CB9) |
