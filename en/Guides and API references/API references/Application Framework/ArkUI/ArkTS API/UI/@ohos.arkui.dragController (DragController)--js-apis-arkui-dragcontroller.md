---
title: "@ohos.arkui.dragController (DragController)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-dragcontroller
fileName: js-apis-arkui-dragcontroller
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI"
updated: "2026-12-02 11:57:11"
---
# @ohos.arkui.dragController (DragController)

This module provides APIs for initiating drag actions. When receiving a gesture event, such as a touch or long-press event, an application can initiate a drag action and carry drag information therein. It is suitable for scenarios where the application needs to independently control the timing of drag initiation, drag preview effects, and drag data transfer, implementing more flexible custom drag interactions.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The APIs of this module can be used only in the stage model.
- The functionality of this module depends on UI context. This means that the APIs of this module cannot be used where [the UI context is ambiguous](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#ambiguous-ui-context). For details, see [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- You can preview how this component looks on a real device, but not in DevEco Studio Previewer.

#### Modules to Import

```
import { dragController } from '@kit.ArkUI';
```

#### dragController.executeDrag(deprecated)

executeDrag(custom: CustomBuilder | DragItemInfo, dragInfo: DragInfo, callback: AsyncCallback<DragEventParam>): void

Initiates a drag action, with the object to be dragged and the drag information passed in. This API uses an asynchronous callback to return the result.

- This API is supported since API version 10 and deprecated since API version 18. You are advised to use [executeDrag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-dragcontroller#executedrag11) instead. Before calling this API, you need to obtain the [DragController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-dragcontroller) instance using the [getDragController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getdragcontroller11) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 11, you can use the [getDragController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getdragcontroller11) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [DragController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-dragcontroller) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| custom | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) \| [DragItemInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#dragiteminfo) | Yes | Object to be dragged. **NOTE** The global builder is not supported. If the [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image) component is used in the builder, enable synchronous loading whenever possible, that is, set the [syncLoad](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#syncload8) attribute of **Image** to **true**. The builder is used only to generate the image displayed during the current dragging. If the root component of the builder has zero width or height, it will cause failure in drag image generation, which in turn breaks the entire drag operation. Changes to the builder, if any, apply to the next dragging, but not to the current dragging. |
| dragInfo | [DragInfo](#draginfo) | Yes | Drag information. |
| callback | [AsyncCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#asynccallback)<[DragEventParam](#drageventparam12)> | Yes | Callback function. If the operation is successful, **err** is **undefined** and **data** is the **DragEventParam** object obtained. Otherwise, **err** is an error object. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100001 | Internal handling failed. |

**Example**

You are advised to use [getDragController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getdragcontroller11) in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the **DragController** object associated with the current UI context.

```
import { dragController } from '@kit.ArkUI';
import { unifiedDataChannel } from '@kit.ArkData';

class DragInfo {
  event: DragEvent | undefined = undefined;
  extraParams: string = '';
}

@Entry
@Component
struct DragControllerPage {
  @State text: string = ''

  @Builder
  DraggingBuilder() {
    Column() {
      Text('DraggingBuilder')
        .fontColor(Color.White)
        .fontSize(12)
    }
    .width(100)
    .height(100)
    .backgroundColor(Color.Blue)
  }

  build() {
    Column() {
      Button('touch to execute drag')
        .margin(10)
        .onTouch((event?: TouchEvent) => {
          if (event) {
            if (event.type == TouchType.Down) {
              let text = new unifiedDataChannel.PlainText();
              text.textContent = 'drag text'
              text.abstract = 'abstract'
              let unifiedData = new unifiedDataChannel.UnifiedData(text)

              let dragInfo: dragController.DragInfo = {
                pointerId: 0,
                data: unifiedData,
                extraParams: ''
              }
              let eve: DragInfo = new DragInfo();
              this.getUIContext().getDragController().executeDrag(() => {
                this.DraggingBuilder()
              }, dragInfo, (err, eve) => { // You are advised to use this.getUIContext().getDragController().executeDrag().
                if (eve.event) {
                  if (eve.event.getResult() == DragResult.DRAG_SUCCESSFUL) {
                    // ...
                  } else if (eve.event.getResult() == DragResult.DRAG_FAILED) {
                    // ...
                  }
                }
              })
            }
          }
        })
      Text(this.text)
        .height(100)
        .width(150)
        .margin({ top: 20 })
        .border({ color: Color.Black, width: 1 })
        .onDrop((dragEvent?: DragEvent) => {
          if (dragEvent) {
            let records: Array<unifiedDataChannel.UnifiedRecord> = dragEvent.getData().getRecords();
            let plainText: unifiedDataChannel.PlainText = records[0] as unifiedDataChannel.PlainText;
            this.text = plainText.textContent;
          }
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/9IhBhq8MRTq34sRO5k4jdg/en-us_image_0000002800270766.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130521Z&HW-CC-Expire=31536000000&HW-CC-Sign=7238246DBDF886711A8D884D4CBE3F28B13819172172816EE9B2335BF38E4CC4)

#### dragController.executeDrag(deprecated)

executeDrag(custom: CustomBuilder | DragItemInfo, dragInfo: DragInfo): Promise<DragEventParam>

Initiates a drag action, with the object to be dragged and the drag information passed in. This API uses a promise to return the result.

- This API is supported since API version 10 and deprecated since API version 18. You are advised to use [executeDrag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-dragcontroller#executedrag11-1) instead. Before calling this API, you need to obtain the [DragController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-dragcontroller) instance using the [getDragController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getdragcontroller11) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 11, you can use the [getDragController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getdragcontroller11) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [DragController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-dragcontroller) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| custom | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) \| [DragItemInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#dragiteminfo) | Yes | Object to be dragged. |
| dragInfo | [DragInfo](#draginfo) | Yes | Drag information. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[DragEventParam](#drageventparam12)> | Promise used to return the result when the drag ends. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100001 | Internal handling failed. |

**Example**

You are advised to use [getDragController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getdragcontroller11) in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the **DragController** object associated with the current UI context.

```
import { dragController } from '@kit.ArkUI';
import { image } from '@kit.ImageKit';
import { unifiedDataChannel } from '@kit.ArkData';

class DragInfo {
  event: DragEvent | undefined = undefined;
  extraParams: string = '';
}

@Entry
@Component
struct DragControllerPage {
  @State pixmap: image.PixelMap | undefined = undefined
  @State text: string = ''

  @Builder
  DraggingBuilder() {
    Column() {
      Text("DraggingBuilder")
        .fontColor(Color.White)
    }
    .width(100)
    .height(100)
    .backgroundColor(Color.Blue)
  }

  @Builder
  PixmapBuilder() {
    Column() {
      Text("PixmapBuilder")
        .fontColor(Color.White)
        .fontSize(15)
    }
    .width(100)
    .height(100)
    .backgroundColor(Color.Blue)
  }

  aboutToAppear() {
    let pb: CustomBuilder = (): void => {
      this.PixmapBuilder()
    }
    this.getUIContext().getComponentSnapshot().createFromBuilder(pb).then((pix: image.PixelMap) => {
      this.pixmap = pix;
    })
  }

  build() {
    Column() {
      Button('touch to execute drag')
        .margin(10)
        .onTouch((event?: TouchEvent) => {
          if (event) {
            if (event.type == TouchType.Down) {
              let text = new unifiedDataChannel.PlainText()
              text.textContent = 'drag text'
              text.abstract = 'abstract'
              let unifiedData = new unifiedDataChannel.UnifiedData(text)

              let dragInfo: dragController.DragInfo = {
                pointerId: 0,
                data: unifiedData,
                extraParams: ''
              }
              let dragItemInfo: DragItemInfo = {
                pixelMap: this.pixmap,
                builder: () => {
                  this.DraggingBuilder()
                },
                extraInfo: "DragItemInfoTest"
              }
              let eve: DragInfo = new DragInfo();
              this.getUIContext()
                .getDragController()
                .executeDrag(dragItemInfo, dragInfo) // You are advised to use this.getUIContext().getDragController().executeDrag().
                .then((eve) => {
                  if (eve.event.getResult() == DragResult.DRAG_SUCCESSFUL) {
                    // ...
                  } else if (eve.event.getResult() == DragResult.DRAG_FAILED) {
                    // ...
                  }
                })
                .catch((err: Error) => {
                })
            }
          }
        })
      Text(this.text)
        .height(100)
        .width(150)
        .margin({ top: 20 })
        .border({ color: Color.Black, width: 1 })
        .onDrop((dragEvent?: DragEvent) => {
          if (dragEvent) {
            let records: Array<unifiedDataChannel.UnifiedRecord> = dragEvent.getData().getRecords();
            let plainText: unifiedDataChannel.PlainText = records[0] as unifiedDataChannel.PlainText;
            this.text = plainText.textContent;
          }
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/TaSfe8YKSv6gw845X_SkjA/en-us_image_0000002800110830.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130521Z&HW-CC-Expire=31536000000&HW-CC-Sign=052DA91039516E16DE530FB0DF6221FE4C2B8E7762100057071638D3EC2AE880)

#### DragInfo

Defines the attributes required for initiating a drag action and information carried in the dragging process.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| pointerId | number | No | No | ID of the touch point on the screen when drag starts. The value is an integer in the range [0, 9]. **Atomic service API:** This API can be used in atomic services since API version 12. |
| data | [unifiedDataChannel.UnifiedData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-unifieddatachannel#unifieddata) | No | Yes | Data carried during the drag process. When both this parameter and **dataLoadParams** are set, **dataLoadParams** takes effect. The default value is null. **Atomic service API:** This API can be used in atomic services since API version 12. |
| extraParams | string | No | Yes | Extra information for the drag event. The specific functionality is not implemented yet. The default value is null. **Atomic service API:** This API can be used in atomic services since API version 12. |
| touchPoint11+ | [TouchPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#touchpoint11) | No | Yes | Coordinates of the touch point. If this parameter is not set, the touch point is centered horizontally and shifted downward by 20% from the top. **Atomic service API:** This API can be used in atomic services since API version 12. |
| previewOptions11+ | [DragPreviewOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-drag-drop#dragpreviewoptions11-1) | No | Yes | Processing mode of the drag preview backdrop and display of the badge count during the drag process. Pass this parameter when you need to customize the drag preview backdrop effect or the badge count display mode. If this parameter is not passed, the system default drag preview backdrop processing mode and badge count display policy are used. **Atomic service API:** This API can be used in atomic services since API version 12. |
| autoHideComponentUniqueIds | number \| number[] | No | Yes | Unique IDs of the components that are automatically hidden by the system during proactive dragging. A single unique ID or an array of unique IDs is supported. After proactive dragging is successfully initiated, the system automatically hides the target components before displaying the drag preview window. If the proactive dragging source itself also needs to be hidden, its unique ID must be passed as well. The unique ID of a component can be obtained through [UIContext.getFrameNodeById()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getframenodebyid12) together with [FrameNode.getUniqueId()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#getuniqueid12). You need to restore the component display state as needed in the drag end callback. **Since:** 26.0.0 **Atomic service API:** This API can be used in atomic services since API version 26.0.0. **Model restriction:** This API can be used only in the stage model. |
| dataLoadParams20+ | [unifiedDataChannel.DataLoadParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-unifieddatachannel#dataloadparams20) | No | Yes | Parameters for deferred data loading by the drag initiator. This API provides data loading parameters to the system instead of directly passing complete data objects. When the user drags data to the target application and releases it, the system uses these parameters to request the actual data from the drag initiator. When both **dataLoadParams** and **data** are set, dataLoadParams takes effect. The default value is null. **Atomic service API:** This API can be used in atomic services since API version 20. |

**Example**

In this example, the **autoHideComponentUniqueIds** attribute of [DragInfo](#draginfo) is used to automatically hide the specified component after the proactive dragging is successfully initiated.

The **autoHideComponentUniqueIds** attribute is added for **DragInfo** since API version 26.0.0.

```
import { dragController } from '@kit.ArkUI';
import { unifiedDataChannel } from '@kit.ArkData';

@Entry
@Component
struct DragInfoAutoHideSample {
  @State sourceVisibility: Visibility = Visibility.Visible;
  @State badgeVisibility: Visibility = Visibility.Visible;
  @State statusText: string = 'Status: waiting for proactive dragging'

  @Builder
  PreviewBuilder() {
    Text('Drag Preview')
      .width(140)
      .height(60)
      .backgroundColor('#3F51B5')
      .borderRadius(10)
      .fontColor(Color.White);
  }

  private buildData(content: string): unifiedDataChannel.UnifiedData {
    let plainText = new unifiedDataChannel.PlainText();
    plainText.textContent = content;
    plainText.abstract = content;
    return new unifiedDataChannel.UnifiedData(plainText);
  }

  private collectHideIds(): number[] {
    let hideIds: number[] = [];
    let sourceNode = this.getUIContext().getFrameNodeById('active_source');
    let badgeNode = this.getUIContext().getFrameNodeById('active_badge');
    if (sourceNode?.getUniqueId() !== undefined) {
      hideIds.push(sourceNode.getUniqueId());
    }
    if (badgeNode?.getUniqueId() !== undefined) {
      hideIds.push(badgeNode.getUniqueId());
    }
    return hideIds;
  }

  private hideTargets(): void {
    this.sourceVisibility = Visibility.Hidden;
    this.badgeVisibility = Visibility.Hidden;
    this.statusText = 'Status: Proactively dragging. The target component has been hidden.';
  }

  private restoreTargets(): void {
    this.sourceVisibility = Visibility.Visible;
    this.badgeVisibility = Visibility.Visible;
    this.statusText = 'Status: Dragging ended. The component has been displayed.';
  }

  build() {
    Column({ space: 12 }) {
      Text(this.statusText)
        .width('100%')
        .fontSize(14)
        .fontColor('#BF360C');

      Row({ space: 12 }) {
        Column() {
          Text('Proactive dragging source')
            .fontColor(Color.White)
            .fontWeight(FontWeight.Medium);
          Text('id: active_source')
            .fontSize(10)
            .fontColor('#E8F5E9');
        }
          .id('active_source')
          .width(140)
          .height(90)
          .backgroundColor('#2E7D32')
          .borderRadius(12)
          .justifyContent(FlexAlign.Center)
          .visibility(this.sourceVisibility);

        Column() {
          Text('Follow the hidden component')
            .fontColor(Color.White)
            .fontWeight(FontWeight.Medium);
          Text('id: active_badge')
            .fontSize(10)
            .fontColor('#E3F2FD');
        }
          .id('active_badge')
          .width(140)
          .height(90)
          .backgroundColor('#1565C0')
          .borderRadius(12)
          .justifyContent(FlexAlign.Center)
          .visibility(this.badgeVisibility);
      }

      Button ('Initiate Drag')
        .width('100%')
        .height(56)
        .backgroundColor('#FF8F00')
        .onTouch((touchEvent) => {
          if (!touchEvent || touchEvent.type !== TouchType.Down) {
            return;
          }
          let hideIds = this.collectHideIds();
          let dragInfo: dragController.DragInfo = {
            pointerId: 0,
            data: this.buildData('active drag data'),
            extraParams: '',
            autoHideComponentUniqueIds: hideIds
          };
          this.hideTargets();
          this.getUIContext().getDragController().executeDrag(() => {
            this.PreviewBuilder();
          }, dragInfo, () => {
            this.restoreTargets();
          });
        })
    }
    .width('100%')
    .padding(16)
  }
}
```

#### dragController.createDragAction(deprecated)

createDragAction(customArray: Array<CustomBuilder | DragItemInfo>, dragInfo: DragInfo): DragAction

Creates a drag action object for initiating drag and drop operations. You need to explicitly specify one or more drag previews, the drag data, and the drag handle point. If a drag operation initiated by an existing drag action object is not completed, no new object can be created, and calling the API will throw an exception. After the lifecycle of the drag action object ends, the callback functions registered on this object become invalid. Therefore, it is necessary to hold this object within a longer scope and replace the old value with a new object returned by **createDragAction** before each drag initiation.

- This API is supported since API version 11 and deprecated since API version 18. You are advised to use [createDragAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-dragcontroller#createdragaction11) instead. Before calling this API, you need to obtain the [DragController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-dragcontroller) instance using the [getDragController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getdragcontroller11) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 11, you can use the [getDragController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getdragcontroller11) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [DragController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-dragcontroller) object associated with the current UI context.
- For optimal drag and drop performance, limit the number of drag previews.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| customArray | Array<[CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) \| [DragItemInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#dragiteminfo)> | Yes | Object to be dragged. |
| dragInfo | [DragInfo](#draginfo) | Yes | Drag information. |

**Return value**

| Type | Description |
| --- | --- |
| [DragAction](#dragaction11) | **DragAction** object, which is used to subscribe to drag state changes and start the drag service. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2.Incorrect parameters types; 3. Parameter verification failed. |
| 100001 | Internal handling failed. |

**Example**

You are advised to use [getDragController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getdragcontroller11) in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the **DragController** object associated with the current UI context.

```
import { dragController } from '@kit.ArkUI';
import { image } from '@kit.ImageKit';
import { unifiedDataChannel } from '@kit.ArkData';

@Entry
@Component
struct DragControllerPage {
  @State pixmap: image.PixelMap | null = null
  @State text: string = ''
  private dragAction: dragController.DragAction | null = null;
  customBuilders: Array<CustomBuilder | DragItemInfo> = new Array<CustomBuilder | DragItemInfo>();

  @Builder
  DraggingBuilder() {
    Column() {
      Text("DraggingBuilder")
        .fontColor(Color.White)
        .fontSize(12)
    }
    .width(100)
    .height(100)
    .backgroundColor(Color.Blue)
  }

  build() {
    Column() {

      Column() {
        Text(this.text)
          .width('100%')
          .height('100%')
          .fontColor(Color.White)
          .fontSize(18)
          .onDrop((dragEvent?: DragEvent) => {
            if (dragEvent) {
              let records: Array<unifiedDataChannel.UnifiedRecord> = dragEvent.getData().getRecords();
              let plainText: unifiedDataChannel.PlainText = records[0] as unifiedDataChannel.PlainText;
              this.text = plainText.textContent;
            }
          })
      }
      .width(100)
      .height(100)
      .backgroundColor(Color.Red)
      .margin(10)

      Button('Drag Multiple Objects').onTouch((event?: TouchEvent) => {
        if (event) {
          if (event.type == TouchType.Down) {
            console.info("multi drag Down by listener");
            this.customBuilders.splice(0, this.customBuilders.length);
            this.customBuilders.push(() => {
              this.DraggingBuilder()
            });
            this.customBuilders.push(() => {
              this.DraggingBuilder()
            });
            this.customBuilders.push(() => {
              this.DraggingBuilder()
            });
            let text = new unifiedDataChannel.PlainText()
            text.textContent = 'drag text'
            let unifiedData = new unifiedDataChannel.UnifiedData(text)
            let dragInfo: dragController.DragInfo = {
              pointerId: 0,
              data: unifiedData,
              extraParams: ''
            }
            try {
              this.dragAction = this.getUIContext()
                .getDragController()
                .createDragAction(this.customBuilders,
                  dragInfo) // You are advised to use this.getUIContext().getDragController().createDragAction().
              if (!this.dragAction) {
                console.info("listener dragAction is null");
                return
              }
              this.dragAction.on('statusChange', (dragAndDropInfo: dragController.DragAndDropInfo) => {
                if (dragAndDropInfo.status == dragController.DragStatus.STARTED) {
                  console.info("drag has start");
                } else if (dragAndDropInfo.status == dragController.DragStatus.ENDED) {
                  console.info("drag has end");
                  if (!this.dragAction) {
                    return
                  }
                  this.dragAction.off('statusChange')
                }
              })
              this.dragAction.startDrag().then(() => {
              }).catch((err: Error) => {
                console.error(`Failed to start drag. Code: ${err.code}, message: ${err.message}`);
              })
            } catch (err) {
              console.error(`Failed to create dragAction. Code: ${err.code}, message: ${err.message}`);
            }
          }
        }
      }).margin({ top: 20 })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/Rqdxn42eTQaSeWbdeOocvA/en-us_image_0000002828550721.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130521Z&HW-CC-Expire=31536000000&HW-CC-Sign=1BD1A42A3896971593CA4B5ACD8FCC1091B537D25ED606851E7ED4A0F0AAA576)

#### DragAction11+

Implements a **DragAction** object to subscribe to drag state changes and start the drag service.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### startDrag11+

startDrag(): Promise<void>

Starts the drag service. This API is suitable for scenarios where a **DragAction** object is created through **createDragAction** to proactively initiate multi-object drag or customize the drag backdrop. This API uses a promise to return the result.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

| ID | Error Message |
| --- | --- |
| 100001 | Internal handling failed. |

**Example 1**

You are advised to use [getDragController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getdragcontroller11) in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the **DragController** object associated with the current UI context.

```
import { dragController } from '@kit.ArkUI';
import { unifiedDataChannel } from '@kit.ArkData';

@Entry
@Component
struct DragControllerPage {
  private dragAction: dragController.DragAction | null = null;
  customBuilders: Array<CustomBuilder | DragItemInfo> = new Array<CustomBuilder | DragItemInfo>();

  @Builder
  draggingBuilder() {
    Column() {
      Text('DraggingBuilder')
        .fontColor(Color.White)
        .fontSize(12)
    }
    .width(100)
    .height(100)
    .backgroundColor(Color.Blue)
  }

  build() {
    Column() {
      Button('touch to execute drag').onTouch((event?: TouchEvent) => {
        if (event) {
          if (event.type == TouchType.Down) {
            this.customBuilders.splice(0, this.customBuilders.length);
            this.customBuilders.push(() => {
              this.draggingBuilder();
            });
            let text = new unifiedDataChannel.PlainText()
            text.textContent = 'drag text'
            let unifiedData = new unifiedDataChannel.UnifiedData(text)
            let dragInfo: dragController.DragInfo = {
              pointerId: 0,
              data: unifiedData,
              extraParams: ''
            }
            try {
              this.dragAction = this.getUIContext()
                .getDragController()
                .createDragAction(this.customBuilders,
                  dragInfo) // You are advised to use this.getUIContext().getDragController().createDragAction().
              if (!this.dragAction) {
                console.info('listener dragAction is null');
                return;
              }
              this.dragAction.startDrag().then(() => {
              }).catch((err: Error) => {
                console.error(`Failed to start drag. Message: ${err.message}`);
              })
            } catch (err) {
              console.error(`Failed to create dragAction. Code: ${err.code}, message: ${err.message}`);
            }
          }
        }
      }).margin({ top: 20 })
    }
  }
}
```

**Example 2**

Since API version 20, you can configure **dataLoadParams** in [DragInfo](#draginfo) to enable deferred data loading from the drag initiator.

```
import { unifiedDataChannel, uniformTypeDescriptor, uniformDataStruct } from '@kit.ArkData';
import { fileUri, fileIo } from '@kit.CoreFileKit';
import { common } from '@kit.AbilityKit';
import { dragController } from '@kit.ArkUI';

@Entry
@Component
struct ImageExample {
  private dragAction: dragController.DragAction | null = null;
  customBuilders: Array<CustomBuilder | DragItemInfo> = new Array<CustomBuilder | DragItemInfo>();
  @State uri: string = '';
  @State blockArr: string[] = [];
  uiContext = this.getUIContext();
  udKey: string = '';

  @Builder
  DraggingBuilder() {
    Video({ src: $rawfile('test1.mp4'), controller: new VideoController() })
      .width(100)
      .height(100)
  }

  build() {
    Column() {
      Flex({ direction: FlexDirection.Row, alignItems: ItemAlign.Center, justifyContent: FlexAlign.SpaceAround }) {
        Button('touch to execute drag')
          .margin(10)
          .onTouch((event?: TouchEvent) => {
            if (event) {
              if (event.type == TouchType.Down) {
                this.customBuilders.splice(0, this.customBuilders.length);
                this.customBuilders.push(() => {
                  this.DraggingBuilder();
                });
                const context: Context | undefined = this.uiContext.getHostContext();
                if (context) {
                  // Copy the video from rawfile to the application file directory and construct a UnifiedData object to return during deferred drag data loading.
                  let loadHandler: unifiedDataChannel.DataLoadHandler = () => {
                    let data =
                      context.resourceManager.getRawFdSync('test1.mp4');
                    let filePath = context.filesDir + '/test1.mp4';
                    let file = fileIo.openSync(filePath, fileIo.OpenMode.CREATE | fileIo.OpenMode.READ_WRITE);
                    let bufferSize = data.length as number;
                    let buf = new ArrayBuffer(bufferSize);
                    fileIo.readSync(data.fd, buf, { offset: data.offset, length: bufferSize });
                    fileIo.writeSync(file.fd, buf, { offset: 0, length: bufferSize });
                    fileIo.closeSync(file.fd);
                    context.resourceManager.closeRawFdSync('test1.mp4')
                    this.uri = fileUri.getUriFromPath(filePath);
                    let videoMp: uniformDataStruct.FileUri = {
                      uniformDataType: 'general.file-uri',
                      oriUri: this.uri,
                      fileType: 'general.video',
                    }
                    let unifiedRecord = new unifiedDataChannel.UnifiedRecord();
                    let unifiedData = new unifiedDataChannel.UnifiedData();
                    unifiedRecord.addEntry(uniformTypeDescriptor.UniformDataType.FILE_URI, videoMp);
                    unifiedData.addRecord(unifiedRecord);
                    return unifiedData;
                  }

                  let dragInfo: dragController.DragInfo = {
                    pointerId: 0,
                    extraParams: '',
                    dataLoadParams: {
                      loadHandler: loadHandler,
                      dataLoadInfo: { types: new Set([uniformTypeDescriptor.UniformDataType.VIDEO]), recordCount: 1 }
                    }
                  }

                  let statusChangeCallback = (dragAndDropInfo: dragController.DragAndDropInfo) => {
                    console.info(`ndq Register to listen on drag status ${JSON.stringify(dragAndDropInfo)}`);
                  }
                  try {
                    this.dragAction = this.getUIContext()
                      .getDragController()
                      .createDragAction(this.customBuilders,
                        dragInfo)
                    if (!this.dragAction) {
                      console.info("listener dragAction is null");
                      return;
                    }
                    this.dragAction.on('statusChange', statusChangeCallback);
                    this.dragAction.startDrag().then(() => {
                    }).catch((err: Error) => {
                      console.error(`start drag Error: ${err.message}`);
                    })
                  } catch (err) {
                    console.error(`create dragAction Error: ${err.message}`);
                  }
                }
              }
            }
          })
      }
      .margin({ bottom: 20 })

      Row() {
        Column() {
          Text('Valid drop target')
            .fontSize('15dp')
            .height('10%')
          List() {
            ForEach(this.blockArr, (item: string, index) => {
              ListItem() {
                Video({ src: item, controller: new VideoController() })
                  .width(100)
                  .height(100)
                  .border({ width: 1 })
              }
              .margin({ left: 30, top: 30 })
            }, (item: string) => item)
          }
          .border({ width: 1 })
          .height('90%')
          .width('100%')
          .allowDrop([uniformTypeDescriptor.UniformDataType.VIDEO])
          .onDrop((event?: DragEvent, extraParams?: string) => {
            let context = this.uiContext.getHostContext() as common.UIAbilityContext;
            let pathDir: string = context.distributedFilesDir;
            let destUri = fileUri.getUriFromPath(pathDir);
            let progressListener: unifiedDataChannel.DataProgressListener =
              (progress: unifiedDataChannel.ProgressInfo, dragData: UnifiedData | null) => {
                if (dragData != null) {
                  let arr: Array<unifiedDataChannel.UnifiedRecord> = dragData.getRecords();
                  if (arr.length > 0) {
                    if (arr[0].getType() === uniformTypeDescriptor.UniformDataType.VIDEO) {
                      this.blockArr.splice(JSON.parse(extraParams as string).insertIndex, 0, this.uri);
                    }
                  } else {
                    console.info('dragData arr is null');
                  }
                } else {
                  console.info('dragData is undefined');
                }
                console.info(`percentage: ${progress.progress}`);
              };
            let options: DataSyncOptions = {
              destUri: destUri,
              fileConflictOptions: unifiedDataChannel.FileConflictOptions.OVERWRITE,
              progressIndicator: unifiedDataChannel.ProgressIndicator.DEFAULT,
              dataProgressListener: progressListener,
            }
            try {
              this.udKey = (event as DragEvent).startDataLoading(options);
              console.info('udKey: ', this.udKey);
            } catch (e) {
              console.error(`startDataLoading errorCode: ${e.code}, errorMessage: ${e.message}`);
            }
          }, { disableDataPrefetch: true })
        }
        .height("50%")
        .width("90%")
        .border({ width: 1 })
      }

      Button('Cancel Data Transfer')
        .onClick(() => {
          try {
            this.getUIContext().getDragController().cancelDataLoading(this.udKey);
          } catch (e) {
            console.error(`cancelDataLoading errorCode: ${e.code}, errorMessage: ${e.message}`);
          }
        })
        .margin({ top: 10 })
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/74F-dU2JQw24VRjuhb1Odg/en-us_image_0000002828670653.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130521Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE1793E9C5BE518D8C92E2E2A6A396327450F250BA84A61A6DEE193006A4E765)

#### on('statusChange')11+

on(type: 'statusChange', callback: Callback<[DragAndDropInfo](#draganddropinfo11)>): void

Subscribes to drag state changes. This API is used to obtain the drag status when proactive drag starts or ends, and to perform operations such as updating the UI, recording the status, or cleaning up resources.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value is fixed at **'statusChange'**, which indicates the drag state change event. |
| callback | Callback<[DragAndDropInfo](#draganddropinfo11)> | Yes | Callback used to return the drag state in [DragAndDropInfo](#draganddropinfo11). |

**Example**

You are advised to use [getDragController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getdragcontroller11) in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the **DragController** object associated with the current UI context.

```
import { dragController } from '@kit.ArkUI';
import { unifiedDataChannel } from '@kit.ArkData';

@Entry
@Component
struct DragControllerPage {
  private dragAction: dragController.DragAction | null = null;
  customBuilders: Array<CustomBuilder | DragItemInfo> = new Array<CustomBuilder | DragItemInfo>();

  @Builder
  draggingBuilder() {
    Column() {
      Text('DraggingBuilder')
        .fontColor(Color.White)
        .fontSize(12)
    }
    .width(100)
    .height(100)
    .backgroundColor(Color.Blue)
  }

  build() {
    Column() {
      Button('touch to execute drag').onTouch((event?: TouchEvent) => {
        if (event) {
          if (event.type == TouchType.Down) {
            this.customBuilders.splice(0, this.customBuilders.length);
            this.customBuilders.push(() => {
              this.draggingBuilder();
            });
            let text = new unifiedDataChannel.PlainText()
            text.textContent = 'drag text'
            let unifiedData = new unifiedDataChannel.UnifiedData(text)
            let dragInfo: dragController.DragInfo = {
              pointerId: 0,
              data: unifiedData,
              extraParams: ''
            }
            let statusChangeCallback = (dragAndDropInfo: dragController.DragAndDropInfo) => {
              console.info(`Register to listen on drag status ${JSON.stringify(dragAndDropInfo)}`);
            }
            try {
              this.dragAction = this.getUIContext()
                .getDragController()
                .createDragAction(this.customBuilders,
                  dragInfo) // You are advised to use this.getUIContext().getDragController().createDragAction().
              if (!this.dragAction) {
                console.info('listener dragAction is null');
                return;
              }
              // Subscribe to drag state changes. The information in func will be logged once a change is detected.
              this.dragAction.on('statusChange', statusChangeCallback);
              this.dragAction.startDrag().then(() => {
              }).catch((err: BusinessError) => {
                console.error(`Failed to start drag. Code: ${err.code}, message: ${err.message}`);
              })
            } catch (err) {
              console.error(`Failed to create dragAction. Code: ${err.code}, message: ${err.message}`);
            }
          }
        }
      }).margin({ top: 20 })
    }
  }
}
```

#### off('statusChange')11+

off(type: 'statusChange', callback?: Callback<[DragAndDropInfo](#draganddropinfo11)>): void

Unsubscribes from drag state changes. This API is suitable for scenarios where the listener needs to be released when the drag ends, the page is destroyed, or the drag status change no longer needs to be responded to.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type. The value is fixed at **'statusChange'**, which indicates the drag state change event. |
| callback | Callback<[DragAndDropInfo](#draganddropinfo11)> | No | Callback used to return the drag state in [DragAndDropInfo](#draganddropinfo11). |

**Example**

You are advised to use [getDragController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getdragcontroller11) in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the **DragController** object associated with the current UI context.

```
import { dragController } from '@kit.ArkUI';
import { unifiedDataChannel } from '@kit.ArkData';

@Entry
@Component
struct DragControllerPage {
  private dragAction: dragController.DragAction | null = null;
  customBuilders: Array<CustomBuilder | DragItemInfo> = new Array<CustomBuilder | DragItemInfo>();

  @Builder
  draggingBuilder() {
    Column() {
      Text("DraggingBuilder")
        .fontColor(Color.White)
        .fontSize(12)
    }
    .width(100)
    .height(100)
    .backgroundColor(Color.Blue)
  }

  build() {
    Column() {
      Button('touch to execute drag').onTouch((event?: TouchEvent) => {
        if (event) {
          if (event.type == TouchType.Down) {
            this.customBuilders.splice(0, this.customBuilders.length);
            this.customBuilders.push(() => {
              this.draggingBuilder();
            });
            let text = new unifiedDataChannel.PlainText()
            text.textContent = 'drag text'
            let unifiedData = new unifiedDataChannel.UnifiedData(text)
            let dragInfo: dragController.DragInfo = {
              pointerId: 0,
              data: unifiedData,
              extraParams: ''
            }
            let statusChangeCallback = (dragAndDropInfo: dragController.DragAndDropInfo) => {
              console.info(`Register to listen on drag status ${JSON.stringify(dragAndDropInfo)}`);
            }
            this.dragAction = this.getUIContext()
              .getDragController()
              .createDragAction(this.customBuilders,
                dragInfo) // You are advised to use this.getUIContext().getDragController().createDragAction().
            if (!this.dragAction) {
              console.info('listener dragAction is null');
              return;
            }
            this.dragAction.on('statusChange', statusChangeCallback);
            // Unsubscribe from drag state changes. The information in func will not be logged after a drag operation starts.
            this.dragAction.off('statusChange', statusChangeCallback);
            this.dragAction.startDrag().then(() => {
            }).catch((err: BusinessError) => {
              console.error(`Failed to start drag. Code: ${err.code}, message: ${err.message}`);
            })
          }
        }
      }).margin({ top: 20 })
    }
  }
}
```

#### DragAndDropInfo11+

Provides the data reported when the state changes during dragging.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| status | [DragStatus](#dragstatus11) | No | No | Current dragging state (started or ended). |
| event | [DragEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#dragevent7) | No | No | Drag event corresponding to the current state. The drag event initiated by **dragController** only supports the APIs for obtaining the result and behavior, and is used exclusively for the dragging end state. |
| extraParams | string | No | Yes | Additional information about the drag action. Not supported currently. The default value is null. |

#### DragStatus11+

Describes the dragging start and end states.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| STARTED | 0 | Dragging is started. |
| ENDED | 1 | Dragging ends. |

#### AnimationOptions11+

Defines parameters related to drag-and-drop animation effects.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| duration | number | No | Yes | Animation duration, in milliseconds. Default value: **1000** **Note:** - If the value is less than 0, 0 is used. - If the value is a floating-point number, it is rounded down. For example, if the value is **1.2**, **1** is used. |
| curve | [Curve](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#curve) \| [ICurve](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-curve#icurve9) | No | Yes | Animation curve. Default value: **Curve.EaseInOut** |

#### DragEventParam12+

Callback used to return the result.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| event10+ | [DragEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#dragevent7) | No | No | Drag event information that includes only the drag result. |
| extraParams10+ | string | No | No | Additional information about the drag event. |

#### dragController.getDragPreview(deprecated)

getDragPreview(): DragPreview

Obtains the **DragPreview** object, which represents the preview displayed during a drag operation.

- This API is supported since API version 11 and deprecated since API version 18. You are advised to use [getDragPreview](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-dragcontroller#getdragpreview11) instead. Before calling this API, you need to obtain the [DragController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-dragcontroller) instance using the [getDragController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getdragcontroller11) method in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 11, you can use the [getDragController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getdragcontroller11) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the [DragController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-dragcontroller) object associated with the current UI context.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Return value**

| Type | Description |
| --- | --- |
| [DragPreview](#dragpreview11) | **DragPreview** object that provides the API for setting the preview style. It does not take effect when used in the **onDrop** and **onDragEnd** callbacks. |

**Example**

See [animate](#animate11).

#### DragPreview11+

Implements a **DragPreview** object. This API does not work in the **OnDrop** and **OnDragEnd** callbacks.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### setForegroundColor11+

setForegroundColor(color: ResourceColor): void

Sets the foreground color of the drag preview. It does not take effect when used in **onDrop** and **onDragEnd** callbacks, and is only supported on objects obtained through the [getDragPreview()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-dragcontroller#getdragpreview11) API.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| color | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | Yes | Foreground color of the drag preview. |

**Example**

See [animate](#animate11).

#### animate11+

animate(options: AnimationOptions, handler: () => void): void

Applies a foreground color animation to the drag preview. It does not take effect when used in the **onDrop** and **onDragEnd** callbacks, and is only supported on objects obtained through the [getDragPreview()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-dragcontroller#getdragpreview11) API.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [AnimationOptions](#animationoptions11) | Yes | Animation options for the foreground color change, which are used to set the animation duration, animation curve, and other effects. |
| handler | () => void | Yes | Callback used to change attributes such as the background mask color. |

**Example**

You are advised to use [getDragController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getdragcontroller11) in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the **DragController** object associated with the current UI context.

1. In the EntryAbility.ets file, obtain the UI context and save it to LocalStorage.
  ```
  import { AbilityConstant, UIAbility, Want } from '@kit.AbilityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { window, UIContext } from '@kit.ArkUI';
  
  let uiContext: UIContext;
  let localStorage: LocalStorage = new LocalStorage('uiContext');
  
  export default class EntryAbility extends UIAbility {
    storage: LocalStorage = localStorage;
  
    onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void {
      hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onCreate');
    }
  
    onDestroy(): void {
      hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onDestroy');
    }
  
    onWindowStageCreate(windowStage: window.WindowStage): void {
      hilog.info(0x0000, 'testTag', '%{public}s', 'Ability onWindowStageCreate');
  
      windowStage.loadContent('pages/Index', this.storage, (err, data) => {
        if (err.code) {
          hilog.error(0x0000, 'testTag', 'Failed to load the content. Cause: %{public}s',
            `Code is ${err.code}, message is ${err.message}`);
          return;
        }
        hilog.info(0x0000, 'testTag', 'Succeeded in loading the content. Data: %{public}s',
          `Code is ${err.code}, message is ${err.message}`);
        windowStage.getMainWindow((err, data) => {
          if (err.code) {
            console.error(`Failed to obtain the main window. Code: ${err.code}, message: ${err.message}`);
            return;
          }
          uiContext = data.getUIContext();
          this.storage.setOrCreate<UIContext>('uiContext', uiContext);
        })
      });
    }
  }
  ```
2. In the Index.ets file, call this.getUIContext().getSharedLocalStorage() to obtain the UI context and then use the DragController object obtained to perform subsequent operations.
  ```
  import { unifiedDataChannel } from '@kit.ArkData';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { dragController, curves, UIContext } from '@kit.ArkUI';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  class DragInfo {
    event: DragEvent | undefined = undefined;
    extraParams: string = '';
  }
  
  @Entry()
  @Component
  struct DragControllerPage {
    storages = this.getUIContext().getSharedLocalStorage();
  
    @Builder
    draggingBuilder() {
      Column() {
        Text('DraggingBuilder')
          .fontColor(Color.White)
          .fontSize(12)
      }
      .width(100)
      .height(100)
      .backgroundColor(Color.Blue)
    }
  
    build() {
      Column() {
        Button('Drop Here')
          .margin(10)
          .onDragEnter(() => {
            try {
              let uiContext: UIContext = this.storages?.get<UIContext>('uiContext') as UIContext;
              let previewObj: dragController.DragPreview = uiContext.getDragController().getDragPreview();
              let foregroundColor: ResourceColor = Color.Green;
  
              let previewAnimation: dragController.AnimationOptions = {
                curve: curves.cubicBezierCurve(0.2, 0, 0, 1),
              }
              previewObj.animate(previewAnimation, () => {
                previewObj.setForegroundColor(foregroundColor);
              });
            } catch (error) {
              let msg = (error as BusinessError).message;
              let code = (error as BusinessError).code;
              hilog.error(0x0000, `show error code is ${code}, message is ${msg}`, '');
            }
          })
          .onDrop(() => {
            this.getUIContext().getPromptAction().showToast({ duration: 100, message: 'Drag Success', bottom: 400 })
          })
        Button('Drag').onTouch((event?: TouchEvent) => {
          if (event) {
            if (event.type == TouchType.Down) {
              let text = new unifiedDataChannel.Text()
              let unifiedData = new unifiedDataChannel.UnifiedData(text)
              let dragInfo: dragController.DragInfo = {
                pointerId: 0,
                data: unifiedData,
                extraParams: ''
              }
              let eve: DragInfo = new DragInfo();
              this.getUIContext()
                .getDragController()
                .executeDrag(() => { // You are advised to use this.getUIContext().getDragController().executeDrag().
                  this.draggingBuilder()
                }, dragInfo, (err, eve) => {
                  hilog.info(0x0000, `${JSON.stringify(err)}`, '')
                  if (eve && eve.event) {
                    if (eve.event.getResult() == DragResult.DRAG_SUCCESSFUL) {
                      hilog.info(0x0000, 'success', '');
                    } else if (eve.event.getResult() == DragResult.DRAG_FAILED) {
                      hilog.info(0x0000, 'failed', '');
                    }
                  }
                })
            }
          }
        }).margin({ top: 100 })
      }
      .width('100%')
      .height('100%')
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/wpdMZ72zTaexoBq82EM8Xg/en-us_image_0000002800270768.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130521Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7E8D04CE3027F12CA340692D6A5EC20CFA77E6E37880382079341C6E75D4898)

#### DragStartRequestStatus18+

Enumerates the states defining whether an application can initiate a drag operation. This API is effective only when [onDragStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondragstart) is called.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| WAITING | 0 | The application is preparing data and cannot initiate a drag operation yet. |
| READY | 1 | The application has completed data preparation and is ready to initiate a drag operation. |

#### DragSpringLoadingState20+

Enumerates hover detection states during drag operations.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| BEGIN | 0 | Initial state when a dragged item enters the component boundary and remains stationary for the duration specified by [stillTimeLimit](#dragspringloadingconfiguration20). This state enables preparation operations such as data preparation and state recording required for hover detection. |
| UPDATE | 1 | Periodic notification state during sustained hover detection. In this state, periodic updates refresh UI effects to highlight the hover state. |
| END | 2 | Final state indicating completion of the hover detection cycle, which is triggered when the dragged item remains stationary after the last **UPDATE** notification. After entering **END**, the dragged item must move out of the component boundary and re-enter the component boundary, or move into a child component within the component, for hover detection to restart. In this state, the application can perform cleanup, navigation, or view switching operations. |
| CANCEL | 3 | Interruption state of hover detection triggered by termination events, which include the following: finger or mouse release, window switching, screen off, exiting the component boundary, entering child components within the component, or exceeding the movement threshold within the component. The application will restore the UI style and cancel pending navigation and view switching operations. |

#### DragSpringLoadingConfiguration20+

Defines the configuration parameters for drag hover detection. The default settings typically suffice. These settings can be customized through [onDragSpringLoading](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondragspringloading20) binding or dynamically updated during BEGIN state using [updateConfiguration](#updateconfiguration20).

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| stillTimeLimit | number | No | Yes | Time required to remain stationary to enter the BEGIN state of hover detection, in ms. Value range: integer in the [0, 231-1] range. Floating-point number inputs will be truncated to integers. Invalid values (negative numbers, **null**, **undefined**, **NaN**) are treated as the default value **500**. |
| updateInterval | number | No | Yes | Interval at which update notifications are sent after hover detection enters the UPDATE state, in ms. Value range: integer in the [0, 231-1] range. Floating-point number inputs will be truncated to integers. Invalid values (negative numbers, **null**, **undefined**, **NaN**) are treated as the default value **100**. |
| updateNotifyCount | number | No | Yes | Maximum number of update notifications after hover detection enters the UPDATE state. Value range: integer in the [0, 231-1] range. Floating-point number inputs will be truncated to integers. Invalid values (negative numbers, **null**, **undefined**, **NaN**) are treated as the default value **3**. If the value is **0**, no **UPDATE** notification is sent, and the **END** state is triggered immediately after the **BEGIN** state. |
| updateToFinishInterval | number | No | Yes | Maximum waiting time from the UPDATE state to the END state, in ms. Value range: integer in the [0, 231-1] range. Floating-point number inputs will be truncated to integers. Invalid values (negative numbers, **null**, **undefined**, **NaN**) are treated as the default value **100**. |

#### SpringLoadingDragInfos20+

Defines the drag event information when hover detection is triggered. This API provides drag data summaries and additional drag event information, allowing applications to decide whether to respond to hover detection callbacks.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| dataSummary | [unifiedDataChannel.Summary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-unifieddatachannel#summary) | No | Yes | Summary of the dragged data. The default value is null. |
| extraInfos | string | No | Yes | Additional information about the drag event. The default value is an empty string. |

#### SpringLoadingContext20+

Defines callback context information passed to applications during hover detection. It enables access to drag states, dynamic UI effect updates, and drag data for operation handling decisions.

#### Properties

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| state | [DragSpringLoadingState](#dragspringloadingstate20) | No | No | Current state of hover detection. |
| currentNotifySequence | number | No | No | Callback notification sequence number in the current hover detection cycle. The value is zero-based. |
| dragInfos | [SpringLoadingDragInfos](#springloadingdraginfos20) | No | Yes | Drag information. Omitted in CANCEL state; uses the [SpringLoadingDragInfos](#springloadingdraginfos20) default value when **undefined**. |
| currentConfig | [DragSpringLoadingConfiguration](#dragspringloadingconfiguration20) | No | Yes | Configuration information in the current callback. Omitted in CANCEL state; uses the [DragSpringLoadingConfiguration](#dragspringloadingconfiguration20) default value when **undefined**. |

#### abort20+

abort(): void

Terminates subsequent hover detection. This API should be called through the **SpringLoadingContext** object in the hover detection callback. This API does not trigger the **CANCEL** state notification, and the application needs to perform state cleanup when executing this API.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### updateConfiguration20+

updateConfiguration(config: DragSpringLoadingConfiguration): void

Updates the hover detection configuration, which takes effect only when the hover detection state is **BEGIN**. The application typically sets the hover detection configuration when binding [onDragSpringLoading](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondragspringloading20) or uses the default configuration. This API does not modify the original configuration during binding, but updates the dynamic configuration information in subsequent hover detection. When using this method, adjust the hover detection time configuration based on drag data types, because different drag data types may require different user interaction response times.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| config | [DragSpringLoadingConfiguration](#dragspringloadingconfiguration20) | Yes | Hover detection configuration to be updated, which is used to dynamically set the stationary time for entering the **BEGIN** state, **UPDATE** notification interval, notification count, and end wait time. This takes effect only when the hover detection state is **BEGIN**. |
