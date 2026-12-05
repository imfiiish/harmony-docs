---
title: "加载3DGS模型"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/spatial-recon-load
fileName: spatial-recon-load
lang: cn
section: "指南与API参考 > 指南 > 图形 > Spatial Recon Kit（空间建模服务）"
updated: "2026-11-30 07:04:52"
---
# 加载3DGS模型

#### 适用场景

支持的3DGS模块格式包括：MP4、PLY、GLB三种格式。

效果如下图所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/0FTLQBIMSIqq56N-cWDrxg/zh-cn_image_0000002797992542.png?HW-CC-KV=V1&HW-CC-Date=20261205T121205Z&HW-CC-Expire=31536000000&HW-CC-Sign=B78044AB21C92277290905B23F0701F456EA40DF3998BA6250CE59099C684C64)

#### 接口说明

以下仅列出本指南示例代码中调用的部分主要接口：

| 接口名 | 描述 |
| --- | --- |
| static loadGSNode(scene: [Scene](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-scene), params: [GSImportSettings](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/spatial-recon-spatialrender#gsimportsettings), parent?: [Node](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-scene-nodes#node)): Promise<[GSNode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/spatial-recon-spatialrender#gsnode)> | 加载3DGS模型。 |

#### 开发步骤

1. 从entry目录进入/src/main/ets/entryability/EntryAbility.ets文件，导入空间建模模块。
  ```
  import { spatialRender } from '@kit.SpatialReconKit';
  import { Scene, RenderContext } from '@kit.ArkGraphics3D'
  ```
2. 加载当前场景的上下文。
  ```
  let renderContext: RenderContext | null = Scene.getDefaultRenderContext();
  ```
3. 调用加载3DGS模型接口。
  ```
  if (renderContext != null) {
    renderContext.loadPlugin(spatialRender.GSPlugin.PLUGIN_ID);
    let scene = Scene.load().then(async (scene: Scene) => {
      let uri = "OhosRawFile://assets/gltf/model.glb"; // 3DGS模型的uri，根据实际情况修改
      let offset = 0;
      let gsNodeext: spatialRender.GSNode = await spatialRender.GSPlugin.loadGSNode(scene, {uri, offset}, scene.root);
    }.catch((reason: string) => { console.error("Error: " + reason) }));
  }
  ```
