---
title: "Text Development FAQs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/text-faqs
fileName: text-faqs
lang: en
section: "Guides and API references > Guides > Graphics > ArkGraphics 2D > Text"
updated: "2026-12-02 11:47:09"
---
# Text Development FAQs

#### How Do I Optimize the Display of Text with an Undefined Glyph?

Currently, the undefined glyphs are displayed as blanks by default, which may confuse users.

The system provides a switch, which can display undefined glyphs as tofu blocks once enabled.

- In ArkTS, you can use the **setTextUndefinedGlyphDisplay** API to enable the display of undefined glyphs as tofu blocks.
  ```
  import { text } from "@kit.ArkGraphics2D";
  
  text.setTextUndefinedGlyphDisplay(text.TextUndefinedGlyphDisplay.USE_TOFU);
  ```
- In C/C++, you can use the **OH_Drawing_SetTextUndefinedGlyphDisplay** API to enable the display of undefined glyphs as tofu blocks.
  ```
  #include "drawing/drawing_text_global.h"
  
  OH_Drawing_SetTextUndefinedGlyphDisplay(TEXT_NO_GLYPH_USE_TOFU);
  ```

The preceding two APIs control the same switch. You can use either of them.

Take the text "\uffffHello World\uffff" as an example, where \uffff represents a character with a missing glyph.

The following figures show the comparison.

| Display Optimization Enabled or Not | Effect |
| --- | --- |
| Disabled | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/6R18SEu2TaWgpO0CzWLG_A/en-us_image_0000002828670029.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=0903FF252A55E122007CEC9E7C2B1B817C7C877BDDCF9711C300D0A33BF34B86) |
| Enabled | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/u9GOHTTMTY6QhitagW5OXw/en-us_image_0000002800270142.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CE5C0D1338D59317EF3F419661780ACF502AA9078F5D385899B355D9785F3FA) |
