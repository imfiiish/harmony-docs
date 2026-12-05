---
title: "集成ABR后，从游戏引擎获取到的Native纹理内容为空，该如何解决"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/graphics-accelerate-faq-5
fileName: graphics-accelerate-faq-5
lang: cn
section: "指南与API参考 > 指南 > 图形 > Graphics Accelerate Kit（图形加速服务） > Graphics Accelerate Kit常见问题 > 游戏渲染加速服务"
updated: "2026-11-30 07:05:16"
---
# 集成ABR后，从游戏引擎获取到的Native纹理内容为空，该如何解决

**现象描述**

以团结引擎为例，游戏应用集成ABR，在游戏引擎中通过GetNativeTexturePtr获取Buffer关联的纹理，获取到的纹理内容为空。

**原因分析**

由于ABR对Buffer进行了自适应分辨率调整，并对ABR自适应缩放后的GLES纹理进行绘制，因而原始分辨率的GLES纹理中没有内容。

**处理步骤**

为解决此问题，需要通过[HMS_ABR_GetScaledTexture_GLES](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate#hms_abr_getscaledtexture_gles)接口获取到ABR自适应缩放后的GLES纹理索引。

```
// 在Buffer渲染后调用
GLuint originTexture;
GLuint scaledTexture;
errorCode = HMS_ABR_GetScaledTexture_GLES(context_, originTexture, &scaledTexture);
if (errorCode != ABR_SUCCESS) {
    GOLOGE("HMS_ABR_GetScaledTexture_GLES execution failed, error code: %d.", errorCode);
}
```
