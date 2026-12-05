---
title: "What Can I Do if the Native Texture Content Obtained from the Game Engine Is Empty After the ABR Capability Is Integrated?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-faq-5
fileName: graphics-accelerate-faq-5
lang: en
section: "Guides and API references > Guides > Graphics > Graphics Accelerate Kit > FAQs > Game Rendering Acceleration Service"
updated: "2026-12-02 11:47:21"
---
# What Can I Do if the Native Texture Content Obtained from the Game Engine Is Empty After the ABR Capability Is Integrated?

**Symptom**

Take Tuanjie Engine as an example. For a game app with the ABR capability integrated, the texture associated with a buffer is obtained through **GetNativeTexturePtr** in the game engine. However, the obtained texture content is empty.

**Cause Analysis**

The ABR capability performs adaptive buffer resolution adjustment and draws the GLES texture after the adjustment. As a result, there is no GLES texture content for the original resolution.

**Solution**

To solve this problem, call the [HMS_ABR_GetScaledTexture_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_abr_getscaledtexture_gles) API to obtain the GLES texture index after adaptive buffer resolution adjustment.

```
// Call the API after buffer rendering.
GLuint originTexture;
GLuint scaledTexture;
errorCode = HMS_ABR_GetScaledTexture_GLES(context_, originTexture, &scaledTexture);
if (errorCode != ABR_SUCCESS) {
    GOLOGE("HMS_ABR_GetScaledTexture_GLES execution failed, error code: %d.", errorCode);
}
```
