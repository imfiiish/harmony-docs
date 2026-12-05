---
title: "Drawing"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing
fileName: capi-drawing
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > C APIs > Modules"
updated: "2026-12-02 11:53:42"
---
# Drawing

#### Overview

The Drawing module provides the functions for 2D graphics rendering, text drawing, and image display.

It uses the physical pixel unit, px.

**System capability**: SystemCapability.Graphic.Graphic2D.NativeDrawing

**Since**: 8

#### Files

| Name | Description |
| --- | --- |
| [drawing_bitmap.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-bitmap-h) | Declares the functions related to the bitmap in the drawing module. |
| [drawing_brush.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-brush-h) | Declares the functions related to the brush in the drawing module. |
| [drawing_canvas.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-canvas-h) | Declares the functions related to the canvas in the drawing module. By default, the canvas has a black brush with anti-aliasing enabled but no any other style. This default brush takes effect only when no brush or pen is proactively set in the canvas. |
| [drawing_color.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-color-h) | Declares the functions related to the color in the drawing module. |
| [drawing_color_filter.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-color-filter-h) | Declares the functions related to the color filter in the drawing module. |
| [drawing_color_space.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-color-space-h) | Declares the functions related to the color space in the drawing module. |
| [drawing_error_code.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-error-code-h) | Declares the functions related to the error code in the drawing module.include native_drawing/drawing_error_code.h |
| [drawing_filter.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-filter-h) | Declares the functions related to the filter in the drawing module. |
| [drawing_font.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-font-h) | Declares the functions related to the font in the drawing module. |
| [drawing_font_collection.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-font-collection-h) | Declares the functions related to the font collection in the drawing module. |
| [drawing_font_mgr.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-font-mgr-h) | Declares the functions related to font management in the drawing module. The functions can be used to load fonts and match available fonts in the system. |
| [drawing_gpu_context.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-gpu-context-h) | Declares the functions related to the GPU context in the drawing module. |
| [drawing_image.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-image-h) | Declares the functions related to the image in the drawing module. |
| [drawing_image_filter.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-image-filter-h) | Declares the functions related to the image filter in the drawing module. |
| [drawing_mask_filter.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-mask-filter-h) | Declares the functions related to the mask filter in the drawing module. |
| [drawing_matrix.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-matrix-h) | Declares the functions related to the matrix in the drawing module. |
| [drawing_memory_stream.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-memory-stream-h) | Declares the functions related to the memory stream in the drawing module. |
| [drawing_path.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-path-h) | Declares the functions related to the path in the drawing module. |
| [drawing_path_effect.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-path-effect-h) | Declares the functions related to the bitmap in the drawing module. |
| [drawing_pen.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-pen-h) | Declares the functions related to the pen in the drawing module. |
| [drawing_pixel_map.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-pixel-map-h) | Declares the functions related to the pixel map in the drawing module. |
| [drawing_point.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-point-h) | Declares the functions related to the coordinate point in the drawing module. |
| [drawing_record_cmd.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-record-cmd-h) | Declares the functions related to a recording command object. |
| [drawing_rect.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-rect-h) | Declares the functions related to the rectangle in the drawing module. |
| [drawing_region.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-region-h) | Declares the functions related to the region in the drawing module, including creating a region, setting the boundary, and destroying a region. |
| [drawing_register_font.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-register-font-h) | Declares the functions related to the font manager in the drawing module. |
| [drawing_round_rect.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-round-rect-h) | Declares the functions related to the rounded rectangle in the drawing module. |
| [drawing_sampling_options.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-sampling-options-h) | Declares the functions related to the sampling options in the drawing module. It is used for image or texture sampling. |
| [drawing_shader_effect.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-shader-effect-h) | Declares the functions related to the shader effect in the drawing module. |
| [drawing_shadow_layer.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-shadow-layer-h) | Declares the functions related to the shadow in the drawing module. |
| [drawing_surface.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-surface-h) | Declares the functions related to the surface in the drawing module, including creating, destroying, and using the surface. |
| [drawing_text_blob.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-blob-h) | Declares the functions related to the text blob in the drawing module. |
| [drawing_text_declaration.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-declaration-h) | Declares the structs related to text in 2D drawing. |
| [drawing_text_font_descriptor.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-font-descriptor-h) | Declares the capabilities of font information, such as obtaining font information and searching for a font. |
| [drawing_text_global.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-global-h) | Declares the functions related to global text information, for example, setting the high contrast mode for text rendering. |
| [drawing_text_line.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-line-h) | Declares the capabilities for obtaining the character position in a text line, obtaining the run information, and truncating text by line. |
| [drawing_text_lineTypography.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-linetypography-h) | Declares the functions related to line typography, including functions to determine the number of characters that can be formatted from a given position within the text. |
| [drawing_text_run.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-run-h) | Declares the capabilities of runs, such as obtaining the typographic boundary and drawing. |
| [drawing_text_typography.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-typography-h) | Declares the functions related to typography in the drawing module. |
| [drawing_typeface.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-typeface-h) | Declares the functions related to the typeface in the drawing module. Different platforms have their own default typefaces. You can also parse the .ttf file to obtain the typefaces specified by the third party, such as SimSun and SimHei. |
| [drawing_types.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-types-h) | Declares the data types of the canvas, brush, pen, bitmap, and path used to draw 2D graphics. |
