---
title: "spatialEdit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/spatial-recon-spatialedit
fileName: spatial-recon-spatialedit
lang: en
section: "Guides and API references > API references > Graphics > Spatial Recon Kit > ArkTS APIs"
updated: "2026-12-02 11:53:39"
---
# spatialEdit

The spatialEdit module provides the capability for editing 3D Gaussian Splatting (3DGS) models, supporting operations such as selecting, transforming, coloring, and deleting Gaussian points.

**System capability:** SystemCapability.Graphics.SpatialEdit

**Model restriction:** This API can be used only in the stage model.

**Since**: 26.0.0

#### Modules to Import

```
import { spatialEdit } from '@kit.SpatialReconKit';
```

#### PaintMode

Enumerates the color blending modes.

**System capability:** SystemCapability.Graphics.SpatialEdit

**Model restriction:** This API can be used only in the stage model.

**Since**: 26.0.0

| Name | Value | Description |
| --- | --- | --- |
| REPLACE | 0 | Directly replace the original color. |
| MULTIPLY | 1 | Multiply the original color by the given color. |
| ADD | 2 | Add the given color to the original color. |

#### FloaterRemovalMode

Defines how a floater is removed.

**System capability:** SystemCapability.Graphics.SpatialEdit

**Model restriction:** This API can be used only in the stage model.

**Since:** 26.0.1

| Name | Value | Description |
| --- | --- | --- |
| GS_EDIT_SINGLE_VIEW | 'SingleView' | Single-view mode. By default, the current view is used. |

#### FloaterRemovalParameters

Defines the option for removing a floater.

**System capability:** SystemCapability.Graphics.SpatialEdit

**Model restriction:** This API can be used only in the stage model.

