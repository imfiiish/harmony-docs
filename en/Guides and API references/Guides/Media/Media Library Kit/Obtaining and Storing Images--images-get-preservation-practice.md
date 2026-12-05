---
title: "Obtaining and Storing Images"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/images-get-preservation-practice
fileName: images-get-preservation-practice
lang: en
section: "Guides and API references > Guides > Media > Media Library Kit"
updated: "2026-12-02 11:47:29"
---
# Obtaining and Storing Images

#### Overview

Applications often need to obtain images for editing, sharing, and other purposes. They may also need to read image information and save images locally. This document introduces several common methods provided by HarmonyOS for these operations.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/Os7IQK3eSoOywWlhS_ilpA/en-us_image_0000002828669931.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130451Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D495329EE269FC42603C0CDFC806711561CB3AA5E868CD145FB96F1AC2DCC8E)

#### Obtaining Images

In HarmonyOS, there are two main ways to obtain images from smart devices:

- Selecting images from Gallery
- Capturing images using the camera

The following sections provide detailed introductions to these scenarios.

#### Selecting Images from Gallery

In HarmonyOS, you can use the **PhotoPickerComponent** or **PhotoViewPicker** to obtain images from Gallery. The **PhotoPickerComponent** allows direct access within the application to images or videos in Gallery without additional permissions, whereas **PhotoViewPicker** launches Gallery to select images or videos.

**How to implement**

**PhotoPickerComponent** is an ArkUI component that can be embedded in an application page to display images or videos available in Gallery. No additional permission is required. Users can select desired images or videos directly within the component. **PhotoViewPicker** launches Gallery for users to select images or videos. The selected images or videos are then passed back to the application in the form of URIs.

If you are comfortable with displaying Gallery directly within the application, **PhotoPickerComponent** is recommended. If you prefer not to have Gallery occupy space within the application page, **PhotoViewPicker** is recommended.

**How to develop**

For details about how to obtain images based on the **PhotoPicker** component, see [Accessing Images/Videos Using PhotoPickerComponent](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/component-guidelines-photoviewpicker). For details about how to use the **PhotoViewPicker** component to start the system gallery to obtain images, see [Selecting Media Assets Using Picker](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-photoviewpicker).

#### Capturing Images Using the Camera

In addition to obtaining images from Gallery, applications can capture images using the camera. HarmonyOS provides two options: system camera and custom camera. Applications can either launch the system camera or implement a custom camera to capture photos.

**How to implement**

CameraPicker is a system-provided camera selector that launches the system camera to provide photo or video capture functionality. The result is returned to the application in the form of a URI. The system also provides a complete set of camera service APIs (including ArkTS APIs and C APIs) for you to develop custom camera features. For details, see [Camera Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-kit).

**How to develop**

Example code for using CameraPicker:

```
try {
  let pickerProfile: cameraPicker.PickerProfile =
    { cameraPosition: camera.CameraPosition.CAMERA_POSITION_BACK };
  let pickerResult: cameraPicker.PickerResult = await cameraPicker.pick(this.getUIContext().getHostContext(),
    [cameraPicker.PickerMediaType.PHOTO], pickerProfile);
  this.imageUri = pickerResult.resultUri ? pickerResult.resultUri : this.imageUri;
  hilog.info(0x0000, TAG, 'cameraPicker.pick succeed, uri: ' + JSON.stringify(pickerResult));
} catch (error) {
  let err = error as BusinessError;
  hilog.error(0x0000, TAG, `cameraPicker.pick failed, error: ${err.code}, ${err.message}`);
}
```

#### Reading Image Information

**How to implement**

HarmonyOS provides the **ImageSource** class to obtain image-related information. This class can read basic information such as image size and pixel format, as well as EXIF information like exposure time and aperture value.

**How to develop**

Create an **ImageSource** instance based on the obtained image URI, and then call related APIs to read the image information.

Read basic information.

```
this.imageSource = image.createImageSource(this.path);
this.imageSource.getImageInfo((error: BusinessError, imageInfo: image.ImageInfo) => {
  if (error) {
    hilog.error(0x0000, TAG, `getImageInfo failed, error: ${error.code}, ${error.message}`);
  } else {
    hilog.info(0x0000, TAG, 'getImageInfo succeed, info: ' + JSON.stringify(imageInfo));
  }
});
```

Read EXIF information.

```
let key = [image.PropertyKey.IMAGE_WIDTH, image.PropertyKey.IMAGE_LENGTH, image.PropertyKey.F_NUMBER];
this.imageSource.getImageProperties(key).then((data) => {
  hilog.info(0x0000, TAG, 'getImageProperties succeed, data: ' + JSON.stringify(data));
}).catch((error: BusinessError) => {
  hilog.error(0x0000, TAG, 'getImageProperties failed, error: ' + JSON.stringify(error));
});
```

#### Saving Images

You can save the edited PixelMap images locally, either to a file directory or to Gallery.

#### Saving Images to a File Directory

**How to implement**

**ImagePacker** is a class provided by HarmonyOS for image compression and packaging. After creating an **ImagePacker** instance, you can call the **packToFile** method to encode and pack the PixelMap object into a file. The save path can be a file directory for which you have the write permission. For details, see [Using ImagePacker to Encode Images](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-encoding).

#### Saving Images to Gallery

**How to implement**

To save a PixelMap object to the system gallery, you can first save the PixelMap object to a file directory to obtain its URI. Then, use the security component or an authorization popup box to save it to the system gallery. For details, see [Saving Media Assets](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-savebutton).

#### Sample Code

- Obtaining and Saving an Image
