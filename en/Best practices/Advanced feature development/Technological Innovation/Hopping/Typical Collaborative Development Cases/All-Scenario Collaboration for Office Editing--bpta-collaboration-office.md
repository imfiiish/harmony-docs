---
title: "All-Scenario Collaboration for Office Editing"
source: https://developer.huawei.com/consumer/en/doc/doccenter-advanced-features/bpta-collaboration-office
fileName: bpta-collaboration-office
lang: en
section: "Best practices > Advanced feature development > Technological Innovation > Hopping > Typical Collaborative Development Cases"
updated: "2026-11-23 13:48:02"
---
# All-Scenario Collaboration for Office Editing

#### Overview

All-scenario collaboration is the core of HarmonyOS distributed capabilities. It integrates resources of multiple devices to achieve seamless cross-device experience. In office editing scenarios, users often need to perform collaborative operations on multiple devices, for example, inserting images from other devices, using other devices as extended screens to edit multiple documents at the same time, or switching between different devices. By integrating the all-scenario collaboration capability, your app can help users achieve multi-device collaboration, reducing efficiency loss and distraction caused by device switching and allowing users to focus on tasks instead of data transmission and switching between devices.

This document is intended for developers and product managers in office scenarios and provides scenario examples and development guidelines. Before you start, you are advised to have a basic understanding of ArkTS projects. If you want to debug and develop the project code, you are advised to prepare at least two devices. Currently, the all-scenario capability does not support debugging on the Emulator.

