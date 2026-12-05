---
title: "拍照留证批量压缩上传"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/burstshootingdemo-0000002757204695
fileName: burstshootingdemo-0000002757204695
lang: cn
section: "行业解决方案 > 行业分类 > 拍摄美化类行业解决方案 > 关键场景示例"
updated: "2026-11-06 04:34:26"
---
# 拍照留证批量压缩上传

#### 场景介绍

拍摄照片并自动保存至沙箱目录，浏览缓存图片并进行多选删除和zip压缩，压缩后的文件可以用于服务器上传或其他业务操作。

本示例基于[Camera Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-kit)实现相机拍照与沙箱存储功能，通过[fileIo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-fileio)实现文件读写，通过[zlib](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-zlib)实现图片压缩。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f4/v3/p5AHxo1jQl-76Ko_J3u90Q/zh-cn_image_0000002809456013.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB4A53BD6B5F13802864072BCE2D8B67DBE106664F8BCE05E95F8AFFE2A93838)

#### 实现思路

- 进入拍照页面后初始化相机流程，相机通过CameraManager进行管理。
  ```
  export async function initCamera(context: common.UIAbilityContext, surfaceId: string): Promise<void> {
    if (photoSession !== undefined || cameraInput !== undefined) {
      await releaseCamSession();
    }
    let cameraManager: camera.CameraManager = camera.getCameraManager(context);
    if (!cameraManager) {
      Logger.error(TAG, 'camera.getCameraManager error');
      return;
    }
  
    let targetCamera: camera.CameraDevice | undefined = getTargetCamera(cameraManager);
    if (!targetCamera) {
      return;
    }
  
    try {
      cameraInput = cameraManager.createCameraInput(targetCamera);
    } catch (error) {
      logError('Failed to createCameraInput', error as BusinessError);
      return;
    }
    if (cameraInput === undefined) {
      return;
    }
  
    cameraInput.on('error', targetCamera, (error: BusinessError) => {
      Logger.error(TAG, `Camera input error code: ${error.code}`);
    });
    await cameraInput.open();
  
    let sceneModes: Array<camera.SceneMode> = cameraManager.getSupportedSceneModes(targetCamera);
    if (sceneModes.indexOf(camera.SceneMode.NORMAL_PHOTO) < 0) {
      Logger.error(TAG, 'photo mode not support');
      return;
    }
  
    let cameraOutputCap: camera.CameraOutputCapability =
      cameraManager.getSupportedOutputCapability(targetCamera, camera.SceneMode.NORMAL_PHOTO);
    if (!cameraOutputCap) {
      Logger.error(TAG, 'cameraManager.getSupportedOutputCapability error');
      return;
    }
  
    let previewProfile: camera.Profile = matchProfile(cameraOutputCap.previewProfiles, C.TARGET_RATIO);
    let photoProfile: camera.Profile = matchPhotoProfile(cameraOutputCap.photoProfiles, C.TARGET_RATIO);
  
    try {
      previewOutput = cameraManager.createPreviewOutput(previewProfile, surfaceId);
    } catch (error) {
      logError('Failed to create PreviewOutput', error as BusinessError);
      return;
    }
    previewOutput.on('error', (error: BusinessError) => {
      Logger.error(TAG, `Preview output error code: ${error.code}`);
    });
  
    try {
      photoOutput = cameraManager.createPhotoOutput(photoProfile);
    } catch (error) {
      logError('Failed to create PhotoOutput', error as BusinessError);
      return;
    }
    setPhotoOutputCb(photoOutput, context);
  
    try {
      photoSession = cameraManager.createSession(camera.SceneMode.NORMAL_PHOTO) as camera.PhotoSession;
    } catch (error) {
      logError('Failed to create session', error as BusinessError);
      return;
    }
    photoSession.on('error', (error: BusinessError) => {
      Logger.error(TAG, `Capture session error code: ${error.code}`);
    });
  
    let configured: boolean = await configureSession(photoSession, cameraInput, previewOutput, photoOutput);
    if (!configured) {
      return;
    }
    configureFocus(photoSession);
  }
  ```
