---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkgraphics3d-overview
fileName: arkgraphics3d-overview
lang: en
section: "Guides and API references > Guides > Graphics > ArkGraphics 3D"
updated: "2026-12-02 11:47:05"
---
# About This Kit

ArkGraphics 3D provides basic 3D scene rendering capabilities based on the lightweight 3D engine and render pipelines. With this service, you can efficiently build and render a 3D scene.

ArkGraphics 3D takes the custom scene mode as its core capability, allowing you to independently construct and manage nodes such as Scene, Camera, and Light, thereby achieving full control over the rendering effects and interactive behaviors of the 3D scene. Meanwhile, to facilitate the quick preview and display of models, it also provides an automatic scene mode, which allows you to directly load glTF models (.gltf and .glb files), with the framework automatically creating basic cameras, light sources, and interactive controls.

#### Function Description

- Provides APIs for loading and parsing standard glTF (GL Transmission Format) models (both .gltf and .glb files). It also supports MeshOpt compression, allowing you to import glTF models with the EXT_meshopt_compression extension. You can place a glTF model file in the app file sandbox and use the asynchronous APIs provided by ArkGraphics 3D to load and render the model. For details, see Scene.
- Provides APIs for customizing light nodes, camera nodes, and common nodes. You can customize scene lights and rendering perspectives. In addition, users can dynamically adjust the scene tree structure and node properties to modify the 3D scene. For details, see Scene and SceneNode.
- Provides APIs for creating images, materials, environments, and shaders used in a 3D scene. You can also customize a shader to carry out custom 3D material rendering. For details, see Scene and SceneResources.
- Provides APIs for controlling the animation status in a 3D scene, such as starting, pausing, and finishing an animation, and playing an animation from a specified position. Callback functions are also provided so that you can perform logic control when an animation starts or ends. For details, see SceneResources.
- Provides basic 3D rendering post-processing capabilities, for example, tone mapping. For details, see ScenePostProcessSettings.

To sum up, ArkGraphics 3D provides 3D scene rendering capabilities centered on custom scene nodes, while offering a convenient entry for the quick display of models through the automatic scene mode. This satisfies diverse development requirements ranging from simple preview to complex rendering control.

For details about the API usage and parameters, see [@ohos.graphics.scene (ArkGraphics 3D)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-scene).

#### Working Principles

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/sVjqVHIbTn62_o58DkjEYQ/en-us_image_0000002828550105.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=25A5A456D44869233BC34787780B64C70E8E089F1C9FCC3746C00F517DBB1C9B)

The ArkGraphics 3D service consists of three key parts: graphics backend, engine layer, and interface layer.

- Graphics backend: driver interfaces provided by GPU hardware, including OpenGL ES and Vulkan. The engine layer calls these interfaces by delivering GPU instructions to implement scene rendering.
- Engine layer: provides the rendering capability based on the rendering engine component of the Ark Graphics Platform (AGP), which features ease of use, high image quality, and scalability. The engine uses the Entity Component System (ECS) architecture design and modular encapsulation (such as material definition and post-processing), providing a development suite that is easy to use.
- Interface layer: processes data based on the ECS framework through the NAPI layer, and exposes 3D rendering interfaces.

#### Constraints

To use the ArkGraphics 3D service, the device must support the GPU driver of OpenGL ES 3.2 or later or Vulkan 1.0 or later.

#### Supported Emulators

Currently, this kit is not supported on the Emulator.