Currently, integrating web editing pages has become the mainstream solution for office apps. However, how the app side communicates with the web side in this architecture is the main difficulty in accessing the all-scenario collaboration capability. The following describes [Inserting Images and Text from Other Devices](#section94919784915), [Switching Devices to Continue Editing](#section1099115610472), and [Sharing and Collaboration](#section1739891118221) based on the app that integrates the web editing page. Specifically:

- User Experience: describes the experience improvement after the app is connected according to the suggestions in this topic and the restrictions on the use of the app.
- Inserting Images and Text from Other Devices: describes how the app quickly obtains image and text data from other devices in different ways if such data is required during office editing.
- Switching Devices to Continue Editing: describes how the app implements quick device switching for editing. For example, office devices are switched when a user edits a document on their phone on the way to work and continues editing on their PC at work.
- Sharing and Collaboration: describes how the app allows users to quickly invite others to edit documents through interaction between devices.
- Sample Code: describes the sample code for the development. You can download the installation package and use it together with this topic, or debug and develop it by yourself.

If your app does not involve web page integration, you can refer to the experience design and code examples provided in this topic to replace app-web interaction with direct in-app data retrieval and writing.

#### User Experience

#### Experience

|  | Feature | Feature Experience |  |
| --- | --- | --- | --- |
| Inserting images and text from other devices | Inserting images through cross-device interconnection | 1. A user starts the app on a tablet or PC. 2. The user taps or clicks the cross-device interconnection button of the app. 3. A dialog box is displayed for the user to select a device to take photos or select images from the gallery on a device. 4. The user takes photos or selects images by or from another device. 5. The image is inserted into the document. |  |
| Inserting images and text from other devices | Tap to Transfer for inserting files or images | 1. A user starts the app on a PC. 2. The user taps the PC window with a phone to transfer images or files from the phone to the PC. 3. After received, the images will be directly displayed, and the files will be displayed as links. |  |
| Inserting images and text from other devices | Cross-device clipboard | 1. A user enables screen hopping on two or more devices (at least one PC) and selects the device to be shared. 2. The user copies the text or image. 3. The user pastes the copied text or image to the app on the other device. The text and image are displayed properly. |  |
| Inserting images and text from other devices | Drag-and-drop across devices | 1. A user enables screen hopping on two or more devices and connects the mouse. 2. The user drags the text or image to the app window on the other device. 3. The text and image are displayed properly. |  |
| Switching devices to continue editing | App continuation | 1. A user starts the app on the source device and wants to switch to the peer device to continue editing. 2. The user taps or clicks the app icon in the docker bar on the peer device. 3. The document is opened on the peer device. |  |
| Sharing and collaboration | Tap to Transfer for invitation | 1. User A starts the app. 2. The device of user A taps that of user B. 3. The document is opened on the device of user B. |  |
| Sharing and collaboration | Grab & drop for invitation | 1. User A starts the app. 2. User A grabs and drops the document to the device of user B. For details about the gesture, see [Use Cases](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gestures-share-overview#use-cases). 3. The document is opened on the device of user B. |  |

#### Constraints

|  | Feature | Device Version | Device Type (Common Devices in the Vertical Domain, Such as Phones, Tablets, and PCs) | Logging In to Both Devices Using the Same HUAWEI ID | Enabling WLAN and Bluetooth on Both Devices | Configuration | Other Constraints |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Inserting images and text from other devices | Inserting images through cross-device interconnection | HarmonyOS NEXT Developer Preview0 or later | Local device: tablet or PCRemote device: mobile phone or tablet with the camera capability | √ | √ (If possible, it is recommended that the two devices be connected to the same LAN to improve the camera wake-up speed.) | Enable **Device interconnectivity** under **Settings** > **More connectivity options**. | A PC can invoke tablets and phones, while a tablet can only invoke phones. The local device and remote device cannot be of the same type. |
| Tap to Transfer for inserting files or images | Phones and PCs running HarmonyOS 6.0 or later. Phones in nova/Enjoy series do not support this feature. | Initiator: phone or foldable phone in bar modeReceiver: PC | √ | × | Enable **Huawei Share Service** under **Settings** > **More connectivity options** > **Huawei Share** > **More settings** on both devices. | The app window needs to be started on the PC.For details about the restrictions on the angle and phone case thickness for Tap to Transfer, see [Constraints](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/knock-share-pc-phones-overview#constraints). |  |
| Cross-device clipboard | HarmonyOS NEXT Developer Preview0 or later | Phone, tablet, and PC | √ | √ | Enable **Cross-device clipboard** under **Settings** > **More connectivity options** on both devices. | / |  |
| Drag-and-drop across devices | HarmonyOS NEXT Developer Preview0 | A PC must be connected, or a tablet that supports PC mode must be connected. | √ | √ | Enable **Keyboard & mouse sharing** under **Settings** > **More connectivity options** on both devices. | / |  |
| Switching devices to continue editing | App continuation | HarmonyOS NEXT Developer Preview0 or later | Phone, tablet, and PC | √ | √ | Enable **Handover** under **Settings** > **More connectivity options** on both devices. | / |
| Sharing and collaboration | Tap to Transfer for invitation | Phones running HarmonyOS 5.0 or later. Phones in nova/Enjoy series do not support this feature. | Phone or foldable phone in bar mode | × | √ | Enable **Huawei Share Service** under **Settings** > **More connectivity options** > **Huawei Share** > **More settings** on both devices. | Links can also be shared between phones and PCs. However, the same HUAWEI ID must be used to log in to the two devices, and the phone and PC must run HarmonyOS 6.0 or later. |
| Grab & drop for invitation | [6.0.0(20) Beta1](https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/overview-600#section1836613212578) or later | All device types | × | × | Enable **Huawei Share Service** under **Settings** > **More connectivity options** > **Huawei Share** > **More settings** on both devices. | For details about the device model restrictions, see the Huawei HarmonyOS PC models and versions for grab & drop. |  |

#### Inserting Images and Text from Other Devices

With increasing personal devices, a user often needs to obtain images or text from other devices. HarmonyOS provides multiple methods that simplify user operations, lower development costs, and enable direct data transmission across devices, effectively reducing the boundaries between them. This section describes how to quickly obtain data from other devices in different ways.

#### Inserting Images Through Cross-Device Interconnection

Cross-device interconnection provides camera, scanning, and gallery access across devices. Tablets and PCs can call these capabilities of a phone to quickly insert images from other devices into a document.

**How to implement**

A button is embedded into the web page through rendering at the same layer. When the button is clicked, [createCollaborationServiceMenuItems()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-collaborationservice#createcollaborationservicemenuitems-1) is called to create a device selection menu. After the user performs an operation on the peer device (such as taking a photo), the data (buffer or URI) is returned through the [onState()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-collaborationservice#onstate) callback. The app uploads the data to the server based on the data type, and then inserts the image into the web editor through [runJavaScript()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#runjavascript).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/m1Ioo8u3R1uNG_rs7uRK-Q/en-us_image_0000002823964417.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=330992856A99FFB90A17DFFC51478646E0D18AE2CE0F5F82ABFDAA096EF12190)

**How to develop**

1. Perform same-layer rendering for the web page.
  1. On the web page, mark the HTML tags that need to be rendered at the same layer. In this example, the object tag is used for rendering. You can also use the embed tag. For details, see Same-Layer Rendering Tags of the Web Page.
    ```
    <object type="test" id="crossDeviceEmbed" class="crossDevice-btn" title="Cross-Device Share"></object>
    ```
  2. On the app side, use enableNativeEmbedMode() to enable same-layer rendering and use registerNativeEmbedRule() to register the object tag. The second parameter 'test' must have the same value of type in the HTML tag in step a.
    ```
    Web({
      src: `${this.viewModel.SERVER_URL}/edit.html?docId=${encodeURIComponent(this.getSafeDocIdForUrl())}`,
      controller: this.viewModel.controller
    })
    // ...
      .enableNativeEmbedMode(true)
      .registerNativeEmbedRule('object', 'test')
    ```
  3. Create a custom component, which will be rendered on the web page.
    Create [Component](https://developer.huawei.com/consumer/en/doc/atomic-ascf/custom-components-component), encapsulate the button, add the [onClick()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-click#onclick12) event to the button to respond to user gestures, and bind the menu using [bindContextMenu()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-menu#bindcontextmenu12). The first parameter is used to control the display and hiding of the menu and respond to the click event.
    ```
    @Component
    struct CrossDeviceComponent {
      // Whether cross-device relay is active.
      @State isCrossDevice: boolean = false;
      // Builder params (position, size, onClick).
      @Prop param: CrossDeviceEmbedParams;
    
      build() {
        Button() {
          // ...
        }
        // ...
        .onClick(() => {
          this.isCrossDevice = true;
        })
        .bindContextMenu(this.isCrossDevice, crossDeviceMenu(), {
          aboutToDisappear: () => {
            this.isCrossDevice = false;
          }
        })
      }
    }
    ```
    Encapsulate [Component](https://developer.huawei.com/consumer/en/doc/atomic-ascf/custom-components-component) as **Builder** (for details, see [@Builder Decorator: Custom Builder Function](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builder)) for subsequent calls.
    ```
    /**
     * Builder for cross-device button content in native embed.
     */
    @Builder
    export function CrossDeviceEmbedBuilder(params: CrossDeviceEmbedParams) {
      CrossDeviceComponent({ param: params })
    }
    ```
  4. Create NodeController to manage operations such as creating, displaying, and updating custom nodes, and mount custom nodes to NodeContainer.
    - Override the makeNode() method to create a UI node. Check the root node destruction status. If the node has been destroyed, null is returned. If the root node already exists, the corresponding FrameNode is returned. Otherwise, create a new BuilderNode and build a cross-device embedded UI.
    - Define updateNode() to update node parameters and call the update method of the root node.
    - Define getEmbedId() to return the embedded identifier.
    - Define setDestroy() to set the destruction status. The root node is cleared when being destroyed.
    - Define postEvent() to process the touch event and forward it to the root node for processing.
      ```
      export class CrossDeviceNodeController extends NodeController {
        // Builder node for cross-device button UI.
        private rootNode: BuilderNode<CrossDeviceEmbedParams[]> | undefined | null = null;
        // Embed id from Web.
        private embedId: string = '';
        // Surface id for native embed.
        private surfaceId: string = '';
        // Render type (display/texture).
        private renderType: NodeRenderType = NodeRenderType.RENDER_TYPE_DISPLAY;
        // Node width in vp.
        private width: number = 0;
        // Node height in vp.
        private height: number = 0;
        // Whether controller is destroyed.
        private isDestroy: boolean = false;
      
        setRenderOption(params: NodeControllerParams): void {
          this.surfaceId = params.surfaceId;
          this.renderType = params.renderType;
          this.embedId = params.embedId;
          this.width = params.width;
          this.height = params.height;
        }
      
        makeNode(uiContext: UIContext): FrameNode | null {
          if (this.isDestroy) {
            return null;
          }
          if (this.rootNode) {
            return this.rootNode.getFrameNode();
          }
          this.rootNode = new BuilderNode(uiContext, {
            surfaceId: this.surfaceId,
            type: this.renderType
          });
          if (!this.rootNode) {
            return null;
          }
          this.rootNode.build(wrapBuilder(CrossDeviceEmbedBuilder), {
            width: this.width,
            height: this.height,
          });
          return this.rootNode.getFrameNode();
        }
      
        updateNode(arg: CrossDeviceEmbedParams): void {
          this.rootNode?.update(arg);
        }
      
        getEmbedId(): string {
          return this.embedId;
        }
      
        setDestroy(isDestroy: boolean): void {
          this.isDestroy = isDestroy;
          if (this.isDestroy) {
            this.rootNode = null;
          }
        }
      
        postEvent(event: TouchEvent | undefined): boolean {
          return (this.rootNode?.postTouchEvent(event) as boolean) ?? false;
        }
      }
      ```
  5. Listen for lifecycle changes of the same-layer rendering.
    After this listener is enabled, when a tag supported by the same-layer rendering exists on the web page, the ArkWeb kernel triggers the callback function. You need to call [onNativeEmbedLifecycleChange()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onnativeembedlifecyclechange11) to listen for lifecycle changes of the same-layer rendering tag. When the same-layer rendering tag of the web page is created, updated, or destroyed, the same-layer rendering component should also be created, updated, or destroyed accordingly.
    ```
    Web({
      src: `${this.viewModel.SERVER_URL}/edit.html?docId=${encodeURIComponent(this.getSafeDocIdForUrl())}`,
      controller: this.viewModel.controller
    })
    // ...
      .onNativeEmbedLifecycleChange((embed: NativeEmbedDataInfo) => {
        const componentId = embed.info?.id?.toString() ?? '';
        const uiContext = this.getUIContext();
        if (embed.status === NativeEmbedStatus.CREATE) {
          this.viewModel.embedLifecycleCreate(embed, uiContext, componentId);
          this.componentIdArr = [...this.componentIdArr, componentId];
        } else if (embed.status === NativeEmbedStatus.UPDATE) {
          this.viewModel.embedLifecycleUpdate(embed, uiContext, componentId, this.isCrossDevice)
        } else if (embed.status === NativeEmbedStatus.DESTROY) {
          hilog.info(Constant.HILOG_DOMAIN, LOG_TAG, `NativeEmbed destroy: ${componentId}`);
          this.viewModel.embedLifecycleDestroy(componentId);
          this.componentIdArr = this.componentIdArr.filter((id: string) => id !== componentId);
        }
      })
    ```
    Component creation:
    ```
    embedLifecycleCreate(embed: NativeEmbedDataInfo, uiContext: UIContext, componentId: string) {
      const params: NodeControllerParams = {
        surfaceId: embed.surfaceId as string,
        type: embed.info?.type as string,
        renderType: NodeRenderType.RENDER_TYPE_TEXTURE,
        embedId: embed.embedId as string,
        width: uiContext.px2vp(embed.info?.width ?? 0),
        height: uiContext.px2vp(embed.info?.height ?? 0),
      };
      const nodeController = new CrossDeviceNodeController();
      nodeController.setRenderOption(params);
      nodeController.setDestroy(false);
      this.nodeControllerMap.set(componentId, nodeController);
      this.widthMap.set(componentId, params.width);
      this.heightMap.set(componentId, params.height);
      let edges: Edges = {
        left: `${embed.info?.position?.x as number}px`,
        top: `${embed.info?.position?.y as number}px`
      };
      this.positionMap.set(componentId, edges);
    }
    ```
    Component update:
    ```
    embedLifecycleUpdate(embed: NativeEmbedDataInfo, uiContext: UIContext, componentId: string, isCrossDevice: boolean) {
      const nodeController = this.nodeControllerMap.get(componentId);
      let edges: Edges = {
        left: `${embed.info?.position?.x as number}px`,
        top: `${embed.info?.position?.y as number}px`
      };
      this.positionMap.set(componentId, edges);
      const width = uiContext.px2vp(embed.info?.width ?? 0);
      const height = uiContext.px2vp(embed.info?.height ?? 0);
      this.widthMap.set(componentId, width);
      this.heightMap.set(componentId, height);
      nodeController?.updateNode({
        width: width,
        height: height,
        crossButtonX: edges.left,
        crossButtonY: edges.top,
        isCrossDevice: isCrossDevice,
        onClick: () => {
        }
      });
    }
    ```
    Component destruction:
    ```
    embedLifecycleDestroy(componentId: string) {
      const nodeController = this.nodeControllerMap.get(componentId);
      nodeController?.setDestroy(true);
      this.nodeControllerMap.delete(componentId);
      this.positionMap.delete(componentId);
      this.widthMap.delete(componentId);
      this.heightMap.delete(componentId);
    }
    ```
2. Implement a cross-device service interconnection menu.
  1. Build a list selector. The createCollaborationServiceMenuItems() component displays a list of devices with required capabilities on the network. It is called in the Menu component.
    ```
    @Builder
    function crossDeviceMenu() {
      Menu() {
        // Add cross-device menu items, supporting up to 5 images.
        createCollaborationServiceMenuItems([CollaborationServiceFilter.ALL], 5)
      }
    }
    ```
  2. Display a dialog box on the page, indicating the status of the peer app. Implement the onState() method as the data receiving callback. This method receives three parameters: stateCode indicates the operation completion status, bufferType indicates the type of the returned data, and buffer indicates the content of the returned data. In the callback, call the webViewHelper.doInsertPicture() method encapsulated by the app to transfer data to the web side.
    ```
    // Cross-device communication state dialog component.
    CollaborationServiceStateDialog({
      onState: (stateCode: number, bufferType: string, buffer: ArrayBuffer): void => {
        this.webViewHelper.doInsertPicture(stateCode, bufferType, buffer);
      }
    })
    ```
3. Insert the web image.
  1. Implement doInsertPicture(), encapsulate the file as WebFileData, and use runJavaScript() to execute the web function.
    ```
    /**
     * Process image data returned from remote device
     * @param stateCode Completion status code
     * @param bufferType Returned data type
     * @param buffer Returned image data
     */
    public doInsertPicture(stateCode: number, bufferType: string, buffer: ArrayBuffer): void {
      // ...
        this.viewModel.handleCrossDeviceImage(buffer, `cross-device-image-${Date.now()}.jpg`, 'image/jpeg')
          .then(() => {
            // Show success message.
            this.showToast('Image added to editor');
          })
          // ...
    }
    ```
    ```
    public async handleCrossDeviceImage(buffer: ArrayBuffer, fileName: string, mimeType: string): Promise<void> {
      // ...
        const serverFilePath = await this.fileUploadUtil.uploadBufferToServer(buffer, fileName, mimeType);
        const webFileData: WebFileData = {
          uri: serverFilePath,
          mimeType: mimeType,
          fileName: fileName,
          title: fileName
        };
        hilog.info(Constant.HILOG_DOMAIN, LOG_TAG, 'Sending cross-device image to Web page, server path: %{public}s',
          serverFilePath);
        await this.controller.runJavaScript(`receiveFileToEditor(${JSON.stringify(webFileData)})`);
        // ...
    }
    ```
  2. Inject the image to the frontend page. This step depends on the specific service implementation and the original editor code framework. The frontend page obtains the URI parameter transferred by ArkTS for page display.
    ```
    function registerReceiveFileToEditor() {
      window.receiveFileToEditor = function (fileData) {
        const parsedData = parseNativeFileData(fileData);
        if (!parsedData) {
          return;
        }
        ensureEditModeForNativeInsert();
        const editor = document.getElementById('editor');
        if (editor) {
          applyDropPositionIfSaved(editor);
        }
        const displayFileName = getDisplayFileNameFromParsedData(parsedData);
        const fileType = inferNativeFileType(parsedData);
        handleNativeFileByType(parsedData, fileType, displayFileName);
      };
    }
    ```

#### Drag-and-Drop Across Devices

The drag-and-drop capability allows users to freely drag images or text to other windows. After drag-and-drop adaptation, HarmonyOS also supports cross-device drag-and-drop.

**How to implement**

Drop:

In the [onDrop()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#ondrop) event of **WebView**, use [getData()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#getdata10) to obtain the [UnifiedData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-events-drag-drop#unifieddata10) object. The processing priority is as follows:

1. Process HTML data first. If HTML data exists, parse the HTML data, extract images from the HTML data, and insert the text and images in sequence.
2. If no HTML data exists, process the data based on the data type:
  - -- Text: directly inserted
  - -- Images, files, and videos: uploaded and then inserted
  - -- Hyperlink: directly inserted
  The following figure shows the timing diagram of the drop.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/prS9kubASbOjQOZRg6eStQ/en-us_image_0000002795564370.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=94E05ECBC6F06B86C628A573550E3464845841D70D191D5E4D19232795B44103)

Drag:

The system supports this feature. No adaptation is required.

**How to develop**

1. Drop data into the web page.
  1. Customize dropping: Use onDrop() for listening. When the web component detects a drop, the listener is triggered. The app should process the dropped data.
    ```
    Web({
      src: `${this.viewModel.SERVER_URL}/edit.html?docId=${encodeURIComponent(this.getSafeDocIdForUrl())}`,
      controller: this.viewModel.controller
    })
    // ...
      .onDrop((dragEvent?: DragEvent) => {
        hilog.info(Constant.HILOG_DOMAIN, LOG_TAG, 'Drag completed, start processing drag data.');
        this.isDraggingOver = false;
        if (dragEvent) {
          try {
            this.viewModel.processDragData(dragEvent)
              .then(() => {
                hilog.info(Constant.HILOG_DOMAIN, LOG_TAG, 'Successfully processed drag data.');
              })
              .catch((error: BusinessError) => {
                hilog.error(Constant.HILOG_DOMAIN, LOG_TAG, 'Failed to process drag data: %{public}d %{public}s',
                  error.code, error.message);
              });
          } catch (error) {
            const err = error as BusinessError;
            hilog.error(Constant.HILOG_DOMAIN, LOG_TAG,
              'Failed to process drag event: %{public}d %{public}s', err.code,err.message);
          }
        }
      })
    ```
  2. Process the data.
    Process the dropped data asynchronously. If HTML data exists, it is processed first. If no HTML data exists, multiple data types such as text, images, files, hyperlinks, and videos are supported. Different data types are processed in different ways.
    ```
    public async processDragData(dragEvent: DragEvent): Promise<void> {
      try {
        const unifiedData = dragEvent.getData();
        const records: unifiedDataChannel.UnifiedRecord[] = unifiedData.getRecords();
    
        // ...
        let processedCount = 0;
        const totalCount = records.length;
          
        // Check if there is any HTML type data.
        const hasHtmlData = records.some(record => 
          record.getType() === uniformTypeDescriptor.UniformDataType.HTML
        );
        // ...
    
        for (const record of records) {
          const recordType = record.getType();
            
          try {
            if (hasHtmlData) {
              // If there is HTML data, only process HTML type.
              if (recordType === uniformTypeDescriptor.UniformDataType.HTML) {
                hilog.info(Constant.HILOG_DOMAIN, LOG_TAG, 'Processing HTML type drag data (has HTML data)');
                await this.processHtmlDrag(record as unifiedDataChannel.HTML);
                processedCount++;
              } else {
                // For other types, just log and do not process.
                hilog.info(Constant.HILOG_DOMAIN, LOG_TAG,
                  `Skipping non-HTML drag data type when HTML exists: ${recordType}`);
              }
            } else {
              // If no HTML data, process all types as before.
              hilog.info(Constant.HILOG_DOMAIN, LOG_TAG, `Processing non-HTML drag data type: ${recordType}`);
                
              if (recordType === uniformTypeDescriptor.UniformDataType.TEXT ||
                recordType === uniformTypeDescriptor.UniformDataType.PLAIN_TEXT) {
                // Process text drag.
                await this.processTextDrag(record as unifiedDataChannel.PlainText);
                processedCount++;
              } else if (recordType === uniformTypeDescriptor.UniformDataType.IMAGE) {
                // Process image drag.
                await this.processImageDrag(record as unifiedDataChannel.Image);
                processedCount++;
              } else if (recordType === uniformTypeDescriptor.UniformDataType.FILE) {
                // Process file drag.
                await this.processFileDrag(record as unifiedDataChannel.File);
                processedCount++;
              } else if (recordType === uniformTypeDescriptor.UniformDataType.HYPERLINK) {
                let hyperLinkUds =
                  record.getEntry(uniformTypeDescriptor.UniformDataType.HYPERLINK) as uniformDataStruct.Hyperlink;
                if (hyperLinkUds) {
                  let url = hyperLinkUds.url;
                  let text = hyperLinkUds.description ?? url;
                  hilog.info(Constant.HILOG_DOMAIN, LOG_TAG, `Received hyperlink drag: url=${url}, text=${text}`);
                  await this.processHyperlinkDrag(url, text);
                  processedCount++;
                }
              } else if (recordType === uniformTypeDescriptor.UniformDataType.VIDEO) {
                const fileUriUds =
                  record.getEntry(uniformTypeDescriptor.UniformDataType.FILE_URI) as uniformDataStruct.FileUri;
                if (fileUriUds) {
                  let uri = fileUriUds.oriUri;
                  hilog.info(Constant.HILOG_DOMAIN, LOG_TAG, `Received video drag: uri=${uri}`);
                  await this.processVideoDrag(uri);
                  processedCount++;
                }
              } else {
                hilog.warn(Constant.HILOG_DOMAIN, LOG_TAG, `Unsupported drag data type: ${recordType}`);
              }
            }
          } catch (recordError) {
            // ...
          }
        }
        // ...
      } catch (error) {
        // ...
      }
    }
    ```
    The following uses the image as an example to describe the data processing: Upload the local image URI to the server through **uploadFileToServer()** and transfer the file information to the frontend editor through [runJavaScript()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#runjavascript).
    ```
    private async processImageDrag(imageRecord: unifiedDataChannel.Image): Promise<void> {
      const imageUri = imageRecord.imageUri;
      // ...
      try {
        // Generate unique file name.
        const fileName = `drag-image-${Date.now()}.jpg`;
        const mimeType = 'image/jpeg';
          
        // Upload image to server using URI.
        const serverFilePath = await this.fileUploadUtil.uploadFileToServer(imageUri, fileName, mimeType);
        hilog.info(Constant.HILOG_DOMAIN, LOG_TAG, `Image uploaded to server: ${serverFilePath}`);
          
        // Send the image URL to the web editor.
        const fileInfo: FileInfo = {
          uri: serverFilePath,
          mimeType: mimeType,
          fileName: fileName,
          title: fileName
        };
        await this.controller.runJavaScript(`receiveFileToEditor(${JSON.stringify(fileInfo)})`);
      } catch (error) {
        // ...
      }
    }
    ```
2. Drag data out of the web page.
  The following table lists the data formats supported by ArkWeb. You can set data in these formats based on the HTML5 standard to drag content to other apps.
  | Data Format | Description |
  | --- | --- |
  | text/plain | Text |
  | text/uri-list | Link |
  | text/html | HTML |
  | Files | File |
  Phones do not support dragging content out of the web page.

#### Cross-Device Clipboard

**How to implement**

Obtain the clipboard permission, display the context menu through [onContextMenuShow()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#oncontextmenushow9), and check whether the clipboard has data through [hasDataSync()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pasteboard#hasdatasync11). After a user taps or clicks **Paste**, [paste()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-webcontextmenuresult#paste9) is called, and the system automatically inserts the content from the clipboard to the **WebView**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/1jhFAY_3Q0aMA4elkdpz-w/en-us_image_0000002823964413.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=55D058F21DF9C49E0ECEE6EB9AE896AA8E7A00DBC6B4DE558BCC219FDD7D11BA)

**How to develop**

1. Copy data.
  The system natively supports common copy and paste shortcut keys, so no additional adaptation is required. However, on PCs, the web component's left-click and long-press interactions need to be adapted to trigger pop-ups.
2. Paste the data.
  1. Obtain the authorization. Use checkAccessTokenSync() to check whether the clipboard permission is granted.
    ```
    // Use synchronous method to get application bundle info.
    const bundleInfo: bundleManager.BundleInfo =
      bundleManager.getBundleInfoForSelfSync(bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_APPLICATION);
    const appInfo: bundleManager.ApplicationInfo = bundleInfo.appInfo;
    tokenId = appInfo.accessTokenId;
    
    // Use synchronous method to check permission.
    const permissionStatus = atManager.checkAccessTokenSync(tokenId, 'ohos.permission.READ_PASTEBOARD');
    hasPermission = permissionStatus === abilityAccessCtrl.GrantStatus.PERMISSION_GRANTED;
    ```
    Call [requestPermissionsFromUser()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#requestpermissionsfromuser9) to obtain the authorization.
    ```
    const requestResult =
      await atManager.requestPermissionsFromUser(context, ['ohos.permission.READ_PASTEBOARD']);
    ```
  2. Obtain the context menu.
    Create [Menu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menu), which is displayed in a vertical list. The [MenuItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitem) child component is displayed vertically.
    ```
    @Builder
    MenuBuilder() {
      Menu() {
        MenuItem({
          symbolStartIcon: new SymbolGlyphModifier($r('sys.symbol.plus_square_on_square')),
          content: $r('app.string.copy'),
          labelInfo: $r('app.string.copy_info')
        })
        // ...
          .onClick(() => {
            this.result?.copy();
            this.showMenu = false;
          })
        MenuItem({
          symbolStartIcon: new SymbolGlyphModifier($r('sys.symbol.plus_square_dashed_on_square')),
          content: $r('app.string.paste'),
          labelInfo: $r('app.string.paste_info')
        })
        // ...
          .onClick(() => {
            this.result?.paste();
            this.showMenu = false;
          })
        MenuItem({
          symbolStartIcon: new SymbolGlyphModifier($r('sys.symbol.checkmark_square_on_square')),
          content: $r('app.string.select_all'),
          labelInfo: $r('app.string.select_all_info')
        })
        // ...
          .onClick(() => {
            this.result?.selectAll();
            this.showMenu = false;
          })
      }
      // ...
    }
    ```
    Bind the [onContextMenuShow()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#oncontextmenushow9) callback to the web component. The **param** parameter is of the [WebContextMenuParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-webcontextmenuparam) type and contains the HTML element information and location information corresponding to the click position. The **result** parameter is of the [WebContextMenuResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-webcontextmenuresult) type and provides common menu capabilities. If **false** is returned, the custom menu is invalid. In this case, you can display a custom context menu by binding it through **bindPopup()**.
    ```
    Web({
      src: `${this.viewModel.SERVER_URL}/edit.html?docId=${encodeURIComponent(this.getSafeDocIdForUrl())}`,
      controller: this.viewModel.controller
    })
    // ...
      .onContextMenuShow((event) => {
        if (this.deviceType === 'phone') {
          return false;
        }
        this.result = event.result;
        const flags = event.param.getEditStateFlags();
        this.canCopy = (flags & ContextMenuEditStateFlags.CAN_COPY) !== 0;
        this.canPaste = false;
        try {
          let hasData = pasteboard.getSystemPasteboard().hasDataSync();
          this.canPaste = (flags & ContextMenuEditStateFlags.CAN_PASTE) !== 0 && hasData;
        } catch (error) {
          const err = error as BusinessError;
          hilog.error(Constant.HILOG_DOMAIN, LOG_TAG, `Failed to check clipboard data: ${err.code} ${err.message}`);
        }
        this.showMenu = true;
        this.offsetX = Math.max(this.getUIContext().px2vp(event?.param.x() ?? 0) - 0, 0);
        this.offsetY = Math.max(this.getUIContext().px2vp(event?.param.y() ?? 0) - 0, 0);
        return true;
      })
      .bindPopup(this.showMenu,
        {
          builder: this.MenuBuilder(),
          enableArrow: false,
          placement: Placement.LeftTop,
          offset: { x: this.offsetX, y: this.offsetY },
          mask: false,
          onStateChange: async (e) => {
            let result = false;
            if (e.isVisible) {
              result = await PermissionUtil.checkAndRequestPasteboardPermission(this.context);
            }
            if (!result || !e.isVisible) {
              this.showMenu = false;
              try {
                this.result?.closeContextMenu();
              } catch (error) {
                const err = error as BusinessError;
                hilog.error(Constant.HILOG_DOMAIN, LOG_TAG,
                  `Failed to close context menu: ${err.code} ${err.message}`);
              }
            }
          }
        })
    ```

#### Tap to Transfer for Inserting Files or Images

**How to implement**

Register the [on('dataReceive')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#ondatareceive) listener when the editing page is loaded. The **MEDIA** and **FILE** types can be specified. After the PC sends a file through Tap to Transfer, the callback is triggered and [receive()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#receive) is called to receive data. Parse [getRecords()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-system-share#getrecords) to obtain the file URI, upload the file to the server, and insert the file into the editor through [runJavaScript()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#runjavascript).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/RKO5zzChSB6NGfk5pnm4Nw/en-us_image_0000002795564364.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=66B688BE983FAA9326CD2060F816C922A761E53526FE8BA7F551FE3FBCE42E1D)

**How to develop**

1. Use canIUse() to check whether the API can be used.
  ```
  if (!canIUse('SystemCapability.Collaboration.HarmonyShare')) {
    hilog.error(Constant.HILOG_DOMAIN, LOG_TAG, 'Device does not support HarmonyShare functionality');
    return;
  }
  ```
2. Register the on('dataReceive') event to enable the app sandbox to receive files. This method requires inputting the window ID of the current app and the capabilities property. The capabilities property indicates the standard data type of files that the current app supports receiving, as well as the maximum receiving quantity, and cannot be an empty array.
  ```
  // Use correct dataReceive event listening, implemented according to example structure.
  harmonyShare.on('dataReceive', {
    windowId: mainWindowID,
    capabilities: [
      {
        'utd': uniformTypeDescriptor.UniformDataType.MEDIA,
        'maxSupportedCount': 5
      },
      {
        'utd': uniformTypeDescriptor.UniformDataType.FILE,
        'maxSupportedCount': 5
      }
    ]
  }, (receiveTarget: harmonyShare.ReceivableTarget) => {
    hilog.info(Constant.HILOG_DOMAIN, LOG_TAG,
      `Received dataReceive event, receiveTarget: ${JSON.stringify(receiveTarget)}`);
            
    if (!this.context) {
      return;
    }
            
    receiveTarget.receive(fileUri.getUriFromPath(this.context.filesDir), {
      onDataReceived: (shareData: systemShare.SharedData) => {
        hilog.info(Constant.HILOG_DOMAIN, LOG_TAG,
          `Received shared data, shareData: ${JSON.stringify(shareData)}`);
                
        let shareRecords = shareData.getRecords();
        shareRecords.forEach((record: systemShare.SharedRecord) => {
          if (!record.uri) {
            return;
          }
                  
          // Extract file name from uri (decode for correct display e.g. Chinese).
          const rawName = record.uri.split('/').pop() || 'Unknown file';
          let fileName: string;
          try {
            fileName = decodeURIComponent(rawName);
          } catch {
            fileName = rawName;
          }
                  
          // Determine MIME type based on file name extension, not relying on record.mimeType.
          let mimeType = 'application/octet-stream'; // Default MIME type.
          const ext = fileName.split('.').pop()?.toLowerCase() || '';
                  
          const mimeTypes = Constant.KNOCK_MIME_TYPES;
                  
          // Get corresponding MIME type from mapping table.
          if (mimeTypes[ext]) {
            mimeType = mimeTypes[ext];
          }
                  
          // Build fileData object suitable for web.
          const fileData: FileData = {
            data: record.uri,
            mimeType: mimeType,
            title: record.title || fileName,
            description: record.description || '',
            content: record.content,
            fileName: fileName,
            dataType: 'uri'
          };
                  
          hilog.info(Constant.HILOG_DOMAIN, LOG_TAG, `Parsed file data: ${JSON.stringify(fileData)}`);
          // Call callback function, pass file data to application layer.
          callback(fileData);
        });
      },
      onResult(resultCode: number) {
        if (resultCode === 0) {
          hilog.info(Constant.HILOG_DOMAIN, LOG_TAG, 'File received successfully');
        } else {
          hilog.error(Constant.HILOG_DOMAIN, LOG_TAG, `Failed to receive file, result code: ${resultCode}`);
        }
      }
    });
  ```
3. Upload the image in the sandbox to the web side.
  ```
  public async sendFileToWeb(fileData: FileData): Promise<void> {
    if (fileData && fileData.data) {
      try {
        // ...
        const serverFilePath = await this.fileUploadUtil.uploadFileToServer(fileData.data, fileData.fileName,
          fileData.mimeType);
        const webFileData: WebFileData = {
          uri: serverFilePath,
          mimeType: fileData.mimeType,
          fileName: fileData.fileName,
          title: fileData.title
        };
        // ...
      } catch (error) {
        // ...
      }
    }
  }
  ```

#### Switching Devices to Continue Editing

#### App Continuation

**How to implement**

The source device obtains the current **WebView** URL in [onContinue()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#oncontinue) and saves it to **wantParam.webUrl**. The system then transfers the URL to the target device. The target device checks **launchReason.CONTINUATION** in [onCreate()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate)/[onNewWant()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onnewwant), obtains the URL from **want.parameters**, and sets the URL to the static variable **continuationUrl**. When the page is loaded, the system checks the value of **continuationUrl**. If the page is an editing page, the system calls **loadUrl** to load the continuation URL.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/LCUpQBhOTLmTdLrSGoqFAw/en-us_image_0000002795404426.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=BBFF3A9CB193B63C2F0BFE3E20FB8FD3FE328561A8F479040DC7DC6976627667)

**How to develop**

1. Enable app continuation.
  If the devices for app continuation are in different HAP packages, make configuration to support cross-HAP app continuation by referring to [Supporting Cross-Device Migration Between Different Abilities in the Same App](https://developer.huawei.com/consumer/en/doc/doccenter-advanced-features/bpta-continue-cast#section1082952515).
  ```
  {
    "module": {
      // ...
      "abilities": [
        {
          // ...
          "continuable": true,
          // ...
        }
      ],
      // ...
    }
  }
  ```
2. Implement the onContinue() API in the source UIAbility. The migration data (web page address) needs to be saved to want.param.
  If the data to be continued is larger than 100 KB or a file needs to be continued, [migrate data using distributedDataObject](https://developer.huawei.com/consumer/en/doc/doccenter-advanced-features/bpta-continue-data#section1842122135815).
  ```
  onContinue(wantParam: Record<string, Object>): AbilityConstant.OnContinueResult |
  Promise<AbilityConstant.OnContinueResult> {
    // ...
      // Get current edit page ViewModel (Web controller lives there).
      const viewModel = EditViewModel.getInstance();
  
      if (viewModel) {
        const currentUrl = viewModel.controller.getUrl();
        wantParam.webUrl = currentUrl;
      } else {
        hilog.warn(Constant.HILOG_DOMAIN, LOG_TAG, 'No current EditViewModel instance available.');
      }
      // ...
    return AbilityConstant.OnContinueResult.AGREE;
  }
  ```
3. Restore data in the onCreate() and onNewWant() lifecycles.
  ```
  onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void {
    // ...
    // Check if it's launched from continuation - use launchParam.launchReason.
    if (launchParam.launchReason === AbilityConstant.LaunchReason.CONTINUATION) {
      // When restoring from continuation, get the saved Web browsing progress data.
      this.restoreWebProgress(want);
    }
    // ...
  }
  ```
  ```
  onNewWant(want: Want, launchParam: AbilityConstant.LaunchParam): void {
    // ...
    // Check if it's launched from continuation - use launchParam.launchReason.
    if (launchParam.launchReason === AbilityConstant.LaunchReason.CONTINUATION) {
      // When restoring from continuation, get the saved Web browsing progress data.
      this.restoreWebProgress(want);
    }
    // ...
  }
  ```
  ```
  restoreWebProgress(want: Want): void {
    try {
      // Get saved webUrl.
      const webUrl = want.parameters?.webUrl;
      if (webUrl && typeof webUrl === 'string') {
        // Save continuation URL to static variable, handled by page's aboutToAppear.
        IndexViewModel.getInstance().continuationUrl = webUrl;
        hilog.info(Constant.HILOG_DOMAIN, LOG_TAG, 'Saved continuation URL: %{public}s.', webUrl);
      } else {
        hilog.warn(Constant.HILOG_DOMAIN, LOG_TAG, 'No webUrl found in want parameters.');
      }
    } catch (error) {
      const err = error as BusinessError;
      hilog.error(Constant.HILOG_DOMAIN, LOG_TAG, 'Failed to restore web progress. Cause: %{public}s.', err.message);
    }
    try {
      this.context.restoreWindowStage(new LocalStorage());
    } catch (error) {
      const err = error as BusinessError;
      hilog.error(Constant.HILOG_DOMAIN, LOG_TAG,
        'Failed to restore window stage. Cause: %{public}s.', JSON.stringify(err));
    }
  }
  ```

#### Sharing and Collaboration

#### Tap to Transfer for Invitation

**How to implement**

Register the [on('knockShare')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#onknockshare-1) event during initialization. When a user triggers sharing, the current document URL and **docId** are saved. After Tap to Transfer or a gesture is triggered, the pre-saved thumbnail is preferentially used, a **SharedData** object (of the **HYPERLINK** type) is created, and [share()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#share) is called to share the link.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/PNTxyJZtQ_2jAgzbkVxWBA/en-us_image_0000002824004403.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=949A25409DFCDD15AA018EB98BA83F9831230F498C7C69987A08037E4EF0C866)

**How to develop**

1. Configure App Linking. For details about how to configure and use App Linking, please refer to Using App Linking for App-to-App Redirection.
  ```
  {
    "module": {
      // ...
      "abilities": [
        {
          // ...
          "exported": true,
          // ...
          "skills": [
            {
              "entities": [
                "entity.system.home",
                // entities must contain "entity.system.browsable"
                "entity.system.browsable"
              ],
              "actions": [
                "ohos.want.action.home",
                // Actions must contain "ohos.want.action.viewData"
                "ohos.want.action.viewData"
              ],
              "uris": [
                {
                  // The scheme must be configured as https
                  "scheme": "https",
                  // The host must be configured as the associated domain name
                  "host": "www.example.com",
                  "path": ""
                }
              ],
              // domainVerify must be set to true
              "domainVerify": true
            }
          ]
        }
      ],
      // ...
    }
  }
  ```
2. Register the on('knockShare') event to listen for the Tap to Transfer event and cancel the listening through off('knockShare').
  You are advised to register the listening in the **aboutToAppear()** and **onPageShow()** callbacks when the page is displayed. When the page is closed (including the scenario where the app is switched to the background), you are advised to call the method in **onPageHide()** to cancel the listening in a timely manner to avoid resource waste and exceptions.
  The timing of registering and canceling the listening is critical. Incorrect timing may cause the Tap to Transfer feature to fail to trigger, or to not function properly after being triggered.
  ```
  if (canIUse('SystemCapability.Collaboration.HarmonyShare')) {
    window.getLastWindow(this.context).then((windowData) => {
      try {
        this.windowId = windowData.getWindowProperties().id;
        // Listen for knock-to-share events.
        harmonyShare.on('knockShare', { windowId: this.windowId }, (target) => {
          this.handleKnockShare(target);
        });
        hilog.info(Constant.HILOG_DOMAIN, LOG_TAG, 'Knock-to-share listening started');
      } catch (err) {
        let error = err as BusinessError;
        hilog.error(Constant.HILOG_DOMAIN, LOG_TAG,
          `Failed to start knock-to-share listening: ${error.code} ${error.message}`);
      }
    }).catch((error: BusinessError) => {
      hilog.error(Constant.HILOG_DOMAIN, LOG_TAG, `Failed to get window: ${error.code} ${error.message}`);
    });
  } else {
    hilog.info(Constant.HILOG_DOMAIN, LOG_TAG, 'Device does not support HarmonyShare functionality');
  }
  ```
  ```
  if (canIUse('SystemCapability.Collaboration.HarmonyShare') && this.windowId > 0) {
    try {
      harmonyShare.off('knockShare', { windowId: this.windowId });
      hilog.info(Constant.HILOG_DOMAIN, LOG_TAG, 'Knock-to-share listening stopped');
    } catch (err) {
      let error = err as BusinessError;
        hilog.error(Constant.HILOG_DOMAIN, LOG_TAG,
          `Failed to stop knock-to-share listening: ${error.code} ${error.message}`);
    }
  }
  ```
3. Load the preview image and initiate sharing.
  Use the pre-saved preview image for sharing, and obtain the page screenshot as the preview image through the capability of delayed update of preview images. After the screenshot is taken, call [updateShareData()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#updatesharedata) to update the preview image.
  ```
  let thumbnailUri: string | undefined;
  const docIdSafe = this.docIdToShare && CommonUtil.isSafeDocIdForPath(this.docIdToShare);
  const thumbnailPath = (this.context && docIdSafe) ?
    `${this.context.tempDir}/thumbnails/${this.docIdToShare}.jpeg` : '';
  if (thumbnailPath && fileIo.accessSync(thumbnailPath)) {
    thumbnailUri = fileUri.getUriFromPath(thumbnailPath);
    hilog.info(Constant.HILOG_DOMAIN, LOG_TAG, `Using pre-saved thumbnail: ${thumbnailUri}`);
  } else if (this.context && this.uiContext) {
    // Fallback: capture component snapshot for thumbnail.
    const timestamp = new Date().getTime();
    const sandboxPath = `${this.context.tempDir}/snapshots/snapshot_${timestamp}.jpeg`;
    CommonUtil.captureComponentSnapshot(Constant.COMPONENT_ID_EDIT, this.uiContext, sandboxPath);
    thumbnailUri = fileUri.getUriFromPath(sandboxPath);
    setTimeout(() => {
      try {
        hilog.info(Constant.HILOG_DOMAIN, LOG_TAG, 'Link updateShareData thumbnailUri');
        target.updateShareData({
          thumbnailUri: thumbnailUri
        });
      } catch (error) {
        const err = error as BusinessError;
        hilog.error(Constant.HILOG_DOMAIN, LOG_TAG,
          `updateShareData thumbnailUri failed: ${err.code} ${err.message}`);
      }
    }, 3000);
    hilog.info(Constant.HILOG_DOMAIN, LOG_TAG, `Component snapshot captured: ${thumbnailUri}`);
  }
  ```
  Call the **sharableTarget.share()** method to initiate sharing and set the information of the sharing widget, including the data type (**utd**), data content (**content**), title (**title**), description (**description**), and thumbnail URI (**thumbnailUri**). The parameters are used to generate a specific widget template.
  ```
  // Create link share data.
  const shareData: systemShare.SharedData = new systemShare.SharedData({
    // Set share data type to link.
    utd: uniformTypeDescriptor.UniformDataType.HYPERLINK,
    // Share document link.
    content: this.linkToShare,
    title: 'Online Editor Document',
    thumbnailUri: thumbnailUri,
    description: Constant.SHARE_DEFAULT_DESCRIPTION
  });
  // Initiate sharing.
  target.share(shareData)
    .then(() => {
      hilog.info(Constant.HILOG_DOMAIN, LOG_TAG, 'Link shared successfully');
    })
    .catch((error: BusinessError) => {
      hilog.error(Constant.HILOG_DOMAIN, LOG_TAG,
        `Failed to share link. Error code: ${error.code}, error message: ${error.message}`);
    });
  ```
4. (If the app has been installed on the peer device) The peer device obtains the link in the onCreate() and onNewWant() lifecycles and performs redirection.
  ```
  onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void {
    // ...
    this.getShareData(want);
  }
  
  onNewWant(want: Want, launchParam: AbilityConstant.LaunchParam): void {
    // ...
    this.getShareData(want);
  }
  ```
  ```
  private getShareData(want: Want) {
    let uri = want?.uri;
    if (uri && typeof uri === 'string') {
      // Only accept continuation URLs that point to our own server and edit page.
      if (this.isSafeContinuationUrl(uri)) {
        IndexViewModel.getInstance().continuationUrl = uri;
        hilog.info(Constant.HILOG_DOMAIN, LOG_TAG, 'Saved safe continuation URL from share: %{public}s.', uri);
      } else {
        hilog.warn(Constant.HILOG_DOMAIN, LOG_TAG,
          'Rejected unsafe continuation URL from share (potential XSS or external site): %{public}s.', uri);
      }
    }
  }
  ```
5. (If the app has not been installed on the peer device) To improve user experience, configure the feature of redirecting to the app download page through direct access to AppGallery to guide users to download the app. After the configuration, when the peer device receives the App Linking link shared from the source device, if the target app is not installed on the peer device, the system redirects users to the app details page on AppGallery, where they can download and install the app in one tap.
  You also need to implement the feature of [redirecting to an app details page with the deferred link capability](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-deferredlink) to ensure that the content can be directly accessed upon the first launch after the app is installed. After the app is installed, you can use the deferred link to redirect users to the video playback page when they open the app for the first time. This process not only optimizes user experience but also helps improve the conversion rate of links.

#### Grab & Drop for Invitation

**How to implement**

Register the [on('gesturesShare')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#ongesturesshare-1) event during initialization. When a user triggers sharing, the current document URL and **docId** are saved. After the device detects the grab & drop gesture, the event is triggered, the [SharedRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-system-share#sharedrecord) object is constructed, and **SharableTarget.share()** is called to share the link.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/a8gl2T-yRUCP_9udJt446w/en-us_image_0000002795564372.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=8938A80EC5AB5B7A44FAA8AEF90F009A055178DB5DC16A50BD01445D43A0EDFC)

**How to develop**

1. Use on('gesturesShare') to listen for the event and off('gesturesShare') to cancel the listening.
  You are advised to register the listening in the **aboutToAppear()** and **onPageShow()** callbacks when the page is displayed. When the page is closed (including the scenario where the app is switched to the background), you can call the method in **onPageHide()** to cancel the listening in a timely manner to avoid resource waste and exceptions.
  The timing of registering and canceling the listening is critical. Incorrect timing may cause the Tap to Transfer feature to fail to trigger, or to not function properly after being triggered.
  ```
  if (canIUse('SystemCapability.Collaboration.HarmonyShare')) {
    window.getLastWindow(this.context).then((windowData) => {
      // ...
        harmonyShare.on('gesturesShare', { windowId: this.windowId }, (target) => {
          this.handleGestureShare(target);
        });
        // ...
    }).catch((error: BusinessError) => {
      // ...
    });
  } else {
    // ...
  
  }
  ```
  ```
  if (canIUse('SystemCapability.Collaboration.HarmonyShare')) {
    // ...
      harmonyShare.off('gesturesShare', { windowId: this.windowId });
      // ...
  }
  ```
2. Call the sharableTarget.share() method to initiate sharing and set the information of the sharing widget, including the data type (utd), data content (content), title (title), description (description), and thumbnail URI (thumbnailUri). The parameters are used to generate a specific widget template.
  ```
  private handleGestureShare(target: harmonyShare.SharableTarget): void {
    // ...
      let shareData: systemShare.SharedData = new systemShare.SharedData({
        // Set share data type to link.
        utd: uniformTypeDescriptor.UniformDataType.HYPERLINK,
        content: this.linkToShare,
        title: 'Online Editor Document',
        thumbnailUri: this.getThumbnailUri(),
        description: Constant.SHARE_DEFAULT_DESCRIPTION
      });
  
      target.share(shareData).then(() => {
        hilog.info(Constant.HILOG_DOMAIN, LOG_TAG, 'Link shared successfully.');
        if (this.shareCallback) {
          this.shareCallback('link', this.linkToShare);
        }
      }).catch((error: BusinessError) => {
        hilog.error(
          Constant.HILOG_DOMAIN,
          LOG_TAG,
          `Failed to share link. Error code: ${error.code}, Error message: ${error.message}.`
        );
      });
      // ...
  }
  ```
3. The process of starting the app and guiding the app download on the peer device is the same as that of Step 4 and Step 5 in "Tap to Transfer for Invitation".

#### Sample Code

- Collaboration for Office Editing Based on ArkWeb and Free Transfer
