---
title: "Unified Drag-and-Drop"
source: https://developer.huawei.com/consumer/en/doc/doccenter-advanced-features/bpta-unified-drag-and-drop
fileName: bpta-unified-drag-and-drop
lang: en
section: "Best practices > Advanced feature development > Technological Innovation > Hopping > Multi-Device Collaboration"
updated: "2026-11-23 13:48:16"
---
# Unified Drag-and-Drop

#### Overview

Drag-and-drop is an intuitive and efficient method of data transfer, enabling users to move data between or within apps via standard gestures (e.g., pressing and dragging with a finger, mouse, or stylus). This functionality is not only user-friendly but also capable of deep integration with multiple system capabilities, thereby expanding its use scenarios. For instance, cross-device drag-and-drop enables users to seamlessly transfer data across devices, while cross-window drag-and-drop enhances the flexibility of multitasking. Building upon drag-and-drop, additional innovative features have been developed, including AI recognition and watermarking. Collectively, these drag-and-drop capabilities are referred to as unified drag-and-drop.

Data transfer during drag-and-drop is implemented via the unified data management framework (UDMF). This framework provides [unified data channels](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-unifieddatachannel) and [uniform data structs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-uniformdatastruct) to facilitate cross-app data sharing. [UnifiedData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-unifieddatachannel#unifieddata) provides a method for encapsulating a group of data records. A data record, known as [UnifiedRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-unifieddatachannel#unifiedrecord), can be an HTML record, an image record, or similar. **UnifiedRecord** adds data of a specified type and content to the current data record by calling [addEntry()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-unifieddatachannel#addentry15). The data type and content added using this method represent different forms of the same content. For example, for a piece of text, you can create entries in HTML and text formats. In this way, the recipient can select the entry to receive as required.

This section provides examples for different scenarios to help you better understand and employ the drag-and-drop technology.

By setting the drag-and-drop response of a component, you can implement the following functionalities:

- Adding a watermark to the image dragged: Add a watermark to the dragged image. Generally, the watermark is the time when the image was dragged. You can also customize the watermark content as required, for example, add the source of the image dragged.
- Customizing the dragging background: Customize the dragging background to create unique visual effects tailored to personalized requirements.
- Recognizing the dragged content with AI: With AI recognition added, the component that can display only text can now accept dragged images and display the text information in the images. You can apply this capability to drag-and-drop image search.

Either online or local files can be dragged.

- Dragging to save online files: For online files, the drop target determines whether to download them locally as required.
- Dragging to save local files: For local files, the drop target calls the startDataLoading() API to obtain the files and determines whether to save them to the sandbox path as required.

For the drag of text and images, you can use the Text and RichEditor components to display them. During the drag, multiple UnifiedRecord records are created. The drop target receives multiple records. To adapt to the different receiving formats of drop target, multiple pieces of entry data can be created for UnifiedRecord, and the drop target parses different pieces of entry data as required.

- Dragging text and images based on Text: The Text component is used to display text and images. The drop target receives data based on the UDMF's multi-record feature.
- Dragging text and images based on RichEditor: The RichEditor component is used to display text and images. The drop target receives data based on the UDMF's multi-record feature.
- Dragging text and images based on the UDMF's multi-entry feature: The RichEditor component is used to display text and images. Multi-entry data is manually created at the drag source, and the drop target adapts to the receiving of this data based on the UDMF's multi-record feature.

The drag-and-drop framework can be used with the screen splitting capability, screen hopping capability, Celia, and SuperHub to implement the following functionalities:

- Drag-and-drop across split screens: allows different apps to be opened in split-screen mode and dragged from one screen to another.
- Drag-and-drop across devices: allows data to be moved between a tablet and a 2-in-1 device. This functionality implements drag-and-drop operations by leveraging the screen hopping capability.
- Drag-and-drop to Celia or SuperHub: allows data to be dragged to SuperHub for temporary storage or cross-device migration, or leverages the Celia's AI conversational analytics capability to process the dragged content.

#### How to Develop

The [drag-and-drop process](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/hmi-scenes-drag-0000001795410277#section1417334354817) can be broken down into three stages: initiating drag-and-drop, dragging, and dropping. The drag source processes drag-out data using [draggable()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-drag-drop#draggable) and [onDragStart()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondragstart) APIs, and the drop target pares drag-in data using [allowDrop()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-drag-drop#allowdrop) and [onDrop()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondrop) APIs. The drag data is encapsulated by using the [UnifiedData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-unifieddatachannel#unifieddata) object provided by the UDMF.

| Initiating Drag-and-Drop | Dragging | Dropping |
| --- | --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/x5OtVx_BRIq3Gcu0MT9TQw/en-us_image_0000002795405766.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=781D961FD0BEAEF7C554EF05BC934DF5FE6DBE68CE0E456487AD232F0D901575) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/rT9yIPBrT5ORtoS45ZPWVA/en-us_image_0000002823965751.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DC485D35C42D7335B142D375632F62A4663F2C92B1F83B85B5A160BC7D8358D) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/JxFFETn0Raue3NEx6zE5dA/en-us_image_0000002824005741.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F5CB5BFF0CB33FF2D6ACB0BBFB8D9F81B04D9CFDCFCBF1DBF6FF6B0D85DB51B) |

#### Initiating Drag-and-Drop

