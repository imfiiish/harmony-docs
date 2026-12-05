---
title: "Interface (MapPolyline)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mappolyline
fileName: map-map-mappolyline
lang: en
section: "Guides and API references > API references > Application Services > Map Kit > ArkTS APIs > map (Map Display)"
updated: "2026-12-02 11:55:15"
---
# Interface (MapPolyline)

#### Modules to Import

```
import { map, mapCommon } from '@kit.MapKit';
```

#### MapPolyline

MapPolyline, which inherits from [BaseOverlay](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-baseoverlay). An instance of this type will be returned when the [addPolyline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#addpolyline) method in the map.[MapComponentController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller) class is called.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Example:**

```
import { image } from '@kit.ImageKit';

// Store images in an array.
let customTextures: Array<ResourceStr | image.PixelMap> = new Array();
// The icons are stored in the resources/rawfile directory.
customTextures.push('icon/img.png');
customTextures.push('icon/img_1.png');
let cusIndexNumber: Array<number> = new Array();
// The length of the cusIndexNumber array must be the same as the number of MapPolyline points. The array element content corresponds to the subscripts of customTextures. Images are stored from the second element in the array.
cusIndexNumber.push(0, 0, 1);
let polylineOption: mapCommon.MapPolylineOptions = {
  points: [
    { latitude: 31.68, longitude: 118.166 },
    { latitude: 31.48, longitude: 118.366 },
    { latitude: 31.28, longitude: 118.766 }
  ],
  customTextures: customTextures,
  customTextureIndexes: cusIndexNumber
};
let mapPolyline = await this.mapController.addPolyline(polylineOption);
```

#### getColor

getColor(): number

Obtains the color of a MapPolyline.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Returns:**

| Type | Description |
| --- | --- |
| number | Color in ARGB format. |

**Example:**

```
let color: number = mapPolyline.getColor();
```

#### getColors

getColors(): Array<number>

Obtains colors of segments of a MapPolyline.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Returns:**

| Type | Description |
| --- | --- |
| Array<number> | Array of colors of segments in a MapPolyline. |

**Example:**

```
let colors: Array<number> = mapPolyline.getColors();
```

#### getEndCap

getEndCap(): mapCommon.CapStyle

Obtains the end cap style of a MapPolyline.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Returns:**

| Type | Description |
| --- | --- |
| [mapCommon.CapStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#capstyle) | End cap style of a MapPolyline. |

**Example:**

```
let endCap: mapCommon.CapStyle = mapPolyline.getEndCap();
```

#### getJointType

getJointType(): mapCommon.JointType

Obtains the joint type of all vertices of a MapPolyline, except the start and end vertices.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Returns:**

| Type | Description |
| --- | --- |
| [mapCommon.JointType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#jointtype) | Joint type of all vertices of a MapPolyline, except the start and end vertices. |

**Example:**

```
let jointType: mapCommon.JointType = mapPolyline.getJointType();
```

#### getPatterns

getPatterns(): Array<mapCommon.PatternItem>

Obtains the patterns of a MapPolyline.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Returns:**

| Type | Description |
| --- | --- |
| Array<[mapCommon.PatternItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#patternitem)> | Patterns of a MapPolyline. |

**Example:**

```
let patterns: Array<mapCommon.PatternItem> = mapPolyline.getPatterns();
```

#### getPoints

getPoints(): Array<mapCommon.LatLng>

Obtains the vertex coordinates of a MapPolyline.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Returns:**

| Type | Description |
| --- | --- |
| Array<[mapCommon.LatLng](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#latlng)> | Vertex coordinates of a MapPolyline. |

**Example:**

```
let points: Array<mapCommon.LatLng> = mapPolyline.getPoints();
```

#### getStartCap

getStartCap(): mapCommon.CapStyle

Obtains the start cap style of a MapPolyline.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Returns:**

| Type | Description |
| --- | --- |
| [mapCommon.CapStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#capstyle) | Start cap style of a MapPolyline. |

**Example:**

```
let startCap: mapCommon.CapStyle = mapPolyline.getStartCap();
```

#### getWidth

getWidth(): number

Obtains the width of a MapPolyline.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Returns:**

| Type | Description |
| --- | --- |
| number | Width of a MapPolyline, in pixels. |

**Example:**

```
let width: number = mapPolyline.getWidth();
```

#### isClickable

isClickable(): boolean

Checks whether a MapPolyline is tappable.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Returns:**

| Type | Description |
| --- | --- |
| boolean | Indicates whether a MapPolyline is tappable. - **true**: yes - **false**: no |

**Example:**

```
let isClickable: boolean = mapPolyline.isClickable();
```

#### isGeodesic

isGeodesic(): boolean

Checks whether segments of a MapPolyline are geodesics.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Returns:**

| Type | Description |
| --- | --- |
| boolean | Indicates whether segments of a MapPolyline are geodesics. - **true**: yes - **false**: no |

**Example:**

```
let isGeodesic: boolean = mapPolyline.isGeodesic();
```

#### isGradient

isGradient(): boolean

Checks whether a MapPolyline is gradient.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Returns:**

| Type | Description |
| --- | --- |
| boolean | Indicates whether a MapPolyline is gradient. - **true**: yes - **false**: no |

**Example:**

```
let isGradient: boolean = mapPolyline.isGradient();
```

#### setClickable

setClickable(clickable: boolean): void

Sets whether a MapPolyline is tappable.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Parameters:**

| Name | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| clickable | boolean | Yes | Indicates whether a MapPolyline is tappable. Invalid values are not processed. - **true**: yes - **false**: no |

**Example:**

```
mapPolyline.setClickable(true);
```

#### setColor

setColor(color: number): void

Sets the color of a MapPolyline.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Parameters:**

| Name | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| color | number | Yes | Color in ARGB format. Invalid values are not processed. |

**Example:**

```
mapPolyline.setColor(0xff000000);
```

#### setColors

setColors(colors: Array<number>): void

Sets colors for segments of a MapPolyline.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Parameters:**

| Name | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| colors | Array<number> | Yes | Array of segment colors in ARGB format. Invalid values are not processed. |

**Example:**

```
mapPolyline.setColors([0xffffff00, 0xff000000]);
```

#### setEndCap

setEndCap(endCap: mapCommon.CapStyle): void

Sets the end cap style of a MapPolyline.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Parameters:**

| Name | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| endCap | [mapCommon.CapStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#capstyle) | Yes | End cap style of a MapPolyline. Invalid values are not processed. |

**Example:**

```
mapPolyline.setEndCap(mapCommon.CapStyle.BUTT);
```

#### setGeodesic

setGeodesic(geodesic: boolean): void

Sets whether to draw each segment of a MapPolyline as a geodesic.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Parameters:**

| Name | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| geodesic | boolean | Yes | Indicates whether to draw each segment of a MapPolyline as a geodesic. Invalid values are not processed. - **true**: yes - **false**: no |

**Example:**

```
mapPolyline.setGeodesic(true);
```

#### setGradient

setGradient(gradient: boolean): void

Sets whether a MapPolyline is gradient. It takes effect only when the MapPolyline color is specified.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Parameters:**

| Name | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| gradient | boolean | Yes | Indicates whether to enable the gradient attribute of a MapPolyline. Invalid values are not processed. - **true**: yes - **false**: no |

**Example:**

```
mapPolyline.setGradient(true);
```

#### setJointType

setJointType(jointType: mapCommon.JointType): void

Sets the joint type of all vertices of a MapPolyline, except the start and end vertices.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Parameters:**

| Name | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| jointType | [mapCommon.JointType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#jointtype) | Yes | Joint type. Invalid values are not processed. |

**Example:**

```
mapPolyline.setJointType(mapCommon.JointType.DEFAULT);
```

#### setPatterns

setPatterns(patterns: Array<mapCommon.PatternItem>): void

Sets patterns of a MapPolyline.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Parameters:**

| Name | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| patterns | Array<[mapCommon.PatternItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#patternitem)> | Yes | Array of [PatternItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#patternitem) objects. Invalid values are not processed. |

**Example:**

```
let linePattern: Array<mapCommon.PatternItem> = [
  { type: mapCommon.PatternItemType.DASH, length: 100 },
  { type: mapCommon.PatternItemType.DOT, length: 100 },
  { type: mapCommon.PatternItemType.GAP, length: 100 }
];
mapPolyline.setPatterns(linePattern);
```

#### setPoints

setPoints(points: Array<mapCommon.LatLng>): void

Sets the vertex coordinates of a MapPolyline.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Parameters:**

| Name | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| points | Array<[mapCommon.LatLng](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#latlng)> | Yes | Array of vertices of a MapPolyline. A MapPolyline is open by default. To form a closed MapPolyline, its start and end vertices must coincide. |

**Example:**

```
let points: Array<mapCommon.LatLng> = [
  { latitude: 31.18, longitude: 118.766 },
  { latitude: 31.38, longitude: 118.366 },
  { latitude: 31.68, longitude: 118.566 },
  { latitude: 31.98, longitude: 118.266 },
  { latitude: 31.88, longitude: 118.866 }
];
mapPolyline.setPoints(points);
```

#### setStartCap

setStartCap(startCap: mapCommon.CapStyle): void

Sets the start cap style of a MapPolyline.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Parameters:**

| Name | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| startCap | [mapCommon.CapStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#capstyle) | Yes | Start cap style of a MapPolyline. Invalid values are not processed. |

**Example:**

```
mapPolyline.setStartCap(mapCommon.CapStyle.BUTT);
```

#### setWidth

setWidth(width: number): void

Sets the width of a MapPolyline.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 4.1.0(11).

**System capability:** SystemCapability.Map.Core

**Since:** 4.1.0(11)

**Parameters:**

| Name | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| width | number | Yes | Width of a MapPolyline, in pixels. The value must be greater than or equal to 0. Invalid values are not processed. |

**Example:**

```
mapPolyline.setWidth(20);
```

#### setCustomTexture

setCustomTexture(customTexture: ResourceStr | image.PixelMap): Promise<void>

Sets the texture of a MapPolyline. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 5.0.0(12).

**System capability:** SystemCapability.Map.Core

**Since:** 5.0.0(12)

**Parameters:**

| Name | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| customTexture | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) \| [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | Yes | Texture of a MapPolyline. You are advised to use an image with a transparent background as the texture. Invalid values are not processed. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example:**

```
// The icons are stored in the resources/rawfile directory.
await mapPolyline.setCustomTexture("icon/naviline_arrow.png");
```

#### setCustomTexture

setCustomTexture(customTexture: ResourceStr | image.PixelMap, isTextureMappingUsed: boolean): Promise<void>

Sets the texture of a MapPolyline. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 5.0.3(15).

**System capability:** SystemCapability.Map.Core

**Since:** 5.0.3(15)

**Parameters:**

| Name | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| customTexture | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) \| [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | Yes | Texture of a MapPolyline. You are advised to use an image with a transparent background as the texture. Invalid values are not processed. |
| isTextureMappingUsed | boolean | Yes | Indicates whether to use texture mapping for texture drawing. Invalid values are not processed. - **true**: yes - **false**: no. It is recommended that the texture have no background color (using a transparent background). |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example:**

```
// The icon must be stored in the resources/rawfile directory.
await mapPolyline.setCustomTexture("icon/naviline_arrow.png", true);
```

#### setCustomTextureIndexes

setCustomTextureIndexes(customTextureIndexes: number[]): Promise<void>

Dynamically sets custom texture indexes. After textures set, this API can dynamically apply the existing texture resources to each MapPolyline segment. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 5.0.3(15).

**System capability:** SystemCapability.Map.Core

**Since:** 5.0.3(15)

**Parameters:**

| Name | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| customTextureIndexes | number[] | Yes | Texture indexes corresponding to each coordinate. The array length must be the same as the number of points. The elements in the array must be natural numbers. Invalid values are not processed. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example:**

```
await mapPolyline.setCustomTextureIndexes([0,1,0]);
```

#### addLineText

addLineText(lineText: mapCommon.LineText): void

Adds line text to a MapPolyline.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.Map.Core

**Since:** 26.0.0

**Parameters:**

| Name | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| lineText | [mapCommon.LineText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-common#linetext) | Yes | Line text parameter of a MapPolyline. If an invalid value is passed, this API will not respond. **Note:** In 3D globe view, the line text of a MapPolyline is not supported. |

**Example:**

```
let textLine: mapCommon.LineText = {
  lineNames: ['First text segment', 'Second text segment'],
  lineNameIndexes: [0, 1, 1, 2],
  nameOnRight: false,
  color: 0xFF000000,
  fontSize: 15,
  strokeColor: 0xFFFFFFFF,
  fontStyle: 0
};
mapPolyline.addLineText(textLine);
```

#### removeLineText

removeLineText(): void

Deletes text from a MapPolyline.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability:** SystemCapability.Map.Core

**Since:** 26.0.0

**Example:**

```
mapPolyline.removeLineText();
```
