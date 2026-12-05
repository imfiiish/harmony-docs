---
title: "Low-Power Rules in Video Bullet Comment Drawing Scenarios"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-video-barrage
fileName: bpta-video-barrage
lang: en
section: "Best practices > Application Quality > Power Consumption  > Optimizing Application Power Consumption > Low Power Consumption of Foreground Tasks > Proper Use of Foreground Resources"
updated: "2026-11-23 13:53:27"
---
# Low-Power Rules in Video Bullet Comment Drawing Scenarios

#### Rules

- For rendering bullet comments in a video, CPU-based rendering and GPU-based rendering are available. With the same rendering complexity, CPU-based rendering requires significantly higher computational load than GPU-based rendering. Therefore, you are advised to use OpenGL ES for GPU-accelerated rendering preferentially.

#### How to Develop

Use EGL/OpenGL ES for rendering (hardware-accelerated via GPU). For details about how to use OpenGL ES APIs, see [OH_NativeXComponent Native XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent).

The **XComponent** is a rendering component that can be used for EGL/OpenGL ES and media data writing. It uses the held [NativeWindow](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native-window-guidelines) to render graphics and is typically employed to meet complex custom rendering needs, such as displaying camera preview streams and rendering game graphics. You can specify the type field to implement different rendering modes, including [XComponentType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#xcomponenttype10).SURFACE and [XComponentType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#xcomponenttype10).TEXTURE. For the SURFACE type, you display the custom drawing content on the screen separately. For the TEXTURE type, you combine the custom drawing content with the content of **XComponent** and display it on the screen. The following is an example of using EGL/OpenGL ES:

```
void EGLCore::Draw() {
    // Determine the vertices of the quadrilateral to be drawn, expressed as a percentage of the drawing area
    const GLfloat shapeVertices[] = {centerX / width_, centerY / height_, leftX / width_,  leftY / height_,
                                     rotateX / width_, rotateY / height_, rightX / width_, rightY / height_};

    if (!ExecuteDrawStar(position, DRAW_COLOR, shapeVertices, sizeof(shapeVertices))) {
        OH_LOG_Print(LOG_APP, LOG_ERROR, LOG_PRINT_DOMAIN, "EGLCore", "Draw execute draw star failed");
        return;
    }

    GLfloat rad = M_PI / 180 * 72;
    for (int i = 0; i < 4; ++i) {
        // Rotate the vertices of the other four quadrilaterals
        rotate2d(centerX, centerY, &rotateX, &rotateY, rad);
        rotate2d(centerX, centerY, &leftX, &leftY, rad);
        rotate2d(centerX, centerY, &rightX, &rightY, rad);

        // Determine the vertices of the quadrilateral to be drawn, expressed as a percentage of the drawing area
        const GLfloat shapeVertices[] = {centerX / width_, centerY / height_, leftX / width_,  leftY / height_,
                                         rotateX / width_, rotateY / height_, rightX / width_, rightY / height_};

        // Draw graphics
        if (!ExecuteDrawStar(position, DRAW_COLOR, shapeVertices, sizeof(shapeVertices))) {
            OH_LOG_Print(LOG_APP, LOG_ERROR, LOG_PRINT_DOMAIN, "EGLCore", "Draw execute draw star failed");
            return;
        }
    }

    // End drawing
    if (!FinishDraw()) {
        OH_LOG_Print(LOG_APP, LOG_ERROR, LOG_PRINT_DOMAIN, "EGLCore", "Draw FinishDraw failed");
        return;
    }

    flag_ = true;
}
```

#### Debugging and Verification

Capture the Systrace of the video bullet comment playback. When a third-party application calls the RenderService process to render bullet comments, the **H:RSDisplayRenderNodeDrawable Flush** function is called, indicating the execution of GPU hardware-accelerated rendering.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/SYy4A2sPS8Ct0jL2fES8DQ/en-us_image_0000002795563948.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=91846685C6B25E004CAEDE8CC30A28EF18270F61E8C2C1FC5F34B92A04D17D98)

#### Sample Code

- Implementing the OpenGL and YUV Renderings Using XComponent
