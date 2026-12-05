---
title: "Optimizing Deferred Photo Delivery"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-camera-shot2see
fileName: bpta-camera-shot2see
lang: en
section: "Best practices > Feature development > Media > Camera"
updated: "2026-11-23 13:48:57"
---
# Optimizing Deferred Photo Delivery

#### Overview

The photographing performance depends on the algorithm processing speed, and the processing effect depends on the algorithm complexity. The higher the algorithm complexity, the longer the processing time. Currently, there are two photographing modes: [Deferred Photo Delivery](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-deferred-capture) and [Photo Capture](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-shooting).

- Deferred photo delivery is one of the core capabilities of the system camera. The camera first outputs low-quality images as thumbnails to improve photo-taking response speed, while synchronously processing and generating high-quality images in the background to ensure the final image quality meets the standard of the system camera. This approach not only ensures the full operation of image processing algorithms but also does not affect photo-taking speed, thereby achieving excellent camera performance and enhancing user experience.

- One-shot photo capture refers to a photography method where multiple underlying algorithms perform multi-frame integration and processing during a single shot, ultimately returning a high-quality image while also leading to a prolonged Shot2See time. (Shot2See is an event that denotes the display of the thumbnail for a captured image.)

The output quality is consistent in both camera photographing modes, while one-shot photo capture performs better when dealing with low-quality image scenarios. If you do not need to obtain a full-quality image and do not consider the **Shot2See** time, you are advised to use one-time photo capture. Otherwise, you are advised to use deferred photo delivery. The following demonstrates that the **Shot2See** time of deferred photo delivery is shorter than that of one-time photo capture.

**Figure 1****Deferred photo delivery process** 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/3GlIl_xFR4CD789_n9XAJg/en-us_image_0000002795404018.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B0F605387CE19F2BC2C4E259F855620C9CE9FD88128AC4DFF8DFCB0B2116923)

#### Effect

**Figure 2****Camera photographing**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/ZF2ZMgw_R3OdE5b927jzig/en-us_image_0000002795563962.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=4AB44E6F931E0C93A9B4F722F83B705D0083BFD38FC18255AECE858D8947EB0C)

**Figure 3****Deferred photo delivery**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/Xg_SHUTYQs6AQrgzMFgfXQ/en-us_image_0000002824003999.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF83A57B4D1ED3C83C6044C3B2EDF3890E503679071C018DFEDBB95C64BA48F0)

The preceding figures show that the duration from the time when the user touches the photographing button to the time when the thumbnail is displayed in deferred photo delivery is shorter than that in one-time photo capture.

#### Performance Comparison and Analysis

Static verification: In a camera application, when one-time photo capture is used, only one image is returned during photographing. If the image is used as the thumbnail, the **Shot2See** time is longer.

Dynamic verification: Capture traces using the Profiler tool in DevEco Studio. Once the traces are obtained, locate the corresponding trace markers using **PhotoOutputNapi::Capture** and **OnBufferAvailable**, then calculate the duration. The results show one-time photo capture takes 1900 ms, while deferred photo delivery takes 672.7 ms.

**Figure 4****Duration of one-time photo capture**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/gnUf7z-PRvKwjYZVqiEt3g/en-us_image_0000002795404020.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=5EB115D9733CAD5A890C8536200A9CA5C43486B4F4264FF3E9C023DA6E10E0A9)

**Figure 5****Duration of deferred photo delivery** 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/HhSOwoxIShCcA53HAFl3Hw/en-us_image_0000002795563964.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=19C7AFC4054FAFB901FCE47B67EB3A2D469730C71ECE7EB7B21CEA53E15C5500)

**Performance comparison and analysis**

| **Photographing Mode** | **Duration (For Reference Only)** |
| --- | --- |
| Camera photographing | 1900ms |
| Deferred photo delivery | 672.7ms |

To shorten the **Shot2See** time, use deferred photo delivery developed from the camera framework to accelerate photo generation in phase 1.

#### Example Scenarios

By taking the camera **Shot2See** (automatically jumping to the photo editing screen after photographing) in the application as an example, the following compares the performance and power consumption of one-time photo capture and deferred photo delivery to show their performance difference.

**Photo capture**