[For components that support the drag-and-drop capability by default](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop), such as [Search](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search) and [Hyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-hyperlink), the default drag-and-drop response is used. By default, the dragged content is the selected text for the [Search](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search) component and the hyperlink address for the [Hyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-hyperlink) component. To customize the drag-out content for any of these components, encapsulate the custom data into the [UnifiedData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-unifieddatachannel#unifieddata) object in [onDragStart()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondragstart) and set the data to drag out in [setData()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#setdata10) of [DragEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#dragevent7). To implement the drag-out functionality for other components, set [draggable()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-drag-drop#draggable) of the component to **true** and customize the drag-out content. The following uses the **RichEditor** component as an example.

```
RichEditor({ controller: this.sourceController })
// ...
  .onDragStart((event) => {
    try {
      const selection = this.sourceController.getSelection();
      // construct drag data
      this.buildUnifiedRecords(selection);
      event.setData(this.unifiedData);
    } catch (error) {
      const err = error as BusinessError;
      hilog.error(0x0000, TAG, `%{public}s`, err.code, err.message);
    }
  })
  // ...
```

You can process the drag data in [onDragStart()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondragstart). For example, [add a watermark to the dragged image](#section197593813453).

#### Dragging

After a drag-and-drop operation is initiated, the system uses the component's screenshot as the [drag preview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-drag-event#drag-preview) by default. If you want to customize the drag background image, set [DragItemInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#dragiteminfo) in the [onDragStart()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondragstart) callback of the component and pass in the customized drag background image. In addition, you can register the [onDragMove()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondragmove) listener on the target component and obtain the drag information (such as the coordinates of the drag point) in real time in the callback function. In the following code, the **Image** component is used as an example:

Customizing the Drag Background

```
Image($r('app.media.mount'))
// ...
  .onDragStart(() => {
    let dragItemInfo: DragItemInfo = {
      pixelMap: this.pixelMap,
      builder: () => {
        this.pixelMapBuilder()
      },
    };
    return dragItemInfo;
  })
  // ...
```

You can set an image or text as the drag background. For details, see [Customizing the Drag Background](#section350662014143).

Obtain the drag information such as coordinates.

```
Column() {
  // ...
}
// ...
.allowDrop([uniformTypeDescriptor.UniformDataType.IMAGE])
.onDrop((event?: DragEvent) => {
  // ...
})
.onDragMove((event: DragEvent) => {
  hilog.info(0x0000, TAG, `The x-coordinate of the display is ${event.getDisplayX()}.`);
  hilog.info(0x0000, TAG, `The y-coordinate of the display is ${event.getDisplayY()}.`);
  hilog.info(0x0000, TAG, `The x-coordinate of the window is ${event.getWindowX()}.`);
  hilog.info(0x0000, TAG, `The y-coordinate of the window is ${event.getWindowY()}.`);
})
```

The [onDragMove()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondragmove) event is triggered only when the [onDrop()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondrop) event is listened for and the drag operation is performed within the component range.

#### Dropping

[For the components that support dropping by default](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondragstart), such as [Search](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search), when a target is dropped into their area, the default drag-in response is triggered. To customize the drag-in response of a component, set [allowDrop()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-drag-drop#allowdrop) of the component to the data type that can be dropped, obtain the drag-in data by using [getData()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#getdata10) of [DragEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#dragevent7) in [onDrop()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondrop), and read the collection of **UnifiedRecord** data. For each record, call [getTypes()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-unifieddatachannel#gettypes12) to obtain the data types contained in the record and extract the required data. The following uses the **Text** component to obtain the dragged text:

```
Column() {
  Text(this.dropContent)
    // ...
}
// ...
.allowDrop([uniformTypeDescriptor.UniformDataType.TEXT,
  uniformTypeDescriptor.UniformDataType.PLAIN_TEXT])
.onDrop((event: DragEvent) => {
  try {
    let dragData = event.getData();
    let records = dragData.getRecords();
    for (let record of records) {
      let types = record.getTypes();
      if (types.includes(uniformTypeDescriptor.UniformDataType.PLAIN_TEXT)) {
        const plainTextUds =
          record.getEntry(uniformTypeDescriptor.UniformDataType.PLAIN_TEXT) as uniformDataStruct.PlainText;
        this.dropContent = plainTextUds.textContent;
        event.setResult(DragResult.DRAG_SUCCESSFUL);
      }
    }
  }
  // ...
})
```

You can process the dropped data in [onDrop()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondrop), for example, recognize the image as text and display the text on a text-only component. For details, see [Recognizing the Dragged Content with AI](#section4125035104613).

#### Adding a Watermark to a Dragged Image

You can customize the drag-out response and add a watermark to the dragged image to include image information. The following example demonstrates how to add the drag time as a watermark to an image dragged.

**Running Effect**

**Figure 1**Adding a watermark to a dragged image 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/e5oOAtawRM-yyNHMen6e_Q/en-us_image_0000002795565704.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2EC139C96CC4FD6F643CBFD3E35AFC2989A95C50A7FE4311A4AF2F9BA499515)

**How to Implement**

Obtain the image information from [onDragStart()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondragstart) of the dragged object, call [drawing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-drawing) to add a watermark to the image, and call [setData()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#setdata10) of [DragEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#dragevent7) to set the watermark image to the drag data.

**How to Develop**

1. Set the draggable() attribute of the Image component of the drop target to true.
  ```
  Image($rawfile('river.png'))
    // ...
    .draggable(true)
  ```
2. In onDragStart() of the dragged object, obtain the image information and convert it into PixelMap.
  ```
  Image($rawfile('river.png'))
    // ...
    .onDragStart((event: DragEvent) => {
      const resourceMgr: resourceManager.ResourceManager = this.context!.resourceManager;
      let rawFileDescriptor = resourceMgr.getRawFdSync('river.png');
      const imageSourceApi: image.ImageSource = image.createImageSource(rawFileDescriptor);
      let pixelMap: image.PixelMap = imageSourceApi.createPixelMapSync();
      // ...
    })
  ```
3. Draw the image on the Canvas, obtain the drag time as the watermark, and add it to the specified position on the canvas.
  ```
  Image($rawfile('river.png'))
    // ...
    .onDragStart((event: DragEvent) => {
      // ...
      this.time = this.getTimeWatermark(systemDateTime.getTime(false));
      let markPixelMap: image.PixelMap = this.addWaterMark(this.time, pixelMap);
      // ...
    })
  ```
  ```
  addWaterMark(watermark: string, pixelMap: image.PixelMap) {
    try {
      if (!canIUse('SystemCapability.Graphics.Drawing')) {
        hilog.error(0x0000, TAG, `%{public}s`, `watermark is not supported`);
        return pixelMap;
      }
      watermark = this.context!.resourceManager.getStringSync($r('app.string.drag_time').id) + watermark;
      const imageInfo: image.Size = pixelMap.getImageInfoSync().size;
      const imageWidth: number = imageInfo.width;
      const imageHeight: number = imageInfo.height;
      const imageScale: number = imageWidth / display.getDefaultDisplaySync().width;
      const canvas: drawing.Canvas = new drawing.Canvas(pixelMap);
      const pen: drawing.Pen = new drawing.Pen();
      const brush: drawing.Brush = new drawing.Brush();
      pen.setColor({
        alpha: 102,
        red: 255,
        green: 255,
        blue: 255
      });
      brush.setColor({
        alpha: 102,
        red: 255,
        green: 255,
        blue: 255
      });
      const font: drawing.Font = new drawing.Font();
      font.setSize(48 * imageScale);
      let textWidth: number = font.measureText(watermark, drawing.TextEncoding.TEXT_ENCODING_UTF8);
      const textBlob: drawing.TextBlob =
        drawing.TextBlob.makeFromString(watermark, font, drawing.TextEncoding.TEXT_ENCODING_UTF8);
      canvas.attachBrush(brush);
      canvas.attachPen(pen);
      canvas.drawTextBlob(textBlob, imageWidth - 24 * imageScale - textWidth, imageHeight - 32 * imageScale);
      canvas.detachBrush();
      canvas.detachPen();
    } catch (error) {
      hilog.error(0x0000, TAG, '%{public}s', 'addWaterMark failed:', (error as BusinessError).message);
    }
    return pixelMap;
  }
  ```
4. Pack the image into a file, and call setData() of DragEvent to set the watermark image as the drag data.
  ```
  Image($rawfile('river.png'))
    // ...
    .onDragStart((event: DragEvent) => {
      // ...
      let packOpts: image.PackingOption = { format: 'image/png', quality: 20 };
      let file: fileIo.File =
        fileIo.openSync(`${this.context!.filesDir}/watermark.png`, fileIo.OpenMode.CREATE | fileIo.OpenMode.READ_WRITE);
      const imagePackerApi: image.ImagePacker = image.createImagePacker();
      imagePackerApi.packToFile(markPixelMap, file.fd, packOpts);
      imagePackerApi?.release();
      let imgData: uniformDataStruct.FileUri = {
        uniformDataType: 'general.file-uri',
        oriUri: fileUri.getUriFromPath(`${this.context!.filesDir}/watermark.png`),
        fileType: 'general.image'
      }
      let unifiedRecord =
        new unifiedDataChannel.UnifiedRecord(uniformTypeDescriptor.UniformDataType.FILE_URI, imgData);
      let unifiedData = new unifiedDataChannel.UnifiedData(unifiedRecord);
      event.setData(unifiedData);
      fileIo.closeSync(file.fd);
      // ...
    })
  ```

#### Customizing the Drag Background

You can customize a [drag preview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-events-drag-event#drag-preview) to display the data dragged.

**Running Effect**

**Figure 2**Customizing the drag background 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/PnyWzeIiRsuLsCoRPxnyxQ/en-us_image_0000002824005743.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=E4518D16F8F262E3005DEDCF1D96008FE624B8BDCF3B7DD663DC59130CC9635B)

**How to Implement**

In [onDragStart()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondragstart) of the dragged object, customize a [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) as the background image.

**How to Develop**

1. Create a custom component.
  ```
  @Builder
  pixelMapBuilder() {
    Column() {
      Text($r('app.string.background_content'))
        .fontSize('16fp')
        .margin({
          left: '16vp',
          right: '16vp',
          top: '8vp',
          bottom: '8vp'
        })
    }
    .backgroundColor($r('sys.color.comp_background_primary'))
    .borderRadius(16)
  }
  ```
2. Convert the custom component into a PixelMap, which is used as the image displayed during dragging.
  ```
  private getComponentSnapshot(): void {
    this.getUIContext().getComponentSnapshot().createFromBuilder(() => {
      this.pixelMapBuilder()
    }, (error: Error, pixmap: image.PixelMap) => {
      if (error) {
        hilog.error(0x0000, TAG, `%{public}s`, error.message);
        return;
      }
      this.pixelMap = pixmap;
    })
  }
  ```
  The [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) can be used only after offline rendering, which causes performance overhead and latency. Therefore, you are advised to use [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) in [DragItemInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#dragiteminfo) to return the background.
3. In onPreDrag() of the dragged object, pre-create the background image.
  ```
  Image($r('app.media.mount'))
  // ...
    .onPreDrag((status: PreDragStatus) => {
      this.PreDragChange(status);
    })
    // ...
  ```
  ```
  private PreDragChange(preDragStatus: PreDragStatus): void {
    if (preDragStatus == PreDragStatus.ACTION_DETECTING_STATUS) {
      this.getComponentSnapshot();
    }
  }
  ```
4. In onDragStart() of the dragged object, use the PixelMap as the background.
  ```
  Image($r('app.media.mount'))
  // ...
    .onDragStart(() => {
      let dragItemInfo: DragItemInfo = {
        pixelMap: this.pixelMap,
        builder: () => {
          this.pixelMapBuilder()
        },
      };
      return dragItemInfo;
    })
    // ...
  ```

#### Recognizing the Dragged Content with AI

You can customize the drag-and-drop response to recognize the dragged content and display the output in the drop area. The following example demonstrates how to leverage AI recognition to recognize the text in the dragged image and display the text in the drop area.

**Running Effect**

**Figure 3**Recognizing the dragged content with AI 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/GWGQXG2WRyqksHXWkdjQ7Q/en-us_image_0000002795405762.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=0FCD113F1AE97A32133F584144BB0815B30B973B2D4138EC57F7785CEE9FEEDC)

**How to Implement**

In [onDrop()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondrop) of the dragged object, use [getData()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#getdata10) of [DragEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#dragevent7) to obtain the drag data, and use [textRecognition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/core-vision-text-recognition-api) to obtain the text information in the image.

**How to Develop**

1. In allowDrop(), set the data type to uniformTypeDescriptor.UniformDataType.IMAGE.
  ```
  Column() {
    Text(this.textContent)
    // ...
  }
  // ...
  .allowDrop([uniformTypeDescriptor.UniformDataType.IMAGE])
  // ...
  ```
2. In onDrop() of the dragged object, use getData() of DragEvent to obtain the drag data.
  ```
  Column() {
    Text(this.textContent)
    // ...
  }
  // ...
  .onDrop(async (event?: DragEvent) => {
    try {
      let dragData: UnifiedData = (event as DragEvent).getData() as UnifiedData;
      if (dragData === undefined) {
        hilog.info(0x0000, TAG, `%{public}s`, `ondrop undefined data`);
        return;
      }
      let records: unifiedDataChannel.UnifiedRecord[] = dragData.getRecords();
      // ...
    } catch (error) {
      const err = error as BusinessError;
      hilog.error(0x0000, TAG, `onDrop error, error code: ${err.code}, errorMessage: ${err.message}`);
    }
  })
  ```
3. Convert the obtained data into the PixelMap type in the BGRA_8888 color data format.
  ```
  Column() {
    Text(this.textContent)
    // ...
  }
  // ...
  .onDrop(async (event?: DragEvent) => {
    try {
      // ...
      for (let i = 0; i < records.length; i++) {
        let types = records[i].getTypes();
        if (types.includes(uniformTypeDescriptor.UniformDataType.FILE_URI)) {
          const fileUriUds =
            records[i].getEntry(uniformTypeDescriptor.UniformDataType.FILE_URI) as uniformDataStruct.FileUri;
          let typeDescriptor = uniformTypeDescriptor.getTypeDescriptor(fileUriUds.fileType);
          if (typeDescriptor.belongsTo(uniformTypeDescriptor.UniformDataType.IMAGE)) {
            const resourceReg = new RegExp('resource');
            if (resourceReg.test(fileUriUds.oriUri)) {
              const numberReg = new RegExp('[0-9]+');
              let idArray = fileUriUds.oriUri.match(numberReg);
              if (idArray !== null) {
                let id = idArray[0];
                let drawableDescriptor =
                  this.context.getHostContext()!.resourceManager.getDrawableDescriptor(Number(id), 0, 1);
                let pixelMapInit = drawableDescriptor.getPixelMap() as image.PixelMap;
                let imageHeight = pixelMapInit.getImageInfoSync().size.height;
                let imageWidth = pixelMapInit.getImageInfoSync().size.width;
                const readBuffer: ArrayBuffer = new ArrayBuffer(imageHeight * imageWidth * 4);
                pixelMapInit.readPixelsToBufferSync(readBuffer);
                let opts: image.InitializationOptions = {
                  editable: true,
                  size: { height: imageHeight, width: imageWidth },
                  srcPixelFormat: pixelMapInit.getImageInfoSync().pixelFormat,
                  pixelFormat: 3,
                  alphaType: pixelMapInit.getImageInfoSync().alphaType,
                  scaleMode: 0
                };
                let pixelMap: image.PixelMap = image.createPixelMapSync(readBuffer, opts);
                // ...
              }
            }
          }
        }
      }
    } catch (error) {
      const err = error as BusinessError;
      hilog.error(0x0000, TAG, `onDrop error, error code: ${err.code}, errorMessage: ${err.message}`);
    }
  })
  ```
4. Call textRecognition to obtain the text information in the drag data.
  ```
  Column() {
    Text(this.textContent)
    // ...
  }
  // ...
  .onDrop(async (event?: DragEvent) => {
    try {
      // ...
      for (let i = 0; i < records.length; i++) {
        let types = records[i].getTypes();
        if (types.includes(uniformTypeDescriptor.UniformDataType.FILE_URI)) {
          // ...
          if (typeDescriptor.belongsTo(uniformTypeDescriptor.UniformDataType.IMAGE)) {
            // ...
            if (resourceReg.test(fileUriUds.oriUri)) {
              // ...
              if (idArray !== null) {
                // ...
                let visionInfo: textRecognition.VisionInfo = { pixelMap: pixelMap };
                let data = await textRecognition.recognizeText(visionInfo);
                let recognitionString = data.value;
                this.textContent = recognitionString;
              }
            }
          }
        }
      }
    } catch (error) {
      const err = error as BusinessError;
      hilog.error(0x0000, TAG, `onDrop error, error code: ${err.code}, errorMessage: ${err.message}`);
    }
  })
  ```

#### File Drag and Drop

Either online or local files can be dragged.

When an online file is dragged, the drag source provides the file download address, while the drop target processes the download operation. If the service requires the drag source to process the download operation, the download and drag operations must be processed separately to ensure that the file has been downloaded before the drag-out to avoid drag-out failure.

When dragging a local file, you are advised to construct data of the FileUri type for dragging. When a file is dragged in, the [startDataLoading()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#startdataloading15) API is called to obtain data. If the file needs to be saved locally, set **destUri** of [datasyncoptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#datasyncoptions15) to save the file to the local sandbox path.

#### Dragging to Save Online Files

Take an online image as an example. The **Image** component of the drag source is bound to an online image resource. You can drag and drop an image to the target area to display it. You can choose whether to download the image resource to the local host.

**Running Effect**

**Figure 4**Dragging an online image 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/bkmOlfZuR3emO071aXggIw/en-us_image_0000002823965753.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4145B3E7781E3229A6B84541FEE6AB1A7E04EC9450E269F11E7E5DEDACC6F9E)

**How to Use**

To load online image resources, add the network permission to the **module.json5** file of the project.

**How to Implement**

Obtain the drag data in the [onDrop()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondrop) callback of the drop target to obtain the link for accessing the image. In addition, determine whether to download the image to the local host as required. This example simulates the scenario where the image needs to be downloaded.

**How to Develop**

1. Enable the network permission.
  ```
  "requestPermissions": [
    {
      "name": "ohos.permission.INTERNET",
      "reason": "$string:internet_reason",
      "usedScene": {
        "abilities": [
          "EntryAbility"
        ],
        "when": "inuse"
      }
    }
  ],
  ```
2. Set the draggable() attribute of the Image component of the drop target to true.
  ```
  Image('https://www-file.huawei.com/-/media/corp2020/home/banner/12/pura-x-1.jpg')
  // ...
    .draggable(true)
    // ...
  ```
3. Obtain the image URI in the onDrop() callback of the Image component of the drop target, bind the URI to the component of the drag source, and trigger UI update.
  ```
  Column() {
    Image(this.targetImage)
    // ...
  }
  // ...
  .onDrop((event?: DragEvent) => {
    try {
      let dragData = event?.getData() as unifiedDataChannel.UnifiedData;
      if (dragData) {
        let records: Array<unifiedDataChannel.UnifiedRecord> = dragData.getRecords();
        for (let i = 0; i < records.length; i++) {
          let types = records[i].getTypes();
          if (types.includes(uniformTypeDescriptor.UniformDataType.FILE_URI)) {
            const fileUriUds =
              records[i].getEntry(uniformTypeDescriptor.UniformDataType.FILE_URI) as uniformDataStruct.FileUri;
            let typeDescriptor = uniformTypeDescriptor.getTypeDescriptor(fileUriUds.fileType);
            if (typeDescriptor.belongsTo(uniformTypeDescriptor.UniformDataType.IMAGE)) {
              this.targetImage = fileUriUds.oriUri;
              // ...
            }
          }
        }
      }
    }
    // ...
  });
  ```
4. Call the downloadFile() method of request in the onDrop() callback of the Image component of the drop target to download the image resource.
  ```
  Column() {
    Image(this.targetImage)
    // ...
  }
  // ...
  .onDrop((event?: DragEvent) => {
    try {
      let dragData = event?.getData() as unifiedDataChannel.UnifiedData;
      if (dragData) {
        let records: Array<unifiedDataChannel.UnifiedRecord> = dragData.getRecords();
        for (let i = 0; i < records.length; i++) {
          let types = records[i].getTypes();
          if (types.includes(uniformTypeDescriptor.UniformDataType.FILE_URI)) {
            // ...
            if (typeDescriptor.belongsTo(uniformTypeDescriptor.UniformDataType.IMAGE)) {
              // ...
              request.downloadFile(this.context, {
                url: fileUriUds.oriUri,
                filePath: this.filesDir + '/test.png'
              }).then(() => {
                const file = fileIo.openSync(this.filesDir + '/test.png', fileIo.OpenMode.READ_WRITE);
                const arrayBuffer = new ArrayBuffer(1024);
                const readLen = fileIo.readSync(file.fd, arrayBuffer);
                buffer.from(arrayBuffer, 0, readLen);
                fileIo.closeSync(file);
              }).catch((error: BusinessError) => {
                hilog.error(0x0000, TAG, `%{public}s`, error.code, error.message);
              })
            }
          }
        }
      }
    }
    // ...
  });
  ```

#### Dragging to Save Local Files

This example drag and save a local file of a video file in the $rawfile directory as an example.

**Running Effect**

**Figure 5**Dragging a local video 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/2P0iGeqZRqyd6sck8IlZvg/en-us_image_0000002795565706.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC0B0BD7471BD44AF4902532946D28D0F83585380B73D933DCF46220D05FF490)

**How to Implement**

To drag a file, you need to construct a data object of the [uniformDataStruct.FileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-uniformdatastruct#fileuri15) type, pass the file URI, and set the **fileType** attribute to distinguish different file types. Obtain the URI in the [onDrop()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondrop) callback function of the drop target to access the file. You are advised to use the [startDataLoading()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#startdataloading15) API of the UDMF to obtain the file and display the obtaining progress. If the drop target needs to copy the file to the local host, you can pass **destUri** to [datasyncoptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#datasyncoptions15) to specify the destination path. The UDMF will copy the file to the path.

**Procedure**

1. Set the draggable() attribute of the Video component to true.
  ```
  Video({
    src: $rawfile('video.mp4'),
    controller: new VideoController()
  })
    // ...
    .draggable(true)
      // ...
  ```
2. Copy the video file to the sandbox directory in the onDragStart() callback of the drag source. Construct data of the uniformDataStruct.FileUri type and set oriUri to the URI of the video file in the sandbox directory.
  ```
  Video({
    src: $rawfile('video.mp4'),
    controller: new VideoController()
  })
    // ...
    .onDragStart((event: DragEvent) => {
      try {
        let data = this.context!.resourceManager.getRawFdSync('video.mp4');
        let filePath = this.context?.filesDir + '/video.mp4';
        let dest = fileIo.openSync(filePath, fileIo.OpenMode.CREATE | fileIo.OpenMode.READ_WRITE);
        let bufferSize = data.length as number;
        let buf = new ArrayBuffer(bufferSize);
        fileIo.readSync(data.fd, buf, { offset: data.offset, length: bufferSize });
        fileIo.writeSync(dest.fd, buf, { offset: 0, length: bufferSize });
        fileIo.close(dest.fd);
        this.context!.resourceManager.closeRawFd('video.mp4');
        this.originalVideoUri = fileUri.getUriFromPath(filePath);
        let unifiedData = new unifiedDataChannel.UnifiedData();
        let unifiedRecord = new unifiedDataChannel.UnifiedRecord();
        let video: uniformDataStruct.FileUri = {
          uniformDataType: 'general.file-uri',
          oriUri: this.originalVideoUri,
          fileType: 'general.video'
        }
        unifiedRecord.addEntry(uniformTypeDescriptor.UniformDataType.VIDEO, video);
        unifiedData.addRecord(unifiedRecord);
        event.setData(unifiedData);
      } catch (error) {
        const err = error as BusinessError;
        hilog.error(0x0000, TAG, `%{public}s`, err.code, err.message);
      }
    })
  ```
3. Call the startDataLoading() API in the onDrop() callback of the Video component at the drag source to obtain the drag data, extract the URI, and bind the URI to the Video component on the drop target. Also, as the destUri parameter in datasyncoptions is set, the UDMF saves the video to the local sandbox path.
  ```
  Column() {
    Video({ src: this.targetVideoUri, controller: new VideoController() })
      // ...
  }
  // ...
  .onDrop((event?: DragEvent) => {
    try {
      let progressListener: unifiedDataChannel.DataProgressListener =
        (_progress: unifiedDataChannel.ProgressInfo, dragData: UnifiedData | null) => {
          if (dragData) {
            let records: Array<unifiedDataChannel.UnifiedRecord> = dragData.getRecords();
            for (let i = 0; i < records.length; i++) {
              let types = records[i].getTypes();
              if (types.includes(uniformTypeDescriptor.UniformDataType.FILE_URI)) {
                const fileUriUds =
                  records[i].getEntry(uniformTypeDescriptor.UniformDataType.FILE_URI) as uniformDataStruct.FileUri;
                let typeDescriptor = uniformTypeDescriptor.getTypeDescriptor(fileUriUds.fileType);
                if (typeDescriptor.belongsTo(uniformTypeDescriptor.UniformDataType.VIDEO)) {
                  this.targetVideoUri = fileUriUds.oriUri;
                }
              }
            }
          } else {
            hilog.info(0x0000, TAG, 'dragData is undefined');
          }
        };
      const destUri = fileUri.getUriFromPath(this.context!.distributedFilesDir);
      let options: DataSyncOptions = {
        destUri: destUri,
        fileConflictOptions: unifiedDataChannel.FileConflictOptions.OVERWRITE,
        progressIndicator: unifiedDataChannel.ProgressIndicator.DEFAULT,
        dataProgressListener: progressListener,
      };
      (event as DragEvent).startDataLoading(options);
    } catch (error) {
      const err = error as BusinessError;
      hilog.error(0x0000, TAG, `startDataLoading errorCode: ${err.code}, errorMessage: ${err.message}`);
    }
  }, { disableDataPrefetch: true })
  ```

#### Dragging Images and Text

This scenario involves dragging a mixture of images and text. For lightweight content of text and images, you can add the [Span](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-span#apis) and [ImageSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-imagespan#apis) child components to the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#apis) component. In addition, you can use the [RichEditor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#apis) component to build image-text content. For details about how to select an appropriate component, see [How do I implement a mixed text and image layout?](https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-23)

In some cases, different drop targets support different formats of the same content. In such situations, you can customize the dragged image and text content and set the drag data in UDMF multi-entry mode to adapt to different drop targets.

#### Dragging Text and Images Based on **Text**

**Running Effect**

**Figure 6**Dragging text and images based on the **Text** 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/zm4LVFBVSiGnrd9BbleleA/en-us_image_0000002823965755.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C5C65EA62CA1E7401B9C216CEC0E8B0C6242F03D54FF2AB659E6C7413A8E8A5)

**How to Implement**

By default, the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#apis) component can be dragged out. It receives the **UnifiedRecord** data corresponding to the text and image at the drop target and binds the data to the [Span](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-span#apis) and [ImageSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-imagespan#apis) child components dragged into the **Text** component. The implementation is simple, but interactive editing is not supported. In addition, the component to which the data is dragged must have the same style as the component from which the data is dragged.

```
Column() {
  Text() {
    // ...
  }
  // ...
}
// ...
.onDrop(async (event?: DragEvent) => {
  try {
    let dragData: UnifiedData = (event as DragEvent).getData() as UnifiedData;
    if (dragData !== undefined) {
      let records: Array<unifiedDataChannel.UnifiedRecord> = dragData.getRecords();
      if (records.length > 0) {
        for (let i = 0; i < records.length; i++) {
          let types = records[i].getTypes();
          if (types.includes(uniformTypeDescriptor.UniformDataType.FILE_URI)) {
            const fileUriUds =
              records[i].getEntry(uniformTypeDescriptor.UniformDataType.FILE_URI) as uniformDataStruct.FileUri;
            let typeDescriptor = uniformTypeDescriptor.getTypeDescriptor(fileUriUds.fileType);
            if (typeDescriptor.belongsTo(uniformTypeDescriptor.UniformDataType.IMAGE)) {
              this.targetImage = fileUriUds.oriUri;
            }
            continue;
          }
          if (types.includes(uniformTypeDescriptor.UniformDataType.PLAIN_TEXT)) {
            const plainTextUds =
              records[i].getEntry(uniformTypeDescriptor.UniformDataType.PLAIN_TEXT) as uniformDataStruct.PlainText;
            this.targetTextContent = plainTextUds.textContent;
            continue;
          }
          if (types.includes(uniformTypeDescriptor.UniformDataType.OPENHARMONY_PIXEL_MAP)) {
            const pixelMapUds =
              records[i].getEntry(uniformTypeDescriptor.UniformDataType.OPENHARMONY_PIXEL_MAP) as uniformDataStruct.PixelMap;
            this.targetImage = pixelMapUds.pixelMap;
            continue;
          }
        }
      }
      // ...
    }
    // ...
    event?.setResult(0);
  }
  // ...
})
```

#### Dragging Text and Images Based on **RichEditor**

**Running Effect**

**Figure 7**Dragging text and images based on the **RichEditor** 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/tlsy66G5TtO5D2OxGCBDBA/en-us_image_0000002824005739.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=250A9DCC525D726A02D23094FDF607A61939330CBC48095E56BD227C88A4CC64)

**How to Implement**

By default, the **RichEditor** component can be dragged and supports interactive editing. You do not need to manually construct the drag data at the drag source. On the drop target, you can dynamically add images and text to the **RichEditor** component using the [addImageSpan()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#addimagespan) and [addTextSpan()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#addtextspan) methods. In this way, you only need to declare the **RichEditor** component on the drag target. The received image and text content can be dynamically added, which is more convenient and flexible. The code development is simple, and the core code is as follows:

```
RichEditor({ controller: this.targetController })
// ...
  .allowDrop([uniformTypeDescriptor.UniformDataType.IMAGE,
    uniformTypeDescriptor.UniformDataType.OPENHARMONY_PIXEL_MAP, uniformTypeDescriptor.UniformDataType.TEXT,
    uniformTypeDescriptor.UniformDataType.PLAIN_TEXT])
  .onDrop((event: DragEvent) => {
    try {
      event.setResult(0);
      this.receiveDragData(event);
    } catch (error) {
      const err = error as BusinessError;
      hilog.error(0x0000, TAG, `on drop error, errorCode: ${err.code}, errorMessage: ${err.message}`);
    }
  })
```

```
async receiveDragData(event: DragEvent) {
  try {
    let dragData: UnifiedData = (event as DragEvent).getData() as UnifiedData;
    if (dragData !== undefined) {
      let records: Array<unifiedDataChannel.UnifiedRecord> = dragData.getRecords();
      if (records.length > 0) {
        for (let i = 0; i < records.length; i++) {
          let types = records[i].getTypes();
          if (types.includes(uniformTypeDescriptor.UniformDataType.FILE_URI)) {
            const fileUriUds =
              records[i].getEntry(uniformTypeDescriptor.UniformDataType.FILE_URI) as uniformDataStruct.FileUri;
            let typeDescriptor = uniformTypeDescriptor.getTypeDescriptor(fileUriUds.fileType);
            if (typeDescriptor.belongsTo(uniformTypeDescriptor.UniformDataType.IMAGE)) {
              this.targetController.addImageSpan(fileUriUds.oriUri,
                {
                  imageStyle: this.imageStyle,
                  offset: this.targetController.getCaretOffset()
                })
            }
            continue;
          }
          if (types.includes(uniformTypeDescriptor.UniformDataType.PLAIN_TEXT)) {
            const plainTextUds =
              records[i].getEntry(uniformTypeDescriptor.UniformDataType.PLAIN_TEXT) as uniformDataStruct.PlainText;
            this.targetController.addTextSpan(plainTextUds.textContent,
              {
                style: this.textStyle,
                offset: this.targetController.getCaretOffset(),
              })
            continue;
          }
          if (types.includes(uniformTypeDescriptor.UniformDataType.OPENHARMONY_PIXEL_MAP)) {
            const pixelMapUds =
              records[i].getEntry(uniformTypeDescriptor.UniformDataType.OPENHARMONY_PIXEL_MAP) as uniformDataStruct.PixelMap;
            this.targetController.addImageSpan(pixelMapUds.pixelMap,
              {
                imageStyle: this.imageStyle,
                offset: this.targetController.getCaretOffset()
              })
            continue;
          }
        }
      }
      // ...
    }
    // ...
  }
  // ...
}
```

When using the **RichEditor** component, you need to manually call [setResult()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#setresult10) of [DragEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#dragevent7) in the [onDrop()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondrop) callback to set the drag result. Otherwise, the default [onDrop()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondrop) API is executed, causing the text to be dropped twice. For details, see the [onDrop()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondrop) API.

#### Dragging text and images based on the UDMF's multi-entry feature

**Running Effect**

**Figure 8**Dragging Images and Text Based on the Multi-Entry Feature 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/GjN9txpzTHS41CE2_eKzTQ/en-us_image_0000002795565708.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDE469F20013D5F19F5835605B1AEDBFCA6561B709DA94AE9BC471434987C6A1)

**How to Implement**

Multi-entry data is manually created at the drag source for dragging. This method is flexible. However, the code development is complex because you need to manually create drag data.

**How to Develop**

1. In the onDragStart() callback of the RichEditor component at the drag source, construct drag data based on the selected content.
  ```
  RichEditor({ controller: this.sourceController })
  // ...
    .onSelectionChange((value: RichEditorRange) => {
      this.selectedStartIndex = value.start as number;
      this.selectedEndIndex = value.end as number;
    })
    // ...
    .onDragStart((event) => {
      try {
        const selection = this.sourceController.getSelection();
        // construct drag data
        this.buildUnifiedRecords(selection);
        event.setData(this.unifiedData);
      } catch (error) {
        const err = error as BusinessError;
        hilog.error(0x0000, TAG, `%{public}s`, err.code, err.message);
      }
    })
    // ...
  ```
2. Encapsulate the buildUnifiedRecords() function to construct drag data of images and text.
  ```
  buildUnifiedRecords(selection: RichEditorSelection) {
    try {
      selection.spans.forEach(async (item) => {
        if (typeof (item as RichEditorImageSpanResult)['imageStyle'] != 'undefined') {
          let originImageUri = this.getOriginImageUri();
          const imageData: uniformDataStruct.FileUri = {
            uniformDataType: 'general.file-uri',
            oriUri: originImageUri,
            fileType: 'general.image'
          }
          const unifiedRecord =
            new unifiedDataChannel.UnifiedRecord(uniformTypeDescriptor.UniformDataType.FILE_URI, imageData);
          let createdPixelMap = this.getOriginPixelMap();
          if (createdPixelMap) {
            let pixelMap: uniformDataStruct.PixelMap = {
              uniformDataType: 'openharmony.pixel-map',
              pixelMap: createdPixelMap,
            }
            unifiedRecord.addEntry(uniformTypeDescriptor.UniformDataType.OPENHARMONY_PIXEL_MAP, pixelMap);
            this.unifiedData.addRecord(unifiedRecord);
          }
          // ...
        } else {
          if (typeof (item as RichEditorTextSpanResult)['value'] != 'undefined') {
            const selectedText = this.getSelectedText(item as RichEditorTextSpanResult);
            const textData: uniformDataStruct.PlainText = {
              uniformDataType: 'general.plain-text',
              textContent: selectedText
            }
            const unifiedRecord =
              new unifiedDataChannel.UnifiedRecord(uniformTypeDescriptor.UniformDataType.PLAIN_TEXT, textData);
            this.unifiedData.addRecord(unifiedRecord);
          }
        }
      })
    }
    // ...
  }
  ```
3. Encapsulate the getOriginImageUri(), getOriginPixelMap(), and getSelectedText() functions.
  ```
  getOriginImageUri(): string {
    let filePath = this.context.filesDir + '/river.png';
    try {
      let data = this.context.resourceManager.getRawFdSync('river.png');
      let dest = fileIo.openSync(filePath, fileIo.OpenMode.CREATE | fileIo.OpenMode.READ_WRITE);
      let bufferSize = data.length as number;
      let buf = new ArrayBuffer(bufferSize);
      fileIo.readSync(data.fd, buf, { offset: data.offset, length: bufferSize });
      fileIo.writeSync(dest.fd, buf, { offset: 0, length: bufferSize });
      fileIo.close(dest.fd).catch((err: BusinessError) => {
        hilog.error(0x0000, TAG, `getOriginImageUri failed. code=${err.code}, message=${err.message}`);
      });
      this.context.resourceManager.closeRawFd('river.png');
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(0x0000, TAG, `getOriginImageUri failed. code=${err.code}, message=${err.message}`);
    }
    const originImageUri = fileUri.getUriFromPath(filePath);
    return originImageUri;
  }
  ```
  ```
  getOriginPixelMap(): PixelMap | undefined {
    try {
      let data = this.context.resourceManager.getRawFileContentSync('river.png');
      let arrayBuffer = data.buffer.slice(0);
      let imageSource: image.ImageSource = image.createImageSource(arrayBuffer);
      let value = imageSource.getImageInfoSync();
      let opts: image.DecodingOptions = {
        editable: true,
        desiredSize: {
          height: value.size.height,
          width: value.size.width
        }
      };
      let pixelMap = imageSource.createPixelMapSync(opts);
      return pixelMap;
    }
    // ...
  }
  ```
  ```
  getSelectedText(item: RichEditorTextSpanResult): string {
    const textStart: number = item.spanPosition.spanRange[0];
    const textEnd: number = item.spanPosition.spanRange[1];
    let textSelected: string = '';
    if (textStart >= this.selectedStartIndex) {
      const begin = 0;
      const end = Math.min(textEnd, this.selectedEndIndex) - textStart;
      textSelected = item.value.substring(begin, end);
    } else {
      const begin = this.selectedStartIndex - textStart;
      const end = Math.min(this.selectedEndIndex, textEnd) - textStart;
      textSelected = item.value.substring(begin, end);
    }
    return textSelected;
  }
  ```
4. Obtain the drag data in the onDrop() callback and call the getEntry() API to read the data in the required format.
  ```
  RichEditor({ controller: this.targetController1 })
  // ...
    .allowDrop([uniformTypeDescriptor.UniformDataType.OPENHARMONY_PIXEL_MAP,
      uniformTypeDescriptor.UniformDataType.PLAIN_TEXT, uniformTypeDescriptor.UniformDataType.TEXT])
    .onDrop((event: DragEvent) => {
      event.setResult(0);
      this.receiveDragData(event, DROP_AREA.PIXELMAP_AREA);
    })
  ```
  ```
  RichEditor({ controller: this.targetController2 })
  // ...
    .allowDrop([uniformTypeDescriptor.UniformDataType.PLAIN_TEXT, uniformTypeDescriptor.UniformDataType.TEXT,
      uniformTypeDescriptor.UniformDataType.IMAGE])
    .onDrop((event: DragEvent) => {
      try {
        event.setResult(0);
        this.receiveDragData(event, DROP_AREA.URI_AREA);
      } catch (error) {
        const err = error as BusinessError;
        hilog.error(0x0000, TAG, `startDataLoading errorCode: ${err.code}, errorMessage: ${err.message}`);
      }
    })
  ```
  ```
  receiveDragData(event: DragEvent, area: DROP_AREA) {
    try {
      let dragData: UnifiedData = (event as DragEvent).getData() as UnifiedData;
      if (dragData !== undefined) {
        let records: Array<unifiedDataChannel.UnifiedRecord> = dragData.getRecords();
        if (records.length > 0) {
          for (let i = 0; i < records.length; i++) {
            let types = records[i].getTypes();
            if (area === DROP_AREA.URI_AREA) {
              if (types.includes(uniformTypeDescriptor.UniformDataType.FILE_URI)) {
                const fileUriUds =
                  records[i].getEntry(uniformTypeDescriptor.UniformDataType.FILE_URI) as uniformDataStruct.FileUri;
                let typeDescriptor = uniformTypeDescriptor.getTypeDescriptor(fileUriUds.fileType);
                if (typeDescriptor.belongsTo(uniformTypeDescriptor.UniformDataType.IMAGE)) {
                  let targetImage = fileUriUds.oriUri;
                  this.targetController2.addImageSpan(targetImage,
                    {
                      imageStyle: this.imageStyle,
                      offset: this.targetController2.getCaretOffset()
                    })
                }
                continue;
              }
              if (types.includes(uniformTypeDescriptor.UniformDataType.PLAIN_TEXT)) {
                const plainTextUds =
                  records[i].getEntry(uniformTypeDescriptor.UniformDataType.PLAIN_TEXT) as uniformDataStruct.PlainText;
                this.targetController2.addTextSpan(plainTextUds.textContent,
                  {
                    style: this.textStyle,
                    offset: this.targetController2.getCaretOffset()
                  })
                continue;
              }
            } else {
              if (types.includes(uniformTypeDescriptor.UniformDataType.OPENHARMONY_PIXEL_MAP)) {
                const pixelMapUds =
                  records[i].getEntry(uniformTypeDescriptor.UniformDataType.OPENHARMONY_PIXEL_MAP) as uniformDataStruct.PixelMap;
                let targetImage = pixelMapUds.pixelMap;
                this.targetController1.addImageSpan(targetImage,
                  {
                    imageStyle: this.imageStyle,
                    offset: this.targetController1.getCaretOffset()
                  })
                continue;
              }
              if (types.includes(uniformTypeDescriptor.UniformDataType.PLAIN_TEXT)) {
                const plainTextUds =
                  records[i].getEntry(uniformTypeDescriptor.UniformDataType.PLAIN_TEXT) as uniformDataStruct.PlainText;
                this.targetController1.addTextSpan(plainTextUds.textContent,
                  {
                    style: this.textStyle,
                    offset: this.targetController1.getCaretOffset()
                  })
                continue;
              }
            }
          }
        }
        // ...
      }
      // ...
      event.setResult(DragResult.DRAG_SUCCESSFUL);
    }
    // ...
  }
  ```

#### Drag-and-Drop Across Split Screens

The drag-and drop framework can be used with the system's split-screen capability to allow data to be moved from one split-screen page to another. This feature enables cross-app drag-and-drop and cross-page drag-and-drop within the same app.

**How to Use**

An app needs to [declare the support for the split-screen mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/multi-window-support#declaring-the-support-for-the-split-screen-mode) and customize the drag-and-drop response as required.

**Running Effect**

**Figure 9**Drag-and-Drop Across Split Screens 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/GPdOWtUiQlesjosMWqYdqg/en-us_image_0000002795405764.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=3DE0D31C322B4CD35FCEEC0014838B6A39A19EFC170925F27D979D5D91F0D655)

#### Drag-and-Drop Across Devices

The drag-and-drop framework can be used with the system's screen hopping capability to implement cross-device drag-and-drop. With this feature, users can seamlessly move data between two tablets or 2-in-1 devices.

**How to Use**

Ensure that the requirements mentioned in the constraints are met, and customize the drag-and-drop response as required.

**Result**

**Figure 10**Drag-and-drop across devices 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/QPMaEo57R6qlxN-ssaW0VA/en-us_image_0000002795565710.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=6891440EBBA66AF6D3C546D3A3142EF72E6207B4F81528AFF9081B9B29D6FA04)

#### Drag-and-Drop to Celia or SuperHub

You can drag data to SuperHub to implement cross-app drag-and-drop or cross-device data transfer. You can also drag data to Celia to process the drag data by leveraging the system's AI capability. Celia and SuperHub support data types defined in the [UnifiedRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-unifieddatachannel#unifiedrecord). You need to construct the corresponding data when dragging.

**Constraints**

The app's pre-built [resource files](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/resource-categories-and-access#resource-group-directories) (existing resource files in the HAP before app installation) cannot be dragged to Celia or SuperHub.

**Running Effect**

**Figure 11**Dragging data to Celia 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/6e_SFl7fTuqttlX-nrnvmg/en-us_image_0000002823965749.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=890B89923C02DC9E4FAE21953E01A9A3683BE98E2FF55FE3F04F8CD3909BD74A)

**Figure 12**Dragging data to SuperHub 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/ejswIm1kSDCBBVmMqDKlEg/en-us_image_0000002795405768.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=A13E150277A137515298E3EC43CB8F6C22A998B5CA467AF297C191714AF1201F)

#### FAQs

#### The emulator cannot recognize AI drag content.

The emulator does not support the calling of the [textRecognition](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/core-vision-text-recognition) API. You are advised to use a real device for debugging. For details, see [Emulator Support](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/core-vision-introduction#emulator-support) of the basic visual service.

#### The long-press gesture for triggering drag conflicts with the long-press gesture.

If a component needs to process the long-press gesture and support the drag-and-drop capability (the trigger of drag-and-drop is a long press of 500 ms and a movement of 10 vp), you can use **parallelGesture** to process multiple gesture events to avoid conflicts. For details, see [Gesture Binding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-settings).

#### Color difference occurs between the dragged and the dropped PixelMap.

When dragging out a PixelMap, you need to set the encoding format of the current PixelMap. Otherwise, the drop target cannot determine the encoding format of the PixelMap and processes the PixelMap according to the default behavior. As a result, color difference may occur. The default encoding format of the PixelMap is **BGRA_8888**. If the drag source does not specify the encoding format of the PixelMap, the drop target decodes the PixelMap in RGBA format. If the drag source specifies the encoding format of the PixelMap, the drop target can obtain the encoding format of the drag source through **systemDefinedPixelMap.details**, **details['pixel-format']**, and then decode the PixelMap in this format.

#### The layout format of the drag data with images and texts is different from that of the original drag source.

Currently, dragging the data with images and texts can be implemented through HTML. However, the component of the drop target may not be in HTML format, such as **RichEditor** and **RichText**. The current system capability is weak in format conversion of various rich text data, and the layout style consistency cannot be ensured. It is recommended that the multi-entry adaptation solution be used for dragging data with images and texts. For details, see [Dragging text and images based on the UDMF's multi-entry feature](#section5352104013812).

#### Text cannot be dragged after selected by a long press.

To drag text that has been selected via a long press, you need to set the **copyOptions** attribute. Otherwise, the long-press selection logic will not be triggered.

#### Dragging text to some "input boxes" does not respond.

By default, ArkUI supports the following components: **Search**, **TextInput**, **TextArea**, and **Video**. If the **Text** component is used to implement the input box during app implementation, the drag event cannot be responded by default. To respond to the drag event, you need to set the **allowDrop** attribute and call the **onDrop** API.

#### After the dragging to Celia, a message is displayed, indicating that this type of data cannot be processed.

This issue is usually caused by improper drag and drop data source settings. For example, if the URI of the file to be dragged is invalid, the UDMF cannot read data during data drop, resulting in a drop failure. When initiating drag and drop, you need to correctly set the drag and drop data to avoid empty or invalid drag and drop data, such as invalid URIs.

#### The drop target fails to drop data even if a green badge is displayed.

The green badge indicates that the drop target component has just set the current drag and drop data type in the **allowDrop** list, indicating that the component supports the drop of this type of data. However, whether the drop is successful depends on whether the drop target component correctly processes the drag and drop data in the **onDrop** logic. If the data is not processed and the UI is not refreshed, or the data fails to be read, the drop may fail. The drop target app must check whether the current drag and drop data is processed and the UI is refreshed in the **onDrop** callback, and check whether the current drag and drop data is invalid, such as invalid URIs and invalid online addresses.

#### Sample Code

- Implementing Custom Drag-and-Drop of Components
