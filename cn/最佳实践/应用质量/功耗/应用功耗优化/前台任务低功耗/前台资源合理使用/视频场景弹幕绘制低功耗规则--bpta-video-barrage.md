---
title: "视频场景弹幕绘制低功耗规则"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-video-barrage
fileName: bpta-video-barrage
lang: cn
section: "最佳实践 > 应用质量 > 功耗 > 应用功耗优化 > 前台任务低功耗 > 前台资源合理使用"
updated: "2026-11-30 08:03:24"
---
# 视频场景弹幕绘制低功耗规则

#### 规则

- 在视频播放弹幕场景中，弹幕的绘制方式可分为CPU渲染和GPU渲染两种方案。在相同渲染复杂度下，CPU渲染的计算负载显著高于GPU渲染，因此建议优先采用OpenGLES进行基于GPU硬件加速的渲染。

#### 开发步骤

使用EGL/OpenGLES进行渲染，即硬件加速，通过GPU绘制。OpenGLES的接口使用方式请参见[OH_NativeXComponent Native XComponent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-nativexcomponent-native-xcomponent)。

XComponent组件作为一种渲染组件，可用于EGL/OpenGLES和媒体数据写入，通过使用XComponent持有的NativeWindow来渲染画面，通常用于满足开发者较为复杂的自定义渲染需求，例如相机预览流的显示和游戏画面的渲染，具体可参阅[NativeWindow开发指导 (C/C++)](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/native-window-guidelines)。其可通过指定type字段来实现不同的渲染方式，分别为[XComponentType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-appendix-enums#xcomponenttype10).SURFACE和[XComponentType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-appendix-enums#xcomponenttype10).TEXTURE。对于SURFACE类型，开发者将定制的绘制内容单独展示到屏幕上。对于TEXTURE类型，开发者将定制的绘制内容和XComponent组件的内容合成后展示到屏幕上。以下是EGL/OpenGLES的使用范例：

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

#### 调测验证

抓取视频弹幕播放的systrace，三方应用调用RenderService进程进行弹幕绘制时，调用“H:RSDisplayRenderNodeDrawable Flush”函数，表示执行基于GPU硬件加速的渲染。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/vAKSPrgWQ8Kn-U7Z9ktSfw/zh-cn_image_0000002194011168.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=816D956595EF0C4747124179420C8A998DE8C56B19E53C1D0A32FCAE0BCEC679)

#### 示例代码

- 基于XComponent组件实现OpenGL图形绘制及YUV图像渲染功能