**Since:** 26.0.1

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| mode | [FloaterRemovalMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/spatial-recon-spatialedit#floaterremovalmode) | Yes | Mode of removing a floater. |

#### FloaterRemovalTask

Defines a floater removal task.

**System capability:** SystemCapability.Graphics.SpatialEdit

**Model restriction:** This API can be used only in the stage model.

**Since:** 26.0.1

#### isSuccess

isSuccess: Promise<boolean>

Defines the result of a floater removal task.

**System capability:** SystemCapability.Graphics.SpatialEdit

**Model restriction:** This API can be used only in the stage model.

**Since:** 26.0.1

**Returns**

| Type | Description |
| --- | --- |
| Promise<boolean> | Result of a floater removal task. - **true**: Floater removal is successful. - **false**: Floater removal fails. |

#### getProgress

getProgress(): number

Obtains the progress of a floater removal task. The value is a floating-point number ranging from 0 to 1.

**System capability:** SystemCapability.Graphics.SpatialEdit

**Model restriction:** This API can be used only in the stage model.

**Since:** 26.0.1

**Returns**

| Type | Description |
| --- | --- |
| number | Progress of a floater removal task. The value is a floating-point number ranging from 0 to 1. |

#### GSEdit

3DGS model editing handle class that provides a variety of editing operations for Gaussian models.

**System capability:** SystemCapability.Graphics.SpatialEdit

**Model restriction:** This API can be used only in the stage model.

**Since**: 26.0.0

#### editGSNode

static editGSNode(node: spatialRender.GSNode): GSEdit | undefined

Creates a 3DGS model editing handle.

**System capability:** SystemCapability.Graphics.SpatialEdit

**Model restriction:** This API can be used only in the stage model.

**Since**: 26.0.0

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| node | [spatialRender.GSNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/spatial-recon-spatialrender#gsnode) | Yes | 3DGS node to be edited. |

**Returns**

| Type | Description |
| --- | --- |
| [GSEdit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/spatial-recon-spatialedit#gsedit) \| undefind | 3DGS model editing handle. If the node does not meet the editing requirements, **undefined** is returned. |

**Example:**

```
import { spatialRender, spatialEdit } from '@kit.SpatialReconKit';
import { Scene, SceneResourceFactory } from '@kit.ArkGraphics3D';

function EditGSNode() : void {
  // Load the 3DGS plug-in.
  Scene.getDefaultRenderContext()?.loadPlugin(spatialRender.GSPlugin.PLUGIN_ID);
  // Load the scene.
  Scene.load().then(async (scene: Scene) => {
    let rf: SceneResourceFactory = scene.getResourceFactory();
    // Obtain the GSNode instance.
    let gsNode: spatialRender.GSNode = await rf.createNode({ name: "gs", path: "//gs" })
    // Obtain the GSEdit instance.
    let editor: spatialEdit.GSEdit = spatialEdit.GSEdit.editGSNode(gsNode);
  });
}
```

#### selectBy2DBox

selectBy2DBox(rect: Rect): void

Selects Gaussian points within a 2D rectangular area in viewport coordinates (adding them to the current selection).

**System capability:** SystemCapability.Graphics.SpatialEdit

**Model restriction:** This API can be used only in the stage model.

**Since**: 26.0.0

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| rect | [Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-scene-types#rect) | Yes | 2D rectangular area in the viewport. |

**Example:**

```
import { spatialRender, spatialEdit } from '@kit.SpatialReconKit';
import { Rect, Scene, SceneResourceFactory } from '@kit.ArkGraphics3D';

function SelectBy2DBox() : void {
  // Load the 3DGS plug-in.
  Scene.getDefaultRenderContext()?.loadPlugin(spatialRender.GSPlugin.PLUGIN_ID);
  // Load the scene.
  Scene.load().then(async (scene: Scene) => {
    let rf: SceneResourceFactory = scene.getResourceFactory();
    // Obtain the GSNode instance.
    let gsNode: spatialRender.GSNode = await rf.createNode({ name: "gs", path: "//gs" })
    // Obtain the GSEdit instance.
    let editor: spatialEdit.GSEdit = spatialEdit.GSEdit.editGSNode(gsNode);
    // Select Gaussian points within a 2D rectangular area (adding them to the current selection).
    let rect: Rect = {x: 0.25, y: 0.25, height: 0.5, width: 0.5};
    editor.selectBy2DBox(rect);
  });
}
```

#### selectBy3DBox

selectBy3DBox(aabb: Aabb): void

Selects Gaussian points within an axis-aligned bounding box in 3D space (adding them to the current selection).

**System capability:** SystemCapability.Graphics.SpatialEdit

**Model restriction:** This API can be used only in the stage model.

**Since**: 26.0.0

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| aabb | [Aabb](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-scene-types#aabb) | Yes | 3D axis-aligned bounding box. |

**Example:**

```
import { spatialRender, spatialEdit } from '@kit.SpatialReconKit';
import { Aabb, Scene, SceneResourceFactory } from '@kit.ArkGraphics3D';

function SelectBy3DBox() : void {
  // Load the 3DGS plug-in.
  Scene.getDefaultRenderContext()?.loadPlugin(spatialRender.GSPlugin.PLUGIN_ID);
  // Load the scene.
  Scene.load().then(async (scene: Scene) => {
    let rf: SceneResourceFactory = scene.getResourceFactory();
    // Obtain the GSNode instance.
    let gsNode: spatialRender.GSNode = await rf.createNode({ name: "gs", path: "//gs" })
    // Obtain the GSEdit instance.
    let editor: spatialEdit.GSEdit = spatialEdit.GSEdit.editGSNode(gsNode);
    // Select Gaussian points within an axis-aligned bounding box (adding them to the current selection).
    let aabb: Aabb = {
      aabbMin: {x: 0, y: 0, z: 0},
      aabbMax: {x: 10, y: 10, z: 10}
    };
    editor.selectBy3DBox(aabb);
  });
}
```

#### selectByIndex

selectByIndex(indices: number[]): void

Select Gaussian points by index (adding them to the current selection).

**System capability:** SystemCapability.Graphics.SpatialEdit

**Model restriction:** This API can be used only in the stage model.

**Since**: 26.0.0

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| indices | number[] | Yes | Gaussian point index array. |

**Example:**

```
import { spatialRender, spatialEdit } from '@kit.SpatialReconKit';
import { Scene, SceneResourceFactory } from '@kit.ArkGraphics3D';

function SelectByIndex() : void {
  // Load the 3DGS plug-in.
  Scene.getDefaultRenderContext()?.loadPlugin(spatialRender.GSPlugin.PLUGIN_ID);
  // Load the scene.
  Scene.load().then(async (scene: Scene) => {
    let rf: SceneResourceFactory = scene.getResourceFactory();
    // Obtain the GSNode instance.
    let gsNode: spatialRender.GSNode = await rf.createNode({ name: "gs", path: "//gs" })
    // Obtain the GSEdit instance.
    let editor: spatialEdit.GSEdit = spatialEdit.GSEdit.editGSNode(gsNode);
    // Select Gaussian points by index (adding them to the current selection).
    let indices: number[] = [];
    for (let i = 1; i <= 50000; i++) {
      indices.push(i);
    }
    editor.selectByIndex(indices);
  });
}
```

#### selectBy2DMask

selectBy2DMask(mask: image.PixelMap): void

Selects Gaussian points via a 2D mask image (adding them to the current selection).

**System capability:** SystemCapability.Graphics.SpatialEdit

**Model restriction:** This API can be used only in the stage model.

**Since**: 26.0.0

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| mask | [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | Yes | Mask image. |

**Example:**

```
import { spatialRender, spatialEdit } from '@kit.SpatialReconKit';
import { Scene, SceneResourceFactory } from '@kit.ArkGraphics3D';
import { resourceManager } from '@kit.LocalizationKit';
import { image } from '@kit.ImageKit';

function SelectBy2DMask(context : Context) : void {
  // Obtain a resource manager.
  const resourceMgr: resourceManager.ResourceManager = context.resourceManager;
  // Load the 3DGS plug-in.
  Scene.getDefaultRenderContext()?.loadPlugin(spatialRender.GSPlugin.PLUGIN_ID);
  // Load the scene.
  Scene.load().then(async (scene: Scene) => {
    let rf: SceneResourceFactory = scene.getResourceFactory();
    // Obtain the GSNode instance.
    let gsNode: spatialRender.GSNode = await rf.createNode({ name: "gs", path: "//gs" })
    // Obtain the GSEdit instance.
    let editor: spatialEdit.GSEdit = spatialEdit.GSEdit.editGSNode(gsNode);
    // Create a PixelMap object via image decoding.
    // 'test.jpg' is only an example. Replace it with the actual one.
    let fileData: Uint8Array = await resourceMgr?.getRawFileContent("test.jpg");
    let imageSource: image.ImageSource = image.createImageSource(fileData?.buffer);
    let pixelMap: image.PixelMap = imageSource.createPixelMapSync();
    imageSource.release();
    // Select Gaussian points via a 2D mask image (adding them to the current selection).
    editor.selectBy2DMask(pixelMap);
  });
}
```

#### invertSelection

invertSelection(): void

Inverts the current selection.

**System capability:** SystemCapability.Graphics.SpatialEdit

**Model restriction:** This API can be used only in the stage model.

**Since**: 26.0.0

**Example:**

```
import { spatialRender, spatialEdit } from '@kit.SpatialReconKit';
import { Scene, SceneResourceFactory } from '@kit.ArkGraphics3D';

function InvertSelection() : void {
  // Load the 3DGS plug-in.
  Scene.getDefaultRenderContext()?.loadPlugin(spatialRender.GSPlugin.PLUGIN_ID);
  // Load the scene.
  Scene.load().then(async (scene: Scene) => {
    let rf: SceneResourceFactory = scene.getResourceFactory();
    // Obtain the GSNode instance.
    let gsNode: spatialRender.GSNode = await rf.createNode({ name: "gs", path: "//gs" })
    // Obtain the GSEdit instance.
    let editor: spatialEdit.GSEdit = spatialEdit.GSEdit.editGSNode(gsNode);
    // Select Gaussian points within a 2D rectangular area (adding them to the current selection).
    let rect: Rect = {x: 0.25, y: 0.25, height: 0.5, width: 0.5};
    editor.selectBy2DBox(rect);
    // Invert the current selection.
    editor.invertSelection();
  });
}
```

#### clearSelection

clearSelection(): void

Clears the current selection.

**System capability:** SystemCapability.Graphics.SpatialEdit

**Model restriction:** This API can be used only in the stage model.

**Since**: 26.0.0

**Example:**

```
import { spatialRender, spatialEdit } from '@kit.SpatialReconKit';
import { Scene, SceneResourceFactory } from '@kit.ArkGraphics3D';

function ClearSelection() : void {
  // Load the 3DGS plug-in.
  Scene.getDefaultRenderContext()?.loadPlugin(spatialRender.GSPlugin.PLUGIN_ID);
  // Load the scene.
  Scene.load().then(async (scene: Scene) => {
    let rf: SceneResourceFactory = scene.getResourceFactory();
    // Obtain the GSNode instance.
    let gsNode: spatialRender.GSNode = await rf.createNode({ name: "gs", path: "//gs" })
    // Obtain the GSEdit instance.
    let editor: spatialEdit.GSEdit = spatialEdit.GSEdit.editGSNode(gsNode);
    // Select Gaussian points within a 2D rectangular area (adding them to the current selection).
    let rect: Rect = {x: 0.25, y: 0.25, height: 0.5, width: 0.5};
    editor.selectBy2DBox(rect);
    // Clear the current selection.
    editor.clearSelection();
  });
}
```

#### transform

transform(matrix: Mat4x4): void

Applies a transformation matrix to the current selection.

**System capability:** SystemCapability.Graphics.SpatialEdit

**Model restriction:** This API can be used only in the stage model.

**Since**: 26.0.0

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| matrix | [Mat4x4](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-scene-types#mat4x423) | Yes | 4x4 transformation matrix. |

**Example:**

```
import { spatialRender, spatialEdit } from '@kit.SpatialReconKit';
import { Mat4x4, Scene, SceneResourceFactory } from '@kit.ArkGraphics3D';

function Transform() : void {
  // Load the 3DGS plug-in.
  Scene.getDefaultRenderContext()?.loadPlugin(spatialRender.GSPlugin.PLUGIN_ID);
  // Load the scene.
  Scene.load().then(async (scene: Scene) => {
    let rf: SceneResourceFactory = scene.getResourceFactory();
    // Obtain the GSNode instance.
    let gsNode: spatialRender.GSNode = await rf.createNode({ name: "gs", path: "//gs" })
    // Obtain the GSEdit instance.
    let editor: spatialEdit.GSEdit = spatialEdit.GSEdit.editGSNode(gsNode);
    // Select Gaussian points within a 2D rectangular area (adding them to the current selection).
    let rect: Rect = {x: 0.25, y: 0.25, height: 0.5, width: 0.5};
    editor.selectBy2DBox(rect);
    // Apply a transformation matrix to the current selection.
    let matrix: Mat4x4 = {
      x: {x: 0.8, y: 0, z: 0, w: 0},
      y: {x: 0, y: 0.8, z: 0, w: 0},
      z: {x: 0, y: 0, z: 0.8, w: 0},
      w: {x: 0, y: 0, z: 0, w: 1}
    };
    editor.transform(matrix);
  });
}
```

#### paint

paint(color: Color, mode: PaintMode): void

Colors the current selection using the specified blending mode.

**System capability:** SystemCapability.Graphics.SpatialEdit

**Model restriction:** This API can be used only in the stage model.

**Since**: 26.0.0

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| color | [Color](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-scene-types#color) | Yes | Color to be applied. |
| mode | [PaintMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/spatial-recon-spatialedit#paintmode) | Yes | Color blending mode. |

**Example:**

```
import { spatialRender, spatialEdit } from '@kit.SpatialReconKit';
import { Color, Scene, SceneResourceFactory } from '@kit.ArkGraphics3D';

function Paint() : void {
  // Load the 3DGS plug-in.
  Scene.getDefaultRenderContext()?.loadPlugin(spatialRender.GSPlugin.PLUGIN_ID);
  // Load the scene.
  Scene.load().then(async (scene: Scene) => {
    let rf: SceneResourceFactory = scene.getResourceFactory();
    // Obtain the GSNode instance.
    let gsNode: spatialRender.GSNode = await rf.createNode({ name: "gs", path: "//gs" })
    // Obtain the GSEdit instance.
    let editor: spatialEdit.GSEdit = spatialEdit.GSEdit.editGSNode(gsNode);
    // Select Gaussian points within a 2D rectangular area (adding them to the current selection).
    let rect: Rect = {x: 0.25, y: 0.25, height: 0.5, width: 0.5};
    editor.selectBy2DBox(rect);
    // Color the current selection using the specified blending mode.
    let color: Color = {
      r: 1.0,
      g: 1.0,
      b: 0.0,
      a: 1.0
    };
    editor.paint(color, spatialEdit.PaintMode.MULTIPLY);
  });
}
```

#### remove

remove(): void

Deletes Gaussian points in the current selection.

**System capability:** SystemCapability.Graphics.SpatialEdit

**Model restriction:** This API can be used only in the stage model.

**Since**: 26.0.0

**Example:**

```
import { spatialRender, spatialEdit } from '@kit.SpatialReconKit';
import { Scene, SceneResourceFactory } from '@kit.ArkGraphics3D';

function Remove() : void {
  // Load the 3DGS plug-in.
  Scene.getDefaultRenderContext()?.loadPlugin(spatialRender.GSPlugin.PLUGIN_ID);
  // Load the scene.
  Scene.load().then(async (scene: Scene) => {
    let rf: SceneResourceFactory = scene.getResourceFactory();
    // Obtain the GSNode instance.
    let gsNode: spatialRender.GSNode = await rf.createNode({ name: "gs", path: "//gs" })
    // Obtain the GSEdit instance.
    let editor: spatialEdit.GSEdit = spatialEdit.GSEdit.editGSNode(gsNode);
    // Select Gaussian points within a 2D rectangular area (adding them to the current selection).
    let rect: Rect = {x: 0.25, y: 0.25, height: 0.5, width: 0.5};
    editor.selectBy2DBox(rect);
    // Delete Gaussian points in the current selection.
    editor.remove();
  });
}
```

#### undo

undo(): void

Undoes the most recent operation. (Multiple calls are supported for consecutive undo.)

**System capability:** SystemCapability.Graphics.SpatialEdit

**Model restriction:** This API can be used only in the stage model.

**Since**: 26.0.0

**Example:**

```
import { spatialRender, spatialEdit } from '@kit.SpatialReconKit';
import { Scene, SceneResourceFactory } from '@kit.ArkGraphics3D';

function undo() : void {
  // Load the 3DGS plug-in.
  Scene.getDefaultRenderContext()?.loadPlugin(spatialRender.GSPlugin.PLUGIN_ID);
  // Load the scene.
  Scene.load().then(async (scene: Scene) => {
    let rf: SceneResourceFactory = scene.getResourceFactory();
    // Obtain the GSNode instance.
    let gsNode: spatialRender.GSNode = await rf.createNode({ name: "gs", path: "//gs" })
    // Obtain the GSEdit instance.
    let editor: spatialEdit.GSEdit = spatialEdit.GSEdit.editGSNode(gsNode);
    // Select Gaussian points within a 2D rectangular area (adding them to the current selection).
    let rect: Rect = {x: 0.25, y: 0.25, height: 0.5, width: 0.5};
    editor.selectBy2DBox(rect);
    // Delete Gaussian points in the current selection.
    editor.remove();
    // Undo the previous operation.
    editor.undo();
  });
}
```

#### getRecommended3DBox

getRecommended3DBox(ori: Vec3, dir: Vec3): Aabb

Obtains the recommended 3D axis-aligned bounding box of an object along a specific ray.

**System capability:** SystemCapability.Graphics.SpatialEdit

**Since**: 26.0.0

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| ori | [Vec3](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-scene-types#vec3) | Yes | Origin coordinates of the ray. |
| dir | Vec3 | Yes | Direction vector of the ray. |

**Returns**

| Type | Description |
| --- | --- |
| Aabb | 3D axis-aligned bounding box (AABB) of the object detected by the ray. |

**Example:**

```
import { spatialRender, spatialEdit } from '@kit.SpatialReconKit';
import { Scene, SceneResourceFactory, Aabb, Vec3 } from '@kit.ArkGraphics3D';

function getRecommended3DBox() : void {
  // Load the 3DGS plug-in.
  Scene.getDefaultRenderContext()?.loadPlugin(spatialRender.GSPlugin.PLUGIN_ID);
  // Load the scene.
  Scene.load().then(async (scene: Scene) => {
    let rf: SceneResourceFactory = scene.getResourceFactory();
    // Obtain the GSNode instance.
    let gsNode: spatialRender.GSNode = await rf.createNode({ name: "gs", path: "//gs" })
    // Obtain the GSEdit instance.
    let editor: spatialEdit.GSEdit = spatialEdit.GSEdit.editGSNode(gsNode);

    let rayOrigin: Vec3 = { x : 0 , y : 0 , z : 0 };
    let rayDirection: Vec3 = { x : 1 , y : 1 , z : 1 };
    // Obtain the bounding box of the object intersected by the ray.
    let aabb: Aabb = editor.getRecommended3DBox(rayOrigin, rayDirection);
  });
}
```

#### removeFloaters

removeFloaters(option: FloaterRemovalParameters): FloaterRemovalTask

Removes floaters from the Gaussian model based on the specified option.

**System capability:** SystemCapability.Graphics.SpatialEdit

**Model restriction:** This API can be used only in the stage model.

**Since:** 26.0.1

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| option | [FloaterRemovalParameters](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/spatial-recon-spatialedit#floaterremovalparameters) | Yes | Option for removing a floater. |

**Returns**

| Type | Description |
| --- | --- |
| [FloaterRemovalTask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/spatial-recon-spatialedit#floaterremovaltask) | Task instance for floater removal. |

**Example:**

```
import { spatialRender, spatialEdit } from '@kit.SpatialReconKit';
import { Scene, SceneResourceFactory } from '@kit.ArkGraphics3D';

function RemoveFloaters() : void {
  // Load the 3DGS plug-in.
  Scene.getDefaultRenderContext()?.loadPlugin(spatialRender.GSPlugin.PLUGIN_ID);
  // Load the scene.
  Scene.load().then(async (scene: Scene) => {
    let rf: SceneResourceFactory = scene.getResourceFactory();
    // Obtain the GSNode instance.
    let gsNode: spatialRender.GSNode = await rf.createNode({ name: "gs", path: "//gs" })
    // Obtain the GSEdit instance.
    let editor: spatialEdit.GSEdit | undefined = spatialEdit.GSEdit.editGSNode(gsNode);
    if (editor) {
      // Remove floaters from the Gaussian model.
      let task: spatialEdit.FloaterRemovalTask =
        editor.removeFloaters({ mode: spatialEdit.FloaterRemovalMode.GS_EDIT_SINGLE_VIEW });
      // Obtain the task result.
      let isSuccess: boolean = await task.isSuccess;
      if (isSuccess) {
        console.info("Floaters removed successfully.");
      } else {
        console.error("Failed to remove floaters.");
      }
    }
  });
}
```

#### destroy

destroy(): void

Explicitly releases native resources corresponding to GSEdit.

**System capability:** SystemCapability.Graphics.SpatialEdit

**Model restriction:** This API can be used only in the stage model.

**Since:** 26.0.1

**Example:**

```
import { spatialRender, spatialEdit } from '@kit.SpatialReconKit';
import { Scene, SceneResourceFactory } from '@kit.ArkGraphics3D';

function Destroy() : void {
  // Load the 3DGS plug-in.
  Scene.getDefaultRenderContext()?.loadPlugin(spatialRender.GSPlugin.PLUGIN_ID);
  // Load the scene.
  Scene.load().then(async (scene: Scene) => {
    let rf: SceneResourceFactory = scene.getResourceFactory();
    // Obtain the GSNode instance.
    let gsNode: spatialRender.GSNode = await rf.createNode({ name: "gs", path: "//gs" })
    // Obtain the GSEdit instance.
    let editor: spatialEdit.GSEdit | undefined = spatialEdit.GSEdit.editGSNode(gsNode);
    // Explicitly release native resources corresponding to GSEdit.
    if (editor) {
      editor.destroy();
    }
  });
}
```

#### saveToPLY

saveToPLY(uri: string): Promise<boolean>

Saves the edited model in PLY format. This API uses a promise to return the result.

**System capability:** SystemCapability.Graphics.SpatialEdit

**Model restriction:** This API can be used only in the stage model.

**Since**: 26.0.0

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| uri | string | Yes | Target file path. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. If the operation is successful, **true** will be returned. Otherwise, **false** will be returned. |

**Example:**

```
import { spatialRender, spatialEdit } from '@kit.SpatialReconKit';
import { Scene, SceneResourceFactory } from '@kit.ArkGraphics3D';

function SaveToPLY(context: Context) : void {
  // Load the 3DGS plug-in.
  Scene.getDefaultRenderContext()?.loadPlugin(spatialRender.GSPlugin.PLUGIN_ID);
  // Load the scene.
  Scene.load().then(async (scene: Scene) => {
    let rf: SceneResourceFactory = scene.getResourceFactory();
    // Obtain the GSNode instance.
    let gsNode: spatialRender.GSNode = await rf.createNode({ name: "gs", path: "//gs" })
    // Obtain the GSEdit instance.
    let editor: spatialEdit.GSEdit = spatialEdit.GSEdit.editGSNode(gsNode);
    // Select Gaussian points within a 2D rectangular area (adding them to the current selection).
    let rect: Rect = {x: 0.25, y: 0.25, height: 0.5, width: 0.5};
    editor.selectBy2DBox(rect);
    // Delete Gaussian points in the current selection.
    editor.remove();
    // Save the edited model in PLY format to the sandbox path /data/storage/el2/base/haps/entry/files.
    // 'edited_model.ply' is only an example. Replace it with the actual one.
    let filePath: string = context.filesDir + "edited_model.ply";
    let result: boolean = await editor.saveToPLY(filePath);
    if (result) {
      console.info("Saved successfully.");
    } else {
      console.error ("Saving failed.");
    }
  });
}
```

#### extract3DMainBody

extract3DMainBody(pressPoint: Vec2): Promise<boolean>

Extracts the 3D subject based on the pressed point set. Upon completion, the extracted results will overwrite the in-memory GSNode data. This API uses a promise to return the result.

This API can only be called independently and cannot be used together with other **Edit** APIs such as **saveToPly** and **paint**.

This API depends on the camera parameters in the input model. Currently, only GLB model files are supported.

After this API is successfully called, the model will be automatically re-rendered. You do not need to manually call the redrawing API. Otherwise, the drawing may fail.

**System capability:** SystemCapability.Graphics.SpatialEdit

**Model restriction:** This API can be used only in the stage model.

**Since**: 26.0.0

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| pressPoint | [Vec2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-scene-types#vec2) | Yes | Screen coordinates, which are used to specify the position of the subject to be extracted. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. If the operation is successful, **true** will be returned. Otherwise, **false** will be returned. |

**Example:**

```
import { spatialRender, spatialEdit } from '@kit.SpatialReconKit';
import { Scene, SceneResourceFactory, Vec2 } from '@kit.ArkGraphics3D';

function extract3DMainBody() : void {
  // Load the 3DGS plug-in.
  Scene.getDefaultRenderContext()?.loadPlugin(spatialRender.GSPlugin.PLUGIN_ID);
  // Load the scene.
  Scene.load().then(async (scene: Scene) => {
    let rf: SceneResourceFactory = scene.getResourceFactory();
    // Obtain the GSNode instance.
    let gsNode: spatialRender.GSNode = await rf.createNode({ name: "gs", path: "//gs" });
    // Obtain the GSEdit instance.
    let editor: spatialEdit.GSEdit = spatialEdit.GSEdit.editGSNode(gsNode);

    let pressPoint: Vec2 = { x: 0.5, y: 0.5 };
    // Extract the 3D object at the position.
    let result: boolean = await editor.extract3DMainBody(pressPoint);
  });
}
```
