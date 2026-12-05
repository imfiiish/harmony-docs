---
title: "Camera Session Management (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-session-management
fileName: camera-session-management
lang: en
section: "Guides and API references > Guides > Media > Camera Kit > Mandatory Capabilities for Camera Application Development (ArkTS)"
updated: "2026-12-02 11:47:39"
---
# Camera Session Management (ArkTS)

Before using the camera application for preview, photo capture, video recording, and metadata management, you must create a camera session.

You can implement the following functions in the session:

- Configure the camera input and output streams. This is mandatory for photo capture.

Configuring an input stream is to add a device input, which means that the user selects a camera for photo capture. Configuring an output stream is to select a data output mode. For example, to implement photo capture, the output streams must be configured as a preview stream and a photo stream. The preview stream data is displayed on the [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent) component, and the photo stream data is saved to the album through the [ImageReceiver](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagereceiver) API.

- Add configurations such as flash and focal length adjustment. For details about the supported configurations and APIs, see [@ohos.multimedia.camera (Camera Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera).
- Control session switching. The application can switch the camera mode by removing and adding output streams. For example, to switch from photo capture to video recording, the application must remove the photo output stream and add the video output stream.

After the session configuration is complete, the application must commit the configuration and start the session before using the camera functionalities.

#### How to Develop

1. Import the modules.
  ```
  import { camera } from '@kit.CameraKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Call the [createSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#createsession11) method in [cameraManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager) to create a session.
  ```
  // videoSession is used as an example.
  createSessionFn(cameraManager: camera.CameraManager): camera.VideoSession | undefined {
    let videoSession: camera.VideoSession | undefined = undefined;
    try {
      videoSession = cameraManager.createSession(camera.SceneMode.NORMAL_VIDEO) as camera.VideoSession;
    } catch (error) {
      let err = error as BusinessError;
      console.error(`Failed to create session instance. err code: ${err.code}`);
    }
    return videoSession;
  }
  ```
3. Call the [beginConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#beginconfig11) method in [VideoSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-videosession) to configure the session.
  ```
  // videoSession is used as an example.
  beginConfigFn(videoSession: camera.VideoSession): void {
    try {
      videoSession.beginConfig();
    } catch (error) {
      let err = error as BusinessError;
      console.error(`Failed to beginConfig. err code: ${err.code}`);
    }
  }
  ```
4. Configure the session. You can call [addInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#addinput11) and [addOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#addoutput11) in **VideoSession** to add the input and output streams to the session, respectively. The code snippet below uses adding the preview stream **previewOutput** and photo stream **photoOutput** as an example to implement the photo capture and preview mode.

Call the [commitConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#commitconfig11) and [start](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#start11) methods in **VideoSession** to commit the configuration and start the session.

Before calling [addOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#addoutput11) to add a camera output stream, you can call [canAddOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#canaddoutput11) to check whether the current camera output stream can be added to the session.

For details about creating a camera input stream (cameraInput), see [Device Input Management](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-device-input). For details about creating a camera preview output stream (previewOutput) and a photo output stream (photoOutput), see [Preview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-preview) and [Photo Capture](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-shooting) respectively.

```
// videoSession is used as an example.
async startSession(videoSession: camera.VideoSession, cameraInput: camera.CameraInput,
  previewOutput: camera.PreviewOutput, photoOutput: camera.PhotoOutput): Promise<void> {
  try {
    videoSession.addInput(cameraInput);
  } catch (error) {
    let err = error as BusinessError;
    console.error(`Failed to addInput. error: ${err.code}`);
  }
  let canAddPreviewOutput: boolean = false;
  try {
    canAddPreviewOutput = videoSession.canAddOutput(previewOutput);
  } catch (error) {
    let err = error as BusinessError;
    console.error(`Failed to add previewOutput. error: ${err.code}`);
  }
  if (!canAddPreviewOutput) {
    console.error(`Failed to add preview output.`);
    return;
  }
  try {
    videoSession.addOutput(previewOutput);
  } catch (error) {
    let err = error as BusinessError;
    console.error(`Failed to add previewOutput. error: ${err.code}`);
  }
  let canAddPhotoOutput: boolean = false;
  try {
    canAddPhotoOutput = videoSession.canAddOutput(photoOutput);
  } catch (error) {
    let err = error as BusinessError;
    console.error(`Failed to add photoOutput error: ${err.code}`);
  }
  if (!canAddPhotoOutput) {
    console.error(`Failed to add photo output.`);
    return;
  }
  try {
    videoSession.addOutput(photoOutput);
  } catch (error) {
    let err = error as BusinessError;
    console.error(`Failed to add photoOutput. error: ${err.code}`);
  }
  try {
    await videoSession.commitConfig();
  } catch (error) {
    let err = error as BusinessError;
    console.error(`Failed to commitConfig. error: ${err.code}`);
    return;
  }

  try {
    await videoSession.start();
  } catch (error) {
    let err = error as BusinessError;
    console.error(`Failed to start. error: ${err.code}`);
  }
}
```

1. Control the session. You can call [stop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#stop11) in **VideoSession** to stop the current session, and call [removeOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#removeoutput11) and [addOutput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-session#addoutput11) to switch to another session. The code snippet below uses removing the photo stream **photoOutput** and adding the video stream **videoOutput** as an example to complete the switching from photo capture to recording.
  ```
  async switchOutput(videoSession: camera.VideoSession,
    videoOutput: camera.VideoOutput, photoOutput: camera.PhotoOutput): Promise<void> {
    try {
      await videoSession.stop();
    } catch (error) {
      let err = error as BusinessError;
      console.error(`Failed to stop. error: ${err.code}`);
    }
  
    try {
      videoSession.beginConfig();
    } catch (error) {
      let err = error as BusinessError;
      console.error(`Failed to beginConfig. error: ${err.code}`);
    }
    // Remove the photo output stream from the session.
    try {
      videoSession.removeOutput(photoOutput);
    } catch (error) {
      let err = error as BusinessError;
      console.error(`Failed to remove photoOutput. error: ${err.code}`);
    }
    let canAddVideoOutput: boolean = false;
    try {
      canAddVideoOutput = videoSession.canAddOutput(videoOutput);
    } catch (error) {
      let err = error as BusinessError;
      console.error(`Failed to add videoOutput error: ${err.code}`);
    }
    // Add the video output stream to the session.
    try {
      if (!canAddVideoOutput) {
        return;
      }
      videoSession.addOutput(videoOutput);
    } catch (error) {
      let err = error as BusinessError;
      console.error(`Failed to add videoOutput. error: ${err.code}`);
    }
    try {
      await videoSession.commitConfig();
    } catch (error) {
      let err = error as BusinessError;
      console.error(`Failed to commitConfig. error: ${err.code}`);
    }
  
    try {
      await videoSession.start();
    } catch (error) {
      let err = error as BusinessError;
      console.error(`Failed to start. error: ${err.code}`);
    }
  }
  ```
