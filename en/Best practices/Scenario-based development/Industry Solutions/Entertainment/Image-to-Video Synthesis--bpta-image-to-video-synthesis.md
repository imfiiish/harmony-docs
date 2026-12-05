---
title: "Image-to-Video Synthesis"
source: https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-image-to-video-synthesis
fileName: bpta-image-to-video-synthesis
lang: en
section: "Best practices > Scenario-based development > Industry Solutions > Entertainment"
updated: "2026-11-23 13:52:43"
---
# Image-to-Video Synthesis

#### Overview

Image-to-video synthesis is required in scenarios such as personal album creation, e-commerce product demonstration and financial sales playback. You can call the APIs provided by Image Kit, video encoding, and media data multiplexing to synthesize images into videos.

- Image Kit provides the features of decoding, encoding, editing, and metadata processing for images.
- Video Encoding compresses uncompressed video data into video streams, such as H.264 and H.265.
- Media Data Multiplexing can encapsulate media files and write encoded audio and video data to media files in a specified format.

This topic uses the images in Gallery as an example to describe how to decode images, encode image data, and generate videos, and provides analysis methods and solutions for common problems during development.

#### Image-to-video synthesis

#### When to Use

This section shows how to use the basic capabilities of image encoding and decoding to convert images in Gallery into MP4 files.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/7RUH6A0OQ2GALW_qP6KkAQ/en-us_image_0000002795406080.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=00625DE301916C39F53E771865E7A0356CACF2B6790B707A56F92D5B866FB468)

#### How to Implement