- 点击拍照按钮后通过photoOutput的capture方法执行拍照任务。
  ```
  export function capturePhoto(): void {
    let photoCaptureSetting: camera.PhotoCaptureSetting = {
      quality: camera.QualityLevel.QUALITY_LEVEL_HIGH,
      rotation: camera.ImageRotation.ROTATION_0
    };
    photoOutput?.capture(photoCaptureSetting, (err: BusinessError) => {
      if (err) {
        Logger.error(TAG, `Failed to capture the photo ${err.message}`);
        return;
      }
      Logger.info(TAG, 'Capture photo success.');
    });
  }
  ```

- 分段式拍照的实现。
  1. 获取URI并更新UI。构建PhotoInfo对象存入@State修饰的数组，触发ForEach渲染更新底部list列表。
  2. 拷贝到沙箱：通过fileIo.copyFile()将照片从媒体库URI复制到应用filesDir/photos/目录，文件名用时间戳+随机数防重复。
    ```
    photoOutput.on('photoAssetAvailable',
      (err: BusinessError, photoAsset: photoAccessHelper.PhotoAsset): void => {
        if ((err !== undefined && err.code !== 0) || photoAsset === undefined) {
          Logger.error(TAG, 'getPhotoAsset failed');
          return;
        }
        let uri = photoAsset.uri;
        let info = new PhotoInfo();
        info.uri = uri;
        info.sandboxPath = '';
        photoListTarget?.push(info);
        savePhotoToSandbox(context, uri).then((sandboxPath: string) => {
          if (info.deleted) {
            if (sandboxPath.length > 0) {
              try {
                fs.unlinkSync(sandboxPath);
              } catch (e) {
                Logger.error(TAG, `cleanup sandbox file failed after delete`);
              }
            }
            return;
          }
          info.sandboxPath = sandboxPath;
        });
      });
    ```
    ```
    async function savePhotoToSandbox(context: common.UIAbilityContext, uri: string): Promise<string> {
      let photosDir: string = `${context.filesDir}/photos`;
      try {
        fs.mkdirSync(photosDir);
      } catch (err) {
        let error = err as BusinessError;
        if (error.code !== 13900015) {
          Logger.error(TAG, `mkdir failed: ${error.code}, ${error.message}`);
        }
      }
      let timestamp: number = Date.now();
      let rand = cryptoFramework.createRandom();
      let randomData: cryptoFramework.DataBlob = rand.generateRandomSync(2);
      let randomSuffix: number = (randomData.data[0] << 8 | randomData.data[1]) % 10000;
      let filename: string = `photo_${timestamp}_${randomSuffix}.jpg`;
      let destPath: string = `${photosDir}/${filename}`;
      let srcFile: fs.File | undefined = undefined;
      try {
        srcFile = await fs.open(uri, fs.OpenMode.READ_ONLY);
        await fs.copyFile(srcFile.fd, destPath);
        Logger.info(TAG, `savePhotoToSandbox success: ${destPath}`);
        return destPath;
      } catch (error) {
        let err = error as BusinessError;
        Logger.error(TAG, `savePhotoToSandbox failed: ${err.code}, ${err.message}`);
        return '';
      } finally {
        if (srcFile !== undefined) {
          await fs.close(srcFile);
        }
      }
    }
    ```
