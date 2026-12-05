---
title: "Loading a 3DGS Model"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/spatial-recon-load
fileName: spatial-recon-load
lang: en
section: "Guides and API references > Guides > Graphics > Spatial Recon Kit"
updated: "2026-12-02 11:47:06"
---
# Loading a 3DGS Model

#### Use Cases

A 3DGS module can be in MP4, PLY, or GLB format

The following figure shows an example.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/Fa9bx6VnSs2imL_9-6I7Ew/en-us_image_0000002800270178.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=EEA2B494B9D17E4449A90CFDA3DA867FF3E64D92106D0CEF8FD46068FCFC7A5F)

#### API Description

The following lists only some of the main APIs called in the sample code in this guide.

| API | Description |
| --- | --- |
| static loadGSNode(scene: [Scene](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-scene), params: [GSImportSettings](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/spatial-recon-spatialrender#gsimportsettings), parent?: [Node](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-scene-nodes#node)): Promise<[GSNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/spatial-recon-spatialrender#gsnode)> | Loads a 3DGS model. |

#### Development Procedure

1. In the **entry** directory, open **/src/main/ets/entryability/EntryAbility.ets** and import the spatial modeling module.
  ```
  import { spatialRender } from '@kit.SpatialReconKit';
  import { Scene, RenderContext } from '@kit.ArkGraphics3D'
  ```
2. Load the context of the current scene.
  ```
  let renderContext: RenderContext | null = Scene.getDefaultRenderContext();
  ```
3. Call the API for loading a 3DGS model.
  ```
  if (renderContext != null) {
    renderContext.loadPlugin(spatialRender.GSPlugin.PLUGIN_ID);
    let scene = Scene.load().then(async (scene: Scene) => {
      let uri = "OhosRawFile://assets/gltf/model.glb"; // URI of the 3DGS model. Change it as needed.
      let offset = 0;
      let gsNodeext: spatialRender.GSNode = await spatialRender.GSPlugin.loadGSNode(scene, {uri, offset}, scene.root);
    }.catch((reason: string) => { console.error("Error: " + reason) }));
  }
  ```
