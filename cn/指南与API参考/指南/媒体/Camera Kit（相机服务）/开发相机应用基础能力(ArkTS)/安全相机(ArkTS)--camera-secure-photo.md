---
title: "安全相机(ArkTS)"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-secure-photo
fileName: camera-secure-photo
lang: cn
section: "指南与API参考 > 指南 > 媒体 > Camera Kit（相机服务） > 开发相机应用基础能力(ArkTS)"
updated: "2026-11-30 07:06:07"
---
# 安全相机(ArkTS)

安全相机主要为银行等有活体检测等安全诉求的应用提供，安全相机的使用需要加密算法框架及可信应用服务。

应用具体使用步骤如下：

- 通过Camera Kit打开安全摄像头，成功打开安全摄像头后，Camera Kit会返回给应用一个安全摄像头序列号。
- 通过Device Security Kit来创建证明密钥（安全摄像头序列号会作为入参）、初始化证明会话。Device Security Kit初始化证明会话完成后会返回给应用匿名证书链。
- 通过Camera Kit配置安全相机输入输出流，重点是配置安全数据流，注册安全数据流每帧安全图像回调监听。
- 解析安全数据流每帧安全图像，在服务器侧完成安全图像的签名验证。

当前文档主要说明通过Camera Kit完成的步骤，证明会话相关步骤需通过Device Security Kit完成，具体可参考[可信应用服务-安全摄像头](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/devicesecurity-taas-securecamera)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/pf5FZOUUQcGQNZI1U2wsdw/zh-cn_image_0000002797992348.png?HW-CC-KV=V1&HW-CC-Date=20261205T121201Z&HW-CC-Expire=31536000000&HW-CC-Sign=977A07FFDDA8402DE356657DCAD9F87F73C155AD1B820AE965C3C39A0AAB2707)

#### 开发步骤

详细的API说明请参考[Camera API参考](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-camera)。