The [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) class of [Image Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-overview) provides APIs to read or write image data and obtain image information. During image-to-video conversion, images are first decoded into **PixelMap**, and then encoded in [buffer mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-encoding#buffer-mode). The image data saved in **PixelMap** is copied to the input buffer of the encoder. The uncompressed YUV data is then encoded into a compressed H.264 video stream. After the encoding is complete, the video file is encapsulated.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/8aBapcFXQ7STS0_bd-tTCA/en-us_image_0000002795404646.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=34975D1873A594C0BB4955D053F2514B2C0B3A3B3DA1C282E9ADE546A10A37F3)

If you want to encode images in [surface mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-encoding#surface-mode), you need to request buffer from the **NativeWindow** of the encoder after the images are decoded into the **PixelMap**. Then copy the image data stored in the **PixelMap** to the requested buffer and submit the buffer. After the encoding is complete, the video file is encapsulated. For details, see [Native Window Development (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native-window-guidelines).

#### How to Develop

1. Use PhotoViewPicker to select at least two images from Gallery. If the number of selected images is less than two, a dialog box will be displayed.
  ```
  // Use photoAccessHelper to pull up the gallery and select images.
  let photoSelectOptions = new photoAccessHelper.PhotoSelectOptions();
  photoSelectOptions.MIMEType = photoAccessHelper.PhotoViewMIMETypes.IMAGE_TYPE;
  let photoPicker = new photoAccessHelper.PhotoViewPicker();
  photoPicker.select(photoSelectOptions)
    .then(async (PhotoSelectResult: photoAccessHelper.PhotoSelectResult) => {
      this.imageUri = PhotoSelectResult.photoUris;
      if (this.imageUri.length < 2) {
        this.showToast($r('app.string.Please_select_at_least_two_images'), 2000);
        return;
      } else {
        this.dialogController.open();
        await this.processImages();
        this.synthesis();
      }
    })
    .catch((err: BusinessError) => {
      hilog.error(0x0000, TAG, `PhotoViewPicker.select failed, error: ${err.code}, ${err.message}`);
    });
  ```
2. Traverse and process images selected from Gallery.
  (1) Read the image data and create an imageSource.
  (2) Configure image decoding parameters and use [imageSource.createPixelMap()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagesource#createpixelmap7) to obtain the decoded PixelMap.
  (3) Save the PixelMap to the queue.
  ```
  // Decode the image and pass it to the native.
  async processImages() {
    for (let i = 0; i < this.imageUri.length; i++) {
      // Read image file data.
      let imgData: ArrayBuffer | undefined;
      let imgFile: fileIo.File | undefined;
      try {
        imgFile = fileIo.openSync(this.imageUri[i], fileIo.OpenMode.READ_ONLY);
        let stat: fileIo.Stat = fileIo.statSync(imgFile.fd);
        imgData = new ArrayBuffer(stat.size);
        fileIo.readSync(imgFile.fd, imgData);
      } catch (err) {
        hilog.error(0x0000, 'testTag', `failed to open uri. code=${err.code},message=${err.message}`);
      } finally {
        if (imgFile) {
          try {
            fileIo.closeSync(imgFile);
          } catch (err) {
            hilog.error(0x0000, 'testTag', `failed to close fileIo. code=${err.code},message=${err.message}`);
          }
        }
      }
      // Decoding images.
      let imageSource: image.ImageSource | undefined;
      let pixelMap: image.PixelMap | undefined;
      try {
        imageSource = image.createImageSource(imgData);
        // Set the decoding bitmap size to be consistent with the first image.
        if (this.imageWidth === 0 && this.imageHeight === 0) {
          let imageInfo: image.ImageInfo = imageSource.getImageInfoSync();
          this.imageWidth = imageInfo.size.width;
          this.imageHeight = imageInfo.size.height;
        }
        let decodingOptions: image.DecodingOptions = {
          editable: true,
          desiredPixelFormat: image.PixelMapFormat.NV12,
          desiredSize: { width: this.imageWidth, height: this.imageHeight }
        }
        pixelMap = await imageSource.createPixelMap(decodingOptions);
        transcoding.pushPixelMap(pixelMap);
      } catch (err) {
        hilog.error(0x0000, 'testTag', `failed to add pictures. code=${err.code},message=${err.message}`);
      } finally {
        if (imageSource) {
          imageSource.release();
        }
        if (pixelMap) {
          pixelMap.release();
        }
      }
    }
  }
  ```
3. Create an encoder and a muxer.
  (1) Initialize the video encoding environment.
  ```
  // Initialize the encoder environment, create and configure the muxer.
  int32_t Transcoding::InitEncoder() {
      CHECK_AND_RETURN_RET_LOG(!isStarted_, AVCODEC_SAMPLE_ERR_ERROR, "Already started.");
      CHECK_AND_RETURN_RET_LOG(muxer_ == nullptr && videoEncoder_ == nullptr, AVCODEC_SAMPLE_ERR_ERROR,
                               "Already started.");
  
      videoEncoder_ = std::make_unique<VideoEncoder>();
      muxer_ = std::make_unique<Muxer>();
  
      int32_t ret = muxer_->Create(sampleInfo_.outputFd);
      CHECK_AND_RETURN_RET_LOG(ret == AVCODEC_SAMPLE_ERR_OK, ret, "Create muxer with fd(%{public}d) failed",
                               sampleInfo_.outputFd);
      ret = muxer_->Config(sampleInfo_);
  
      CHECK_AND_RETURN_RET_LOG(ret == AVCODEC_SAMPLE_ERR_OK, ret, "Create audio encoder failed");
  
      ret = CreateVideoEncoder();
      CHECK_AND_RETURN_RET_LOG(ret == AVCODEC_SAMPLE_ERR_OK, ret, "Create video encoder failed");
  
      AVCODEC_SAMPLE_LOGI("Succeed");
      return AVCODEC_SAMPLE_ERR_OK;
  }
  ```
  (2) Create a muxer.
  ```
  int32_t Muxer::Create(int32_t fd) {
      muxer_ = OH_AVMuxer_Create(fd, AV_OUTPUT_FORMAT_MPEG_4);
      CHECK_AND_RETURN_RET_LOG(muxer_ != nullptr, AVCODEC_SAMPLE_ERR_ERROR, "Muxer create failed, fd: %{public}d", fd);
      return AVCODEC_SAMPLE_ERR_OK;
  }
  ```
  (3) Create an encoder.
  ```
  // Create and configure encoder.
  int32_t Transcoding::CreateVideoEncoder() {
      int32_t ret = videoEncoder_->Create(sampleInfo_.outputVideoCodecMime);
      CHECK_AND_RETURN_RET_LOG(ret == AVCODEC_SAMPLE_ERR_OK, ret, "Create video encoder failed");
  
      videoEncContext_ = new CodecUserData;
      ret = videoEncoder_->Config(sampleInfo_, videoEncContext_);
      CHECK_AND_RETURN_RET_LOG(ret == AVCODEC_SAMPLE_ERR_OK, ret, "Encoder config failed");
  
      return AVCODEC_SAMPLE_ERR_OK;
  }
  ```
4. Encode and encapsulate the image.
  (1) Start the encoder and muxer, and start the encoding input and output processing threads.
  ```
  // Start the encoder, create input and output thread.
  int32_t Transcoding::Start() {
      std::unique_lock<std::mutex> lock(mutex_);
      int32_t ret;
      CHECK_AND_RETURN_RET_LOG(!isStarted_, AVCODEC_SAMPLE_ERR_ERROR, "Already started.");
      if (videoEncContext_) {
          CHECK_AND_RETURN_RET_LOG(videoEncoder_ != nullptr && muxer_ != nullptr, AVCODEC_SAMPLE_ERR_ERROR,
                                   "Already started.");
          int32_t ret = muxer_->Start();
          CHECK_AND_RETURN_RET_LOG(ret == AVCODEC_SAMPLE_ERR_OK, ret, "Muxer start failed");
          ret = videoEncoder_->Start();
          isStarted_ = true;
          CHECK_AND_RETURN_RET_LOG(ret == AVCODEC_SAMPLE_ERR_OK, ret, "Encoder start failed");
          videoEncInputThread_ = std::make_unique<std::thread>(&Transcoding::VideoEncInputThread, this);
          videoEncOutputThread_ = std::make_unique<std::thread>(&Transcoding::VideoEncOutputThread, this);
          if (videoEncInputThread_ == nullptr || videoEncOutputThread_ == nullptr) {
              AVCODEC_SAMPLE_LOGE("Create thread failed");
              StartRelease();
              return AVCODEC_SAMPLE_ERR_ERROR;
          }
      }
      if (isReleased_) {
          isReleased_ = false;
          videoEncContext_->outputFrameCount = 0;
      }
      AVCODEC_SAMPLE_LOGI("Succeed");
      doneCond_.notify_all();
      return AVCODEC_SAMPLE_ERR_OK;
  }
  ```
  (2) The input thread of the encoder obtains the data to be encoded from the PixelMap queue and copies the data to the encoder input queue.
  ```
  // Encoding input thread.
  void Transcoding::VideoEncInputThread() {
      while (true) {
          OH_LOG_ERROR(LOG_APP, "do VideoEncInputThread while");
          std::unique_lock<std::mutex> lock(videoEncContext_->outputMutex);
          bool condRet = videoEncContext_->inputCond.wait_for(
              lock, 5s, [this]() { return !isStarted_ || !videoEncContext_->inputBufferInfoQueue.empty(); });
          CHECK_AND_BREAK_LOG(isStarted_, "Work done, thread out");
          CHECK_AND_CONTINUE_LOG(!videoEncContext_->inputBufferInfoQueue.empty(),
                                 "Buffer queue is empty, continue, cond ret: %{public}d", condRet);
          // get Buffer from inputBufferInfoQueue.
          CodecBufferInfo bufferInfo = videoEncContext_->inputBufferInfoQueue.front();
          videoEncContext_->inputBufferInfoQueue.pop();
          videoEncContext_->inputFrameCount++;
          lock.unlock();
          if (!pictures.empty()) {
              // Get the data of the current frame.
              OH_PixelmapNative *currentFrame = pictures.front();
              pictures.pop();
              CopyStrideYUV420SP(bufferInfo, currentFrame);
          } else {
              bufferInfo.attr.size = 0;
              bufferInfo.attr.offset = 0;
              bufferInfo.attr.pts = 0;
              bufferInfo.attr.flags = AVCODEC_BUFFER_FLAGS_EOS;
          }
          int32_t ret = videoEncoder_->PushInputBuffer(bufferInfo);
          CHECK_AND_BREAK_LOG(ret == AVCODEC_SAMPLE_ERR_OK, "Push data failed, thread out");
          AVCODEC_SAMPLE_LOGW(
              "Out bufferInfo flags: %{public}u, offset: %{public}d, pts: %{public}u, size: %{public}" PRId64,
              bufferInfo.attr.flags, bufferInfo.attr.offset, bufferInfo.attr.pts, bufferInfo.attr.size);
          if (bufferInfo.attr.flags & AVCODEC_BUFFER_FLAGS_EOS) {
              AVCODEC_SAMPLE_LOGW("VideoDecOutputThread Catch EOS, thread out" PRId64);
              break;
          }
      }
  }
  ```
  (3) The encoder output thread takes the encoded data out of the encoder output queue and sends the data to the muxer.
  ```
  // Encoding output thread.
  void Transcoding::VideoEncOutputThread() {
      while (true) {
          std::unique_lock<std::mutex> lock(videoEncContext_->outputMutex);
          bool condRet = videoEncContext_->outputCond.wait_for(
              lock, 5s, [this]() { return !isStarted_ || !videoEncContext_->outputBufferInfoQueue.empty(); });
          CHECK_AND_BREAK_LOG(isStarted_, "Work done, thread out");
          CHECK_AND_CONTINUE_LOG(!videoEncContext_->outputBufferInfoQueue.empty(),
                                 "Buffer queue is empty, continue, cond ret: %{public}d", condRet);
  
          CodecBufferInfo bufferInfo = videoEncContext_->outputBufferInfoQueue.front();
          videoEncContext_->outputBufferInfoQueue.pop();
          CHECK_AND_BREAK_LOG(!(bufferInfo.attr.flags & AVCODEC_BUFFER_FLAGS_EOS),
                              "VideoEncOutputThread  Catch EOS, thread out");
          lock.unlock();
          if ((bufferInfo.attr.flags & AVCODEC_BUFFER_FLAGS_SYNC_FRAME) ||
              (bufferInfo.attr.flags == AVCODEC_BUFFER_FLAGS_NONE)) {
              videoEncContext_->outputFrameCount++;
              bufferInfo.attr.pts = videoEncContext_->outputFrameCount * MICROSECOND / sampleInfo_.outputFrameRate;
          } else {
              bufferInfo.attr.pts = 0;
          }
          AVCODEC_SAMPLE_LOGW("Out buffer count: %{public}u, size: %{public}d, flag: %{public}u, pts: %{public}" PRId64,
                              videoEncContext_->outputFrameCount, bufferInfo.attr.size, bufferInfo.attr.flags,
                              bufferInfo.attr.pts);
          muxer_->WriteSample(muxer_->GetVideoTrackId(), reinterpret_cast<OH_AVBuffer *>(bufferInfo.buffer),
                              bufferInfo.attr);
          int32_t ret = videoEncoder_->FreeOutputBuffer(bufferInfo.bufferIndex);
          CHECK_AND_BREAK_LOG(ret == AVCODEC_SAMPLE_ERR_OK, "Encoder output thread out");
          CHECK_AND_BREAK_LOG(videoEncContext_->outputFrameCount != sampleInfo_.imgCount, "Encoder output thread out");
      }
      AVCODEC_SAMPLE_LOGI("Exit, frame count: %{public}u", videoEncContext_->outputFrameCount);
      StartRelease();
  }
  ```
5. After all images are processed, use the Video component to play the synthesized video.
  ```
  // Play videos using the Video component.
  Video({
    src: this.videoSrc,
    controller: this.controller
  })
    .width('100%')
    .height('100%')
    .autoPlay(true)
    .controls(false)
    .objectFit(1)
    .zIndex(0)
    .onPrepared((event) => {
      if (event) {
        this.durationTime = event.duration;
      }
    })
    .onUpdate((event) => {
      if (event) {
        this.currentTime = event.time;
      }
    })
    .onFinish(() => {
      this.isStart = !this.isStart;
    })
    .transition(TransitionEffect.OPACITY.animation({ duration: 1000, curve: Curve.Sharp }))
  ```
6. Use the SaveButton security component to save the video to Gallery.
  (1) Create a security component button.
  ```
  // Use SaveButton Component to Save Video.
  SaveButton({ text: SaveDescription.SAVE_TO_GALLERY })
    .width('100%')
    .height(40)
    .backgroundColor(this.showVideo ? 'rgba(10,89,247)' : 'rgba(10,89,247,0.4)')
    .onClick(async (event, result: SaveButtonOnClickResult) => {
      if (!this.showVideo) {
        return;
      }
      if (result === SaveButtonOnClickResult.SUCCESS) {
        try {
          this.saveVideo();
          this.showToast($r('app.string.Save_Success'));
        } catch (err) {
          hilog.error(0x0000, TAG, 'createAsset failed, error: ' + JSON.stringify(err));
        }
      } else {
        hilog.error(0x0000, TAG, 'SaveButtonOnClickResult create asset failed.');
      }
    })
  ```
  (2) Call [MediaAssetChangeRequest.createImageAssetRequest()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-mediaassetchangerequest#createimageassetrequest11) and [PhotoAccessHelper.applyChanges()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoaccesshelper#applychanges11) to save the video to Gallery.
  ```
  // Save videos using photoAccessHelper.
  saveVideo() {
    let context = this.getUIContext().getHostContext();
    let phAccessHelper = photoAccessHelper.getPhotoAccessHelper(context);
    let assetChangeRequest: photoAccessHelper.MediaAssetChangeRequest | undefined;
    try {
      assetChangeRequest =
        photoAccessHelper.MediaAssetChangeRequest.createVideoAssetRequest(context, this.videoSrc);
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(0x0000, 'openSync', `openSync failed. code =${err.code}, message =${err.message}`);
    }
    phAccessHelper.applyChanges(assetChangeRequest).then(() => {
      hilog.info(0x0000, 'testTag', '%{public}s', 'apply Changes successfully');
    }).catch((err: BusinessError) => {
      hilog.error(0x0000, 'testTag', `apply Changes failed. code=${err.code},message=${err.message}`);
    });
  }
  ```

#### FAQs

#### Artifacts Occur in the Synthesized Video

**Possible Causes**

The stride is not considered during buffer replication. During video encoding, the width and height must be aligned, and the stride must be properly handled.

**Solution**

When copying image data to the encoder's input buffer, perform the copy in accordance with the encoder's stride value. The stride can be obtained via [OH_VideoEncoder_GetInputDescription()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avcodec-videoencoder-h#oh_videoencoder_getinputdescription).

1. Obtain the stride of the encoder.
  ```
  // Add the index and pointer of the input buffer to the inputBufferInfoQueue.
  void SampleCallback::OnNeedInputBuffer(OH_AVCodec *codec, uint32_t index, OH_AVBuffer *buffer, void *userData) {
      if (userData == nullptr) {
          return;
      }
      CodecUserData *codecUserData = static_cast<CodecUserData *>(userData);
      // Process the first frame and obtain the width, height, and stride of the image.
      if (codecUserData->isEncFirstFrame) {
          OH_AVFormat *format = OH_VideoEncoder_GetInputDescription(codec);
          OH_AVFormat_GetIntValue(format, OH_MD_KEY_VIDEO_PIC_WIDTH, &codecUserData->width);
          OH_AVFormat_GetIntValue(format, OH_MD_KEY_VIDEO_PIC_HEIGHT, &codecUserData->height);
          OH_AVFormat_GetIntValue(format, OH_MD_KEY_VIDEO_STRIDE, &codecUserData->widthStride);
          OH_AVFormat_GetIntValue(format, OH_MD_KEY_VIDEO_SLICE_HEIGHT, &codecUserData->heightStride);
          OH_AVFormat_Destroy(format);
          codecUserData->isEncFirstFrame = false;
      }
      std::unique_lock<std::mutex> lock(codecUserData->inputMutex);
      codecUserData->inputBufferInfoQueue.emplace(index, buffer);
      codecUserData->inputCond.notify_all();
  }
  ```
2. Copy the data according to the stride of the encoder.
  ```
  // Copy the YUV 420SP format image data into the buffer while considering the stride of the image.
  void Transcoding::CopyStrideYUV420SP(CodecBufferInfo &bufferInfo, OH_PixelmapNative *pixelmap) {
      // Obtain the info of the Pixelmap.
      OH_Pixelmap_ImageInfo *imageInfo = nullptr;
      OH_PixelmapImageInfo_Create(&imageInfo);
      OH_PixelmapNative_GetImageInfo(pixelmap, imageInfo);
      uint32_t width;
      uint32_t height;
      OH_PixelmapImageInfo_GetWidth(imageInfo, &width);
      OH_PixelmapImageInfo_GetHeight(imageInfo, &height);
      OH_PixelmapImageInfo_Release(imageInfo);
  
      // Read the data of the current frame to oneFrameData.
      size_t bufferSize = width * height * 3 / 2;
      uint8_t *oneFrameData = new uint8_t[bufferSize];
      OH_PixelmapNative_ReadPixels(pixelmap, oneFrameData, &bufferSize);
      uint8_t *inputBufferAddr = OH_AVBuffer_GetAddr(reinterpret_cast<OH_AVBuffer *>(bufferInfo.buffer));
      // handle Stride.
      uint8_t *dst = inputBufferAddr;
      uint8_t *src = oneFrameData;
      uint32_t srcHeight = height;
      int32_t videoStrideWidth = videoEncContext_->widthStride;
      int32_t videoStrideHeight = videoEncContext_->heightStride;
      // Y -> Copy the source data of region Y to the target data of another region.
      for (int32_t i = 0; i < srcHeight; ++i) {
          std::memcpy(dst, src, width);
          dst += videoStrideWidth;
          src += width;
      }
      // padding -> Update pointers to both the data source and target data, with pointers moving down one
      // padding.
      dst += (videoStrideHeight - height) * videoStrideWidth;
      srcHeight >>= 1;
      // UV -> Copy the source data of the UV area to the target data of another area.
      for (int32_t i = 0; i < srcHeight; ++i) {
          std::memcpy(dst, src, width);
          dst += videoStrideWidth;
          src += width;
      }
      bufferInfo.attr.size = videoStrideWidth * videoStrideHeight * 3 / 2;
      bufferInfo.attr.flags = AVCODEC_BUFFER_FLAGS_NONE;
      delete[] oneFrameData;
  }
  ```

#### Sample Code

- Image-to-Video Synthesis