Camera photographing uses the [on(type: 'photoAvailable', callback: AsyncCallback<Photo>): void](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-photooutput#onphotoavailable11) API to register a listener for high-quality images. By default, deferred photo delivery is disabled. The specific procedures are as follows:

1. Write the camera media data to the [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent) to display the image effect. The code is as follows:

```
XComponent({
  type: XComponentType.SURFACE,
  controller: this.mXComponentController,
  imageAIOptions: this.options
})
  .onLoad(async () => {
    Logger.info(TAG, 'onLoad is called');
    this.surfaceId = this.mXComponentController.getXComponentSurfaceId();
    GlobalContext.get().setObject('cameraDeviceIndex', this.defaultCameraDeviceIndex);
    GlobalContext.get().setObject('xComponentSurfaceId', this.surfaceId);
    Logger.info(TAG, `onLoad surfaceId: ${this.surfaceId}`);
    await CameraService.initCamera(this.surfaceId, this.defaultCameraDeviceIndex);
  })
  .border({
    width: {
      top: Constants.X_COMPONENT_BORDER_WIDTH,
      bottom: Constants.X_COMPONENT_BORDER_WIDTH
    },
    color: Color.Black
  })
  .width('100%')
  .height(523)
  .margin({ top: 75, bottom: 72 })
```

2. Initialize the lifecycle of a camera using the **initCamera()** function.

(1) [getCameraManager()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-f#cameragetcameramanager): obtains the camera manager class.

(2) [getSupportedCameras()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#getsupportedcameras) and [getSupportedOutputCapability()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#getsupportedoutputcapability11): obtain the supported camera devices and device capability sets.

(3) [createPreviewOutput()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#createpreviewoutput12) and [createPhotoOutput()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#createphotooutput11): create the preview output and photo output objects.

(4) Use **open()** of **CameraInput** to enable the camera input.

(5) Call **onCameraStatusChange()** to create a register callback for **CameraManager**.

(6) Call **sessionFlowFn()** to create and start a session. The code is as follows:

```
/**
 * Initialize Camera Functions
 * @param surfaceId - Surface ID
 * @param cameraDeviceIndex - Camera Device Index
 * @returns No return value
 */
async initCamera(surfaceId: string, cameraDeviceIndex: number): Promise<void> {
  Logger.debug(TAG, `initCamera cameraDeviceIndex: ${cameraDeviceIndex}`);
  this.photoMode = AppStorage.get('photoMode');
  if (!this.photoMode) {
    return;
  }
  try {
    await this.releaseCamera();
    // Get Camera Manager Instance
    this.cameraManager = this.getCameraManagerFn();
    if (this.cameraManager === undefined) {
      Logger.error(TAG, 'cameraManager is undefined');
      return;
    }
    // Gets the camera device object that supports the specified
    this.cameras = this.getSupportedCamerasFn(this.cameraManager);
    if (this.cameras.length < 1 || this.cameras.length < cameraDeviceIndex + 1) {
      return;
    }
    this.curCameraDevice = this.cameras[cameraDeviceIndex];
    let isSupported = this.isSupportedSceneMode(this.cameraManager, this.curCameraDevice);
    if (!isSupported) {
      Logger.error(TAG, 'The current scene mode is not supported.');
      return;
    }
    let cameraOutputCapability =
      this.cameraManager.getSupportedOutputCapability(this.curCameraDevice, this.curSceneMode);
    let previewProfile = this.getPreviewProfile(cameraOutputCapability);
    if (previewProfile === undefined) {
      Logger.error(TAG, 'The resolution of the current preview stream is not supported.');
      return;
    }
    this.previewProfileObj = previewProfile;
    // Creates the previewOutput output object
    this.previewOutput = this.createPreviewOutputFn(this.cameraManager, this.previewProfileObj, surfaceId);
    if (this.previewOutput === undefined) {
      Logger.error(TAG, 'Failed to create the preview stream.');
      return;
    }
    // Listening for preview events
    this.previewOutputCallBack(this.previewOutput);
    let photoProfile = this.getPhotoProfile(cameraOutputCapability);
    if (photoProfile === undefined) {
      Logger.error(TAG, 'The resolution of the current photo stream is not supported.');
      return;
    }
    this.photoProfileObj = photoProfile;
    // Creates a photoOutPut output object
    this.photoOutput = this.createPhotoOutputFn(this.cameraManager, this.photoProfileObj);
    if (this.photoOutput === undefined) {
      Logger.error(TAG, 'Failed to create the photo stream.');
      return;
    }
    // Creates a cameraInput output object
    this.cameraInput = this.createCameraInputFn(this.cameraManager, this.curCameraDevice);
    if (this.cameraInput === undefined) {
      Logger.error(TAG, 'Failed to create the camera input.');
      return;
    }
    // Turn on the camera
    let isOpenSuccess = await this.cameraInputOpenFn(this.cameraInput);
    if (!isOpenSuccess) {
      Logger.error(TAG, 'Failed to open the camera.');
      return;
    }
    // Camera status callback
    this.onCameraStatusChange(this.cameraManager);
    // Listens to CameraInput error events
    this.onCameraInputChange(this.cameraInput, this.curCameraDevice);
    // Session Process
    await this.sessionFlowFn(this.cameraManager, this.cameraInput, this.previewOutput, this.photoOutput);
  } catch (error) {
    let err = error as BusinessError;
    Logger.error(TAG, `initCamera fail: ${JSON.stringify(err)}`);
  }
}
```

3. Determine the photo output stream. Create a photo output stream using the **cameraManager.createPhotoOutput()** method. The parameter is the **photoProfiles** property of the [CameraOutputCapability](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-i#cameraoutputcapability) class.

```
/**
 * Creates a photoOutPut output object
 */
createPhotoOutputFn(cameraManager: camera.CameraManager,
  photoProfileObj: camera.Profile): camera.PhotoOutput | undefined {
  let photoOutput: camera.PhotoOutput;
  try {
    photoOutput = cameraManager.createPhotoOutput(photoProfileObj);
    Logger.info(TAG, `createPhotoOutputFn success: ${photoOutput}`);
    return photoOutput;
  } catch (error) {
    let err = error as BusinessError;
    Logger.error(TAG, `createPhotoOutputFn failed: ${JSON.stringify(err)}`);
    return undefined;
  }
}
```

4. Trigger photographing. Call [capture()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-photooutput#capture) in the **PhotoOutput** class to take a photo. This method has the **setting** and **callback** parameters. You can use **setting** to set the photo quality and rotation angle. The code is as follows:

```
/**
 * Trigger a photo taking based on the specified parameters
 */
async takePicture(): Promise<void> {
  Logger.info(TAG, 'takePicture start');
  let cameraDeviceIndex = GlobalContext.get().getT<number>('cameraDeviceIndex');
  let photoSettings: camera.PhotoCaptureSetting = {
    quality: camera.QualityLevel.QUALITY_LEVEL_HIGH,
    mirror: cameraDeviceIndex ? true : false
  };
  try {
    await this.photoOutput?.capture(photoSettings);
    Logger.info(TAG, 'takePicture end');
  } catch (error) {
    let err = error as BusinessError;
    Logger.warn('testTag', `capture failed, code=${err.code}, message=${err.message}`);
  }
}
```

5. Set the **photoAvailable()** callback to obtain the **Photo** object. When the photo button is tapped, this callback is triggered. Call the **getComponent()** method to obtain **ArrayBuffer** from the image based on the component type of the image. Call the **createImageSource()** method to create an image source instance. Finally, call the **createPixelMap()** method to obtain the **PixelMap** object. Note that if the **photoAssetAvailable()** callback has been registered and the **photoAvailable()** callback is registered after the session starts, the stream will be restarted. Therefore, you are not advised to register both **photoAvailable()** and **photoAssetAvailable()**.

```
photoOutput.on('photoAvailable', (err: BusinessError, photo: camera.Photo) => {
  Logger.info(TAG, 'photoAvailable begin');
  if (err) {
    Logger.error(TAG, `photoAvailable err:${err.code}`);
    return;
  }
  let imageObj: image.Image = photo.main;
  imageObj.getComponent(image.ComponentType.JPEG, (err: BusinessError, component: image.Component) => {
    Logger.info(TAG, `getComponent start`);
    if (err) {
      Logger.error(TAG, `getComponent err:${err.code}`);
      return;
    }
    let buffer: ArrayBuffer = component.byteBuffer;
    let imageSource: image.ImageSource = image.createImageSource(buffer);
    imageSource.createPixelMap((err: BusinessError, pixelMap: image.PixelMap) => {
      if (err) {
        Logger.error(TAG, `createPixelMap err:${err.code}`);
        return;
      }
      this.handlePhotoAssetCb(pixelMap);
    });

  });
})
```

In the preceding code, the **handleImageInfo()** function is executed to globally store the PixelMap and redirect to the preview page. The code is as follows:

```
handleSavePicture = (photoAsset: photoAccessHelper.PhotoAsset | image.PixelMap): void => {
  Logger.info(TAG, 'handleSavePicture');
  this.setImageInfo(photoAsset);
  AppStorage.set<boolean>('isOpenEditPage', true);
  Logger.info(TAG, 'setImageInfo end');
}

setImageInfo(photoAsset: photoAccessHelper.PhotoAsset | image.PixelMap): void {
  Logger.info(TAG, 'setImageInfo');
  GlobalContext.get().setObject('photoAsset', photoAsset);
}
```

6. Go to the preview page, use the GlobalContext.get().getT<image.PixelMap> ('imageInfo') method to obtain the pixel map information, and use the image component to render and display the image.

**Deferred photo delivery**

After an application delivers a photographing task, the system reports images of different quality in multiple phases. In the first phase, the system quickly reports low-quality images. The application receives a **PhotoAsset** object through the [on(type: 'photoAssetAvailable', callback: AsyncCallback<photoAccessHelper.PhotoAsset>): void](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-photooutput#onphotoassetavailable12) API. The object can be used to call the media library API to read or flush images. In the second phase, the deferred photo delivery subservice performs scheduling based on the system pressure and custom scenarios, and sends the post-processed original image to the media library to replace the low-quality image. The specific procedures are as follows:

Since step 1 to step 4 of the deferred photo delivery are the same as those of the one-time photo capture, details are not repeated here.

5. Set the callback of **photoAssetAvailable()** to obtain **photoAsset**. When the photo button is tapped, this callback is triggered. Then call the **handlePhotoAssetCb()** function to store **photoAsset** globally and redirect to the preview page.

```
photoOutput.on('photoAssetAvailable', (err: BusinessError, photoAsset: photoAccessHelper.PhotoAsset) => {
  Logger.info(TAG, 'photoAssetAvailable begin');
  if (err) {
    Logger.error(TAG, `photoAssetAvailable err:${err.code}`);
    return;
  }
  this.handlePhotoAssetCb(photoAsset);
});
```

6. Go to the preview page and use the **GlobalContext.get().getT<image.PixelMap>('imageInfo')** method to obtain the **PhotoAsset** information. Execute the **photoAccessHelper.MediaAssetManager.requestImageData()** method in the **requestImage** function to request image resource data based on different policy modes. Set the request policy to **BALANCE_MODE**. Then the subservice of deferred photo delivery uses scheduling policies based on the system pressure and custom scenarios, and send the post-processed original image to the media library to replace the low-quality image. The code is as follows:

```
photoBufferCallback: (arrayBuffer: ArrayBuffer) => void = (arrayBuffer: ArrayBuffer) => {
  Logger.info(TAG, 'photoBufferCallback is called');
  let imageSource = image.createImageSource(arrayBuffer);
  imageSource.createPixelMap((err: BusinessError, data: image.PixelMap) => {
    if (err) {
      Logger.info(TAG, `createPixelMap err:${err.code}`);
      return;
    }
    Logger.info(TAG, 'createPixelMap is called');
    this.curPixelMap = data;
  });
};

requestImage(requestImageParams: RequestImageParams): void {
  class MediaDataHandler implements photoAccessHelper.MediaAssetDataHandler<ArrayBuffer> {
    onDataPrepared(data: ArrayBuffer, map: Map<string, string>): void {
      Logger.info(TAG, 'onDataPrepared map' + JSON.stringify(map));
      requestImageParams.callback(data);
      Logger.info(TAG, 'onDataPrepared end');
    }
  };
  let requestOptions: photoAccessHelper.RequestOptions = {
    deliveryMode: photoAccessHelper.DeliveryMode.BALANCE_MODE,
  };
  const handler = new MediaDataHandler();
  photoAccessHelper.MediaAssetManager.requestImageData(requestImageParams.context, requestImageParams.photoAsset,
    requestOptions, handler)
    .then(() => {
      Logger.info(TAG, 'requestImageData success');
    })
    .catch((err: BusinessError) => {
      Logger.error(TAG, `requestImageData failed, code=${err.code}, message=${err.message}`)
    })
}

aboutToAppear() {
  Logger.info(TAG, 'aboutToAppear begin');
  if (this.photoMode === Constants.SUBSECTION_MODE) {
    let curPhotoAsset = GlobalContext.get().getT<photoAccessHelper.PhotoAsset>('photoAsset');
    this.photoUri = curPhotoAsset.uri;
    let requestImageParams: RequestImageParams = {
      context: this.getUIContext().getHostContext(),
      photoAsset: curPhotoAsset,
      callback: this.photoBufferCallback
    };
    this.requestImage(requestImageParams);
    Logger.info(TAG, `aboutToAppear photoUri: ${this.photoUri}`);
  } else if (this.photoMode === Constants.SINGLE_STAGE_MODE) {
    this.curPixelMap = GlobalContext.get().getT<image.PixelMap>('photoAsset');
  }
}
```

7. Use the **Image** component to render and display the **PixelMap** object obtained in step 6.

#### Summary

The deferred photo delivery shortens the **Shot2See** time while ensuring that low-quality photos are acceptable. In addition, the post-processed photos are of the same quality as the system camera.

#### Sample Code

- Implementing Deferred Photo Delivery