1. 导入依赖，需要导入相机框架相关领域依赖。
  ```
  import { camera } from '@kit.CameraKit';
  import { image } from '@kit.ImageKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. 选择支持安全相机的设备。
  通过[CameraManager](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-cameramanager)中的[getSupportedSceneModes](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-cameramanager#getsupportedscenemodes11)方法，可以获取当前设备支持的所有模式，如果当前设备支持安全相机模式，即可使用该设备做后续安全相机操作。
  当前安全相机仅支持手机前置镜头。
  ```
  isSecureCamera(cameraManager: camera.CameraManager, cameraDevice: camera.CameraDevice): boolean {
    let sceneModes: camera.SceneMode[] = cameraManager.getSupportedSceneModes(cameraDevice);
    const secureMode = sceneModes.find(mode => mode === camera.SceneMode.SECURE_PHOTO);
    if (secureMode) {
      console.info(`current device support secure camera!`);
      return true;
    } else {
      console.info(`current device not support secure camera!`);
      return false;
    }
  }
  
  getSecureCamera(cameraManager: camera.CameraManager): camera.CameraDevice | undefined {
    let cameraArray: camera.CameraDevice[] = cameraManager.getSupportedCameras();
    for (let index = 0; index < cameraArray.length; index++) {
      if (this.isSecureCamera(cameraManager, cameraArray[index])) {
        return cameraArray[index];
      }
    }
    return undefined;
  }
  ```
3. 查询相机设备在安全模式下支持的输出能力。
  通过[CameraManager](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-cameramanager)的[getSupportedOutputCapability](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-cameramanager#getsupportedoutputcapability11)方法，可获取设备在安全模式下支持的输出能力。
  当前安全相机仅支持输出预览流，推荐预览流使用640 * 480分辨率。
  ```
  getSupportedOutputCapability(cameraManager: camera.CameraManager, secureCamera: camera.CameraDevice): void {
    let outputCap: camera.CameraOutputCapability =
      cameraManager.getSupportedOutputCapability(secureCamera, camera.SceneMode.SECURE_PHOTO);
    let previewProfilesArray: camera.Profile[] = outputCap.previewProfiles;
  }
  ```
4. 创建设备输入输出。
  安全相机需要创建两路输出流：
  - 一路是普通的预览流，用于界面显示，普通预览流的创建流程请参考[预览开发指导](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-preview)。
  - 一路是安全数据流，用于安全服务校验，安全数据流需要通过[image.createImageReceiver](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-image-f#imagecreateimagereceiver11)创建图像接收类[ImageReceiver](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-image-imagereceiver)，再通过其[getReceivingSurfaceId](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-image-imagereceiver#getreceivingsurfaceid9)方法获取surfaceId。
    安全数据流没有单独的数据类型，同属于预览流，输出能力与预览流保持一致，创建ImageReceiver仅支持JPEG格式。
  ```
  async createInputAndOutputs(cameraManager: camera.CameraManager,
    secureCamera: camera.CameraDevice,
    previewProfile: camera.Profile,
    previewSurfaceId: string): Promise<void> {
    // 创建输入流。
    let cameraInput: camera.CameraInput = cameraManager.createCameraInput(secureCamera);
    // 创建普通预览输出流。
    let previewOutput: camera.PreviewOutput = cameraManager.createPreviewOutput(previewProfile, previewSurfaceId);
    // 创建安全数据输出流。
    const receiver: image.ImageReceiver =
      image.createImageReceiver({ width: previewProfile.size.width, height: previewProfile.size.height },
        image.ImageFormat.JPEG, 8);
    const secureSurfaceId: string = await receiver.getReceivingSurfaceId();
    let secureOutput: camera.PreviewOutput = cameraManager.createPreviewOutput(previewProfile, secureSurfaceId);
  }
  ```
5. 打开安全设备。
  [CameraInput](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-camerainput)提供了[open(isSecureEnabled)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-camerainput#open12)方法用于打开安全相机并返回安全摄像头序列号，该序列号是安全模块创建证明会话的必需参数。
  仅当isSecureEnabled为true时，才会打开安全相机，并有安全序列号返回。
  ```
  async openCamera(cameraInput: camera.CameraInput) {
    const seqId: bigint = await cameraInput.open(true);
  }
  ```
6. 使用Device Security Kit的能力，创建证明密钥、打开证明会话。请参考Device Security Kit（设备安全服务）的开发指导：[可信应用服务-安全摄像头](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/devicesecurity-taas-securecamera)。
7. 创建安全相机会话，配流启流。
  创建安全相机模式的会话，将输入流、输出流加入会话，需要将安全数据流通过[SecureSession](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-securesession)的[addSecureOutput](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-securesession#addsecureoutput12)方法标记成安全输出。
  ```
  async openSession(cameraManager: camera.CameraManager,
    cameraInput: camera.CameraInput,
    previewOutput: camera.PreviewOutput,
    secureOutput: camera.PreviewOutput): Promise<void> {
    try {
      let secureSession: camera.SecureSession = cameraManager.createSession(camera.SceneMode.SECURE_PHOTO);
      if (secureSession === undefined) {
        console.error(`create secureSession failed!`);
        return;
      }
      secureSession.beginConfig();
      secureSession.addInput(cameraInput);
      secureSession.addOutput(previewOutput);
      secureSession.addOutput(secureOutput);
      secureSession.addSecureOutput(secureOutput); // 把secureOutput标记成安全输出。
      await secureSession.commitConfig();
      await secureSession.start();
    } catch (err) {
      console.error(`openSession failed!`);
    }
  }
  ```
8. 安全模式会话正常启动后，预览流和安全数据流数据逐帧上报，安全数据流每帧数据可以通过[ImageReceiver](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-image-imagereceiver)注册[imageArrival](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-image-imagereceiver#on9)回调获取。
  ```
  onBuffer(receiver: image.ImageReceiver): void {
    receiver.on('imageArrival', () => {
      // 从ImageReceiver读取下一张图片。
      receiver.readNextImage()
        .then((img: image.Image) => {
          // 从图像中获取组件缓存。
          return img.getComponent(image.ComponentType.JPEG)
            .then((component: image.Component) => {
              // 安全数据流内容，应用通过解析该buffer内容完成签名认证。
              const buffer = component.byteBuffer;
              console.info(`Succeeded in getting component byteBuffer, size: ${buffer.byteLength}.`);
            })
            .catch((error: BusinessError) => {
              console.error(`getComponent failed, err code: ${error.code}.`);
            })
            .finally(async () => {
              await img.release();
            });
        })
        .catch((error: BusinessError) => {
          console.error(`readNextImage failed, err code: ${error.code}.`);
        });
    });
  }
  ```
  解析安全数据流每帧安全图像，在服务器侧完成安全图像的签名验证。
  如果有在端侧验证图像数据或地理位置数据签名的需求，可参考[验证签名](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/devicesecurity-taas-verifysignature)中与安全图像相关的部分。
9. 释放安全相机，使用[Session](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-session)的[release](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-camera-session#release11-1)方法。
