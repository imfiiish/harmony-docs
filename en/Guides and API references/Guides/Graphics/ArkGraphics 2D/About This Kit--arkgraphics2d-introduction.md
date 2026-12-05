---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkgraphics2d-introduction
fileName: arkgraphics2d-introduction
lang: en
section: "Guides and API references > Guides > Graphics > ArkGraphics 2D"
updated: "2026-12-02 11:47:05"
---
# About This Kit

ArkGraphics 2D provides APIs for drawing and displaying graphics. With this set of APIs, you'll find your application development easier and more efficient.

#### Available Capabilities

- Basic image processing capabilities, including brightness adjustment, blurring, grayscale adjustment, and color picker. For details, see [@ohos.effectKit (Image Effects)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-effectkit).
- Basic capabilities for creating and managing color space objects and obtaining basic color space attributes. For details, see [@ohos.graphics.colorSpaceManager (Color Space Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-colorspacemanager) and [@ohos.graphics.sendableColorSpaceManager (Sendable Color Space Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sendablecolorspacemanager).
- Capabilities for specifying the frame rate based on the type of content. For details, see [Introduction to Variable Frame Rate](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/displaysync-overview).
- High Dynamic Range (HDR) capability. For details, see [@ohos.graphics.hdrCapability (HDR Capability)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hdrcapability).
- Self-drawing capabilities, which you can use to customize and draw UI effects, basic shapes, texts, and images. For details, see [@ohos.graphics.drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing).
- Native capabilities related to graphics drawing and display. For details, see [NativeWindow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativewindow), [NativeBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativebuffer), [NativeImage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativeimage), [NativeVsync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-nativevsync), and [Drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing).

#### Use Scenarios

- Applying image effects: You can use [@ohos.effectKit (image effect)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-effectkit) to apply image effects based on different UI effect requirements, thereby improving the browsing experience.
- Setting color spaces: You can use image files and set color space information based on design requirements to draw and display images with a wide color space effect.
- Frame rate customization: You can customize the frame rate for drawing based on different content and requirements. For example, you can set different frame rates for different gaming scenarios and screens to smoothen user experience and balance power consumption.
- Self-drawing scenario: You can use Drawing and other modules to draw and display custom components (except the ArkUI components) or custom UI effects based on different UI effects and scenario requirements.

#### Features

- Multiple frame rates in the same window: Different frame rates can be customized for different content in the same window, such as animations or self-drawing UIs. Different content runs independently.
- Dynamic frame rate configuration: A third-party framework can dynamically request the frame rate for drawing based on UI scenarios, such as gaming and videos.
- Recording playback: Recording commands can be cached and drawing commands can be played back to improve UI drawing efficiency.
- Multiple rendering backends: A set of code can be used for multiple rendering backends. This reduces multi-device adaptation costs and meets differentiated application requirements.

#### Emulator Support

Some capabilities of this Kit are supported on the Emulator, with the following differences from physical devices:

- Wide color gamut effect is not supported on the Emulator.
- HDR display is not supported on the Emulator.
- The setExpectedFrameRateRange API for setting the variable frame rate may not work as expected on the Emulator.
- The drawing engines of the Emulator and physical devices are different. Therefore, the display effects of some APIs in modules such as @ohos.graphics.drawing, NativeWindow, NativeBuffer, NativeImage, NativeVsync, and Drawing may vary between the Emulator and physical devices.
- For details, please refer to Differences Between the Emulator and the Real Device.