- 将选择的照片集压缩成zip文件，压缩后的文件可在/data/app/el2/100/base/com.example.burstshootingdemo/haps/entry/files/zips目录下查看。
  ```
  private async compressSelectedPhotos(): Promise<void> {
    if (this.context === undefined) {
      return;
    }
    let selected: Array<PhotoItem> = this.getSelectedItems();
    if (selected.length === 0) {
      return;
    }
    let photosDir: string = `${this.context.filesDir}/photos`;
    let zipsDir: string = `${this.context.filesDir}/zips`;
    let timestamp: string = `${Date.now()}`;
    let zipFileName: string = `${timestamp}.zip`;
    let zipOutPath: string = `${zipsDir}/${zipFileName}`;
  
    this.isCompressing = true;
    this.showCompressingDialog();
  
    let tempDir: string = `${this.context.cacheDir}/compress_temp_${timestamp}`;
    let tempDirCreated: boolean = false;
    try {
      let zipsDirExist: boolean = false;
      try {
        zipsDirExist = await fs.access(zipsDir);
      } catch (err) {
        zipsDirExist = false;
      }
      if (!zipsDirExist) {
        await fs.mkdir(zipsDir);
      }
  
      let dirExist: boolean = false;
      try {
        dirExist = await fs.access(tempDir);
      } catch (err) {
        dirExist = false;
      }
      if (!dirExist) {
        await fs.mkdir(tempDir);
      }
      tempDirCreated = true;
      let copyTasks: Array<Promise<void>> = [];
      for (let i = 0; i < selected.length; i++) {
        let srcPath: string = `${photosDir}/${selected[i].name}`;
        let destPath: string = `${tempDir}/${selected[i].name}`;
        copyTasks.push(fs.copyFile(srcPath, destPath));
      }
      await Promise.all(copyTasks);
  
      let options: zlib.Options = {
        level: zlib.CompressLevel.COMPRESS_LEVEL_DEFAULT_COMPRESSION,
        memLevel: zlib.MemLevel.MEM_LEVEL_DEFAULT,
        strategy: zlib.CompressStrategy.COMPRESS_STRATEGY_DEFAULT_STRATEGY
      };
  
      await zlib.compressFile(tempDir, zipOutPath, options);
  
      let stat = await fs.stat(zipOutPath);
      let fileSize: number = stat.size;
      let sizeStr: string = this.formatFileSize(fileSize);
  
      if (this.isComponentAlive) {
        this.isCompressing = false;
        this.showCompressDoneDialog(zipFileName, sizeStr);
      }
    } catch (error) {
      let err = error as BusinessError;
      Logger.error(TAG, `compress failed: ${err.code}, ${err.message}`);
      if (this.isComponentAlive) {
        this.isCompressing = false;
        this.closeDialog('compress');
      }
    } finally {
      if (tempDirCreated) {
        this.removeTempDirAsync(tempDir);
      }
    }
  }
  ```

#### 环境准备

- 本示例基于DevEco Studio 6.1.1 Release版本进行编译运行。
- 本示例基于API Version 24 Release版本进行开发与验证。

#### 权限说明

- 获取相机权限：ohos.permission.CAMERA。

#### 工程目录

```
├──entry/src/main/ets                              // 代码区
│  ├──constants
│  │  └──CameraConstants.ets                       // 相机与布局常量
│  ├──entryability
│  │  └──EntryAbility.ets                          // 程序入口Ability
│  ├──entrybackupability
│  │  └──EntryBackupAbility.ets                    // 备份Ability
│  ├──model
│  │  └──PhotoInfo.ets                             // 照片信息模型
│  ├──pages
│  │  ├──Index.ets                                 // 首页（导航入口）
│  │  ├──CameraPage.ets                            // 拍照页面
│  │  └──ImageCachePage.ets                        // 图片缓存页面
│  └──utils
│     ├──CameraManager.ets                         // 相机管理（初始化/拍照/闪光灯/切换）
│     ├──Logger.ets                                // 日志工具
│     └──PermissionManager.ets                     // 权限管理
└──entry/src/main/resources                        // 应用资源目录
```

#### 参考文档

[Camera Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-kit)

[fileIo文件管理](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-fileio)

[zlib压缩与解压缩](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-zlib)

[photoAccessHelper相册管理](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoaccesshelper)

#### 示例代码

[拍照留证批量压缩上传示例代码](https://gitcode.com/scenario_samples/BurstShootingDemo)
