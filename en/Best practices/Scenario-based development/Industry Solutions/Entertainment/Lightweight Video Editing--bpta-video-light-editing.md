---
title: "Lightweight Video Editing"
source: https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-video-light-editing
fileName: bpta-video-light-editing
lang: en
section: "Best practices > Scenario-based development > Industry Solutions > Entertainment"
updated: "2026-11-23 13:52:40"
---
# Lightweight Video Editing

#### Overview

In scenarios such as short video social networking, life recording, and lightweight content creation, users need to complete the entire link of operations on mobile devices, covering video selection, preview, sticker/text/music addition, clipping, and export and sharing. Lightweight video editing emphasizes real-time editing. The HarmonyOS Video Editor SDK improves the efficiency of audio and video editing based on [Pipeline](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-maleoon-gpu-best-practices#section10631102319132) parallelism, adaptive high-frequency encoding and decoding, and efficient GPU rendering. Based on media capabilities, this document focuses on the following typical scenarios of lightweight video editing:

- Video Editing and Preview
- Text Adding for the Video
- Image Adding for the Video
- Background Music Adding for the Video
- Audio Format Conversion and Mixing
- Video Resolution Adjustment
- Video Format Transcoding
- Video Clipping
- Edited Video Saving and Exporting

#### Video Editing and Preview

#### When to Use

Video editing and preview is one of the core functions of Video Editor, allowing users to view the video effect in real time during editing. Users can open Gallery, select a single video file, and enter the editing screen. About 70% of the area at the top of the editing screen is the video preview area, and the remaining 30% is the editing operation area. After a video is imported, it is automatically played. During the preview, users can perform operations such as playing and looping the video. In addition, users can overlay elements such as stickers and text on the video.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/bOt_1VaXS96jfvrtHvcprg/en-us_image_0000002795405072.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C5E0F5808E40F04136294C742CAC054C883687EBD867D49CD823DAC4A080637)

#### How to Implement

In the preview phase, a lightweight solution of direct decoding and UI overlay is used, bypassing IGLRenderEngine. This solution is compared with the InSurface/OutSurface link on the export side to maintain a low delay during editing. The following figure shows the call sequence.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/GvTcJiX3QnaAtvh5d0vHiw/en-us_image_0000002824005049.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A0556F4B0592D13F10A4C878644923E817553AC848B34B511FC7C0901CF21C9)

#### How to Develop

1. Tap the button to select a video and initialize the editor using InitEditor().
  ```
  Button() {
    Text($r('app.string.select_video'))
      .fontSize(16)
      .fontColor(Color.White)
      .fontWeight(FontWeight.Bold)
  }
  .type(ButtonType.Capsule)
  .backgroundColor('#007DFF')
  .height(40)
  .width('100%')
  
  .onClick(() => {
    sdk.InitEditor();
    this.selectVideo();
  })
  ```
  ```
  static napi_value InitEditor(napi_env env, [[maybe_unused]] napi_callback_info info)
  {
      Interface::InitEditor();
      return ToJsUndefined(env);
  }
  ```
2. Use Class(PhotoViewPicker) to select a video from Gallery. After the video is selected, pass the video parameters videoUri and fd to the native side through sdk.SetVideo(), and initialize VideoAsset (duration, resolution, etc.) for subsequent clipping and export.
  ```
  async selectVideo() {
    try {
      let options: photoAccessHelper.PhotoSelectOptions = {
        MIMEType: photoAccessHelper.PhotoViewMIMETypes.VIDEO_TYPE,
        isEditSupported: false,
        maxSelectNumber: 1,
        isPhotoTakingSupported: false,
        isSearchSupported: true,
        isOriginalSupported: true
      };
      let photoPicker = new photoAccessHelper.PhotoViewPicker();
      photoPicker.select(options).then((selectResult: photoAccessHelper.PhotoSelectResult) => {
        Logger.info(TAG, 'select video success');
        if (selectResult.photoUris.length == 0) {
          Logger.info(TAG, 'no photo are selected.');
        } else {
          selectResult.photoUris.forEach((uri) => {
            this.videoUri = uri;
            this.file = fs.openSync(this.videoUri);
            this.fd = this.file.fd;
            let res: number = sdk.SetVideo(this.videoUri, this.fd);
            if (res === 0) {
              let videoAsset: VideoAsset = {
                videoUri: this.videoUri,
                fd: this.fd,
                screenWidth: this.screenWidth,
                screenHeight: this.screenHeight
              };
              this.getUIContext().getRouter().replaceUrl({ url: 'pages/VideoEdit', params: videoAsset })
                .catch((error: BusinessError) => {
                  Logger.error(`replaceUrl failed, code is ${error.code}, message is ${error.message}`);
                })
            } else {
              this.isSuccessful = 1;
            }
          });
        }
      }).catch((err: BusinessError) => {
        Logger.error(TAG, `PhotoPicker,select failed with err: ${err.code},${err.message}`);
      });
    } catch (error) {
      let err: BusinessError = error as BusinessError;
      Logger.error(TAG, `PhotoPicker,select failed with err: ${err.code},${err.message}`);
    }
  }
  ```
3. Create an XComponent rendering component and use the XComponent component to preview and play the video in real time.
  ```
  XComponent({
    id: '',
    type: XComponentType.SURFACE,
    libraryname: 'veditor',
    controller: this.xComponentController
  })
    .onLoad(() => {
      this.testFetchFrameByTime();
      // The width of the container for XComponent
      let containerWidth = this.getUIContext().vp2px(this.params.screenWidth as number);
      let containerHeight = this.getUIContext().vp2px((this.params.screenHeight as number) * 0.7);
      // Calculate the height based on the width of the container and the aspect ratio of the video
      sdk.SetCanvasSize(containerHeight, containerWidth);
      const videoInfo: Point[] | undefined = sdk.GetDrawableArea();
      if (videoInfo !== undefined) {
        const videoX = videoInfo[0]?.x;
        const videoY = videoInfo[0]?.y;
        const videoWidth = videoInfo[1]?.x - videoInfo[0]?.x;
        const videoHeight = videoInfo[3]?.y - videoInfo[0]?.y;
        // Calculate the video boundaries and save them
        // Update video boundary information
        this.state.videoRect = {
          x: videoX,
          y: videoY,
          width: videoWidth,
          height: videoHeight
        };
        this.xComponentController.setXComponentSurfaceRect({
          offsetX: (containerWidth + 1 - videoWidth) / 2,
          offsetY: (containerHeight + 1 - videoHeight) / 2, // Centered video
          surfaceWidth: videoWidth,
          surfaceHeight: videoHeight
        });
        this.state.surfaceID = this.xComponentController.getXComponentSurfaceId();
        sdk.Play();
      }
    })
  ```
4. Initialize the preview engine.
  ```
  VEditorStatus Editor::PreparePreviewEngine(int32_t fd)
  {
      LOGI("Editor::PreparePreviewEngine.");
      LOGD("Editor::PreparePreviewEngine fd is %{public}d.", fd);
      std::shared_ptr<VideoAsset> mainVideo = m_timeline->GetMainVideo();
      if (!mainVideo) {
          LOGE("Editor::PreparePreviewEngine no mainVideo.");
          return VEditorStatus::STATUS_ERROR;
      }
      // Create Decoder
      std::shared_ptr<IAVDecoderEngine> decoderEngine = IAVDecoderEngine::Create(fd, previewDecoderCallback);
      if (!decoderEngine) {
          LOGE("Editor::PreparePreviewEngine Create preview decoder engine failed.");
          return VEditorStatus::STATUS_ERROR;
      }
      m_previewEngine = decoderEngine;
      return VEditorStatus::STATUS_OK;
  }
  ```
5. Use SetPreviewWindow() to set the preview window and start playback.
  ```
  void Editor::SetPreviewWindow(OHNativeWindow *window)
  {
      LOGI("Editor::SetPreviewWindow.");
      if (!window || !m_previewEngine) {
          LOGE("Editor::SetPreviewWindow window or engine is nullptr .");
          return;
      }
      m_previewWindow = window;
      m_previewEngine->SetVideoOutputWindow(m_previewWindow);
      m_previewEngine->Init();
          
      OH_AVFormat *format = m_previewEngine->GetVideoFormat();
      if (!format) {
          LOGE("Editor::SetPreviewWindow no Video format.");
          return;
      }
      
      int64_t originalDuration = m_previewEngine->GetVideoDuration();
      if (originalDuration <= 0) {
          LOGE("Editor::SetPreviewWindow get video duration failed.");
          return;
      }
      
      int32_t width = 0;
      int32_t height = 0;
      int32_t rotation = 0;
      OH_AVFormat_GetIntValue(format, OH_MD_KEY_HEIGHT, &height);
      OH_AVFormat_GetIntValue(format, OH_MD_KEY_WIDTH, &width);
      OH_AVFormat_GetIntValue(format, OH_MD_KEY_ROTATION, &rotation);
      
      std::shared_ptr<VideoAsset> mainVideo = m_timeline->GetMainVideo();
      if (!mainVideo) {
          LOGE("Editor::SetPreviewWindow no mainVideo.");
          return;
      }
      mainVideo->SetWidth(width);
      LOGD("Editor::SetPreviewWindow Set video width %{public}d.", width);
      mainVideo->SetHeight(height);
      LOGD("Editor::SetPreviewWindow Set video height %{public}d.", height);
      mainVideo->SetRotation(rotation);
      LOGD("Editor::SetPreviewWindow Set rotation is %{public}d.", rotation);
      mainVideo->SetOriginalDuration(static_cast<uint64_t>(originalDuration));
      LOGD("Editor::SetPreviewWindow Set original video duration %{public}ld.", originalDuration);
  }
  ```
6. To process cyclic playback, define the previewDecoderCallback() function, which has two callback functions:
  - The first callback function is called each time the decoder generates a new frame. The parameter is pts (timestamp, in μs).
  - The second callback function is called when the decoder status changes. The parameter is CodecStatus. If CodecStatus is set to END_OF_STREAM, the camera stream has ended. In this case, a new thread is started to call Editor::GetInstance().PlayFromStart() to restart the playback.
  ```
  static std::shared_ptr<LambdaAVDecoderCallback> previewDecoderCallback = std::make_shared<LambdaAVDecoderCallback>(
      [](uint64_t pts) { Editor::GetInstance().OnPlay(pts); },
      [](CodecStatus status) {
          if (status == CodecStatus::END_OF_STREAM) {
              std::thread t([]() { Editor::GetInstance().PlayFromStart(); });
              t.detach();
          }
      });
  ```
  Process the playback event of the player and update the playback state. **pts** indicates the timestamp of the current frame, and **m_firstFrame** indicates a Boolean variable used to specify whether the frame is the first frame.
  - If the value of m_firstFrame is false, the frame is the first frame. In this case, the video format information is created and copied, and m_firstFrame is set to true.
  - Check whether the timestamp (pts) of the current frame is close to the end position of the video. If the value of pts plus 60000 is greater than or equal to the end position, the video is about to end. In this case, a new thread is started to restart the playback.
  ```
  void Editor::OnPlay(int64_t pts)
  {
      if (!m_firstFrame) {
          LOGI("Editor::OnPlay get VideoFormat");
          if (m_inVideoFormat) {
              OH_AVFormat_Destroy(m_inVideoFormat);
          }
          m_inVideoFormat = OH_AVFormat_Create();
          if (m_inVideoFormat && m_previewEngine) {
              OH_AVFormat_Copy(m_inVideoFormat, m_previewEngine->GetVideoFormat());
          }
  
          m_firstFrame = true;
      }
      if (m_timeline && (pts + END_POSITION_THRESHOLD_US) >= m_timeline->GetVideoEndPos()) {
          LOGI("Editor::OnPlay Trigger onPlay play from start. pts is %{public}ld, end pos is %{public}ld.", pts,
               m_timeline->GetVideoEndPos());
          std::thread t([this]() { PlayFromStart(); });
          t.detach();
      }
  }
  ```

#### Text Adding for the Video

#### When to Use

The user taps the button to display the text input panel, enters text, and taps the adding button. The text is displayed above the video preview area. The system renders the text as an image and then overlays it on the video as a sticker. The text can be moved with one finger as well as zoomed in or out and rotated with two fingers. The text shares the same gesture logic as stickers. Multiple text segments can be overlaid, and their hierarchy is determined by the order in which they are added.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/N0IO_H5sTSK2r6Q1PwTxCg/en-us_image_0000002795565016.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=B634A8075B2D83F71C92843BBAE2DB2A7040C6B8D45232A27E11EC373232B55E)

#### How to Implement

The text uses different rendering paths and the same data model for preview and export. During preview, the text is directly drawn by ArkUI. Before export, the text is rasterized into a PNG image and then composited by the rendering engine through the sticker/image asset pipeline. The following figure shows the call sequence (for preview and adding).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/LkD6RDK_SOC7k6_GGwPQpA/en-us_image_0000002795565018.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA8ACE272EE5DE4E961E36CE1D2616E5C621AECB68626E3757F9E51F02FB8EAE)

The following figure shows the call sequence for exporting the composite.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/HRsrF87GQTW5cnbncskWSQ/en-us_image_0000002824005063.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=87E46BD75DA44CAC6652810620CB2C95E1EDF3DC2D3004CF67E6E419BDA1CDB0)

#### How to Develop

1. Create a text input panel inputTextPanel, use the TextInput component to receive the text entered by the user, and tap the adding button to add the text inputText to the TextInputCanvas.
  ```
  @Builder
  inputTextPanel() {
    Column() {
      Row() {
        // Input box
        TextInput({ text: this.state.inputText, placeholder: $r('app.string.input_text') })
          .defaultFocus(true)
          .id('inputTextPanel')
          .onChange(value => this.state.inputText = value)
          .width('calc(70% - 16vp)')
          .height(40)
          .backgroundColor('#333333')
          .placeholderColor('#AAAAAA')
          .fontColor('#FFFFFF')
          .borderRadius(40)
          .padding({ left: 16 })
          .margin({ right: 10 })
  
        Button($r('app.string.add'))
          .width('calc(30% - 16vp)')
          .height(40)
          .backgroundColor('#333333')
          .fontColor('#FFFFFF')
          .borderRadius(40)
          .fontSize(16)
          .shadow({ radius: 4, color: '#00000033' })
          .hoverEffect(HoverEffect.Scale)
          .onClick(() => {
            this.state.isShowWordPanel = false;
            this.state.isFinish = true;
          })
      }
      .padding({
        left: 16,
        right: 16
      })
    }
    .visibility(this.state.isShowWordPanel ? Visibility.Visible : Visibility.None)
    .width('100%')
    .height(40)
    .offset({ y: 100 })
  }
  ```
  ```
  TextInputCanvas({
    inputText: this.state.inputText,
    isFinish: this.state.isFinish,
    maxWidth: this.getUIContext().px2vp(this.state.videoRect.width),
    setImageURI: (filepath: string, wordUri: string) => {
      this.state.imgUri = filepath;
      this.state.wordUri = wordUri;
      this.state.isWordFile = true;
      this.state.wordFilePaths.push(filepath);
    }
  }).offset({ y: -100 })
    .visibility(this.state.isShowWordPanel ? Visibility.Visible : Visibility.None);
  ```
2. Use the Canvas component to draw text and set the font size, style, and color of the text.
  ```
  Canvas(this.context)
    .width(this.canvasWidth)
    .height(this.canvasHeight)
    .onReady(() => {
      this.updateCanvasAndDraw();
    })
  ```
  ```
  updateCanvasAndDraw() {
    if (!this.context) {
      return;
    }
    const context = this.context;
    context.font = TEXT_FONT;
    context.fillStyle = '#FF5722'; // Text color
    context.textAlign = 'left';
    context.textBaseline = 'top';
  
    const maxCanvasWidth = this.getMaxCanvasWidth();
    const lines = this.wrapText(this.inputText, maxCanvasWidth);
    let maxLineWidth = 0;
    let lineHeight = 0;
    lines.forEach((line: string) => {
      const metrics = context.measureText(line);
      maxLineWidth = Math.max(maxLineWidth, metrics.width);
      lineHeight = Math.max(lineHeight, metrics.height);
    });
    this.canvasWidth = Math.max(CANVAS_PADDING * 2,
      Math.min(maxCanvasWidth, maxLineWidth + CANVAS_PADDING * 2));
    this.canvasHeight = Math.max(CANVAS_PADDING * 2,
      lines.length * lineHeight + CANVAS_PADDING * 2);
  
    context.clearRect(0, 0, this.canvasWidth, this.canvasHeight);
    lines.forEach((line: string, index: number) => {
      context.fillText(line, CANVAS_PADDING, CANVAS_PADDING + index * lineHeight);
    });
  }
  
  getMaxCanvasWidth(): number {
    const screenWidthPx = display.getDefaultDisplaySync().width;
    const screenWidthVp = this.getUIContext().px2vp(screenWidthPx);
    const limitWidth = this.maxWidth > 0 ? this.maxWidth : screenWidthVp;
    return Math.max(1, Math.min(limitWidth, screenWidthVp) - SCREEN_MARGIN);
  }
  
  wrapText(text: string, maxWidth: number): string[] {
    const lines: string[] = [];
    let currentLine = '';
    for (let i = 0; i < text.length; i++) {
      const char = text[i];
      if (char === '\n') {
        lines.push(currentLine);
        currentLine = '';
        continue;
      }
      const testLine = currentLine + char;
      if (this.context.measureText(testLine).width > maxWidth) {
        lines.push(currentLine);
        currentLine = char;
      } else {
        currentLine = testLine;
      }
    }
    if (currentLine) {
      lines.push(currentLine);
    }
    return lines;
  }
  ```
3. Use toDataURL() of the canvas to convert the drawn content into an image.
  ```
  // The canvas is converted to PixelMap and saved.
  async canvasToPixelMap() {
    if (!this.context) {
      return;
    }
    try {
      const dataUrl = this.context.toDataURL('image/png');
      // Parse base64 data
      const base64Data = dataUrl.split(',')[1]
      const buffer = await this.base64ToArrayBuffer(base64Data);
      let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
      // Obtain the system timestamp
      let timestamp = Date.now();
      const filePath = context.filesDir + '/canvas_image' + timestamp + '.png';
      // Write to file
      const file = await fileIo.open(filePath, fileIo.OpenMode.READ_WRITE | fileIo.OpenMode.CREATE);
      await fileIo.write(file.fd, buffer);
      await fileIo.close(file.fd);
      this.setImageURI(filePath, dataUrl);
    } catch (err) {
      Logger.error(`save fail, error code : ${err?.code}, message: ${err?.message}`);
    }
  }
  ```
4. Add a text image as a sticker to the preview screen of a video.
  ```
  // Draw the sticker
  @Monitor('state.imgUri')
  buildSticker() {
    // Cancel the previously selected status of the stickers
    this.state.stickers.forEach(sticker => sticker.isSelected = false);
    if (this.state.imgUri !== '') {
      let imageClass: TImageInfo = sdk.AddImage(this.state.imgUri, this.state.isWordFile);
      sdk.MoveImage(imageClass.imageId, this.getUIContext().vp2px(this.params.screenWidth as number) / 2,
        this.getUIContext().vp2px(this.params.screenHeight as number * 0.7) / 2);
      let newSticker = new Sticker(imageClass.imageId, this.state.isWordFile ? this.state.wordUri : this.state.imgUri,
        this.state.startOffsetX, this.state.startOffsetY, 1, 0, true, imageClass.width,
        imageClass.height, this.getUIContext().vp2px(this.params.screenWidth as number) / 2,
        this.getUIContext().vp2px(this.params.screenHeight as number * 0.7) / 2);
      this.state.stickers.push(newSticker);
      this.state.selectedStickerId = newSticker.id;
      this.state.imgUri = '';
      this.state.isWordFile = false;
    }
  }
  ```

#### Image Adding for the Video

#### When to Use

The user taps the button to select a single image from Gallery as a sticker and overlays it on the video. Stickers can be dragged with one finger as well as zoomed in or out and rotated with two fingers. The user can add multiple stickers, which are stacked in the order they are added. The sticker position is limited to the visible region of the video. Unnecessary stickers can be deleted.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/_y6MNH3BSbClxaY21X0fjg/en-us_image_0000002824005047.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=44D0D99613CF8791C5B2DD2774164618CAC423829F51EBC492981779E92887A6)

#### How to Implement

Images and text share the **ImageAsset** data structure and Node-API. The preview is overlaid by the **Image** component, and the exported content is synthesized by **IGLRenderEngine** and **ImageManager** on the GPU. The following figure shows the call sequence for adding and gestures during preview.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/mUYfX9CMQL-3GVCAXZbLZg/en-us_image_0000002795405082.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE9C97C5A647C4E114B4F42DD0CAB1E7D246D67D39E3061568C5980136AA96CD)

The following figure shows the call sequence for synthesizing the exported content.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/gHm0BWhKSLKCACQlgRgAdA/en-us_image_0000002824005051.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D6469C97AB8ED95B2A255CEFB0688305C72386BE22B616D4A29E4710ECAAD29)

Color space requirements are as follows:

- The rendering module directly supports images in the P3 and sRGB color spaces.
- For P3 images, ensure that OH_NativeBuffer carries OH_COLORSPACE_DISPLAY_P3_SRGB. Otherwise, the images need to be converted in advance.
- The color format of the output image is converted to the same as that of the video (BT.709 Limited Range).

#### How to Develop

1. Tap the button to open Gallery and select a single image.
  ```
  // Select the stickers
  selectImage() {
    if (this.state.isExporting) {
      return;
    }
    try {
      let options: photoAccessHelper.PhotoSelectOptions = {
        MIMEType: photoAccessHelper.PhotoViewMIMETypes.IMAGE_TYPE,
        isEditSupported: false,
        maxSelectNumber: 1,
        isPhotoTakingSupported: false,
        isSearchSupported: true,
        isOriginalSupported: true,
      };
      let photoPicker = new photoAccessHelper.PhotoViewPicker();
      photoPicker.select(options).then((selectResult: photoAccessHelper.PhotoSelectResult) => {
        if (selectResult.photoUris.length > 0) {
          const selectedUri = selectResult.photoUris[0];
          // URI, Trigger sticker addition
          this.state.imgUri = selectedUri;
        }
      })
        .catch((err: BusinessError) => {
          Logger.error(TAG, `Image selection failed: ${err.code}, ${err.message}`);
        });
    } catch (error) {
      let err: BusinessError = error as BusinessError;
      Logger.error(TAG, `Image selector error: ${err.code}, ${err.message}`);
    }
  }
  ```
2. Obtain the URI and FD of the image, and call AddImage() to send them to the backend.
  ```
  // Draw the sticker
  @Monitor('state.imgUri')
  buildSticker() {
    // Cancel the previously selected status of the stickers
    this.state.stickers.forEach(sticker => sticker.isSelected = false);
    if (this.state.imgUri !== '') {
      let imageClass: TImageInfo = sdk.AddImage(this.state.imgUri, this.state.isWordFile);
      sdk.MoveImage(imageClass.imageId, this.getUIContext().vp2px(this.params.screenWidth as number) / 2,
        this.getUIContext().vp2px(this.params.screenHeight as number * 0.7) / 2);
      let newSticker = new Sticker(imageClass.imageId, this.state.isWordFile ? this.state.wordUri : this.state.imgUri,
        this.state.startOffsetX, this.state.startOffsetY, 1, 0, true, imageClass.width,
        imageClass.height, this.getUIContext().vp2px(this.params.screenWidth as number) / 2,
        this.getUIContext().vp2px(this.params.screenHeight as number * 0.7) / 2);
      this.state.stickers.push(newSticker);
      this.state.selectedStickerId = newSticker.id;
      this.state.imgUri = '';
      this.state.isWordFile = false;
    }
  }
  ```
3. Add an image to the C++ backend. The backend returns the length, width, and ID of the image.
  ```
  std::tuple<std::string, int32_t, int32_t> Interface::AddImage(const std::string& path, bool isPath)
  {
      LOGI("Interface::AddImage. path=%{public}s.", path.c_str());
  
      if (path.empty()) {
          LOGE("Interface::AddImage. path is empty.");
          return {"", 0, 0};
      }
  
      std::string fullPath = path;
      if (!isPath) {
          fullPath = UriToPath(path);
          LOGI("Interface::AddImage. true path=%{public}s.", fullPath.c_str());
      }
  
      std::shared_ptr<Timeline> timeline = Editor::GetInstance().GetTimeline();
      if (timeline == nullptr) {
          LOGE("Interface::AddImage. timeline is nullptr.");
          return {"", 0, 0};
      }
  
      std::string imageId = timeline->AddImage(fullPath);
      if (imageId.empty()) {
          LOGE("Interface::AddImage. failed to add image.");
          return {"", 0, 0};
      }
  
      std::shared_ptr<ImageAsset> image = timeline->GetImage(imageId);
      if (image == nullptr) {
          LOGE("Interface::AddImage. image is nullptr.");
          return {"", 0, 0};
      }
  
      image->PrepareImageInfo();
      LOGI("Interface::AddImage. height=%{public}d, width = %{public}d.", image->GetHeight(), image->GetWidth());
      return {imageId, image->GetHeight(), image->GetWidth()};
  }
  ```
4. Initialize the sticker information and call the StickerManage component to print the sticker. The initial scale factor is 100%, and the layer increases in ascending order based on the addition sequence.
  ```
  // The main body of the sticker
  Image(this.sticker.uri)
    .objectFit(ImageFit.Contain)
    .width(this.getUIContext().px2vp(this.sticker.width))
    .height(this.getUIContext().px2vp(this.sticker.height))
    .position(
      { x: this.stickerX - this.getUIContext().px2vp(this.sticker.width / 2),
        y: this.stickerY - this.getUIContext().px2vp(this.sticker.height / 2) })
    .rotate({ angle: this.rotateEndAngle })
    .scale({ x: this.pinchValue, y: this.pinchValue, z: 1 })
    .stickerGestureGroup(this)
    .outline({
      width: 4,
      color: this.sticker.isSelected ? Color.White : 0x33EEEEEE,
      radius: 2
    })
    .onClick((event: ClickEvent) => {
      this.sticker.isSelected = true;
    })
    .zIndex(2)
    .visibility(this.remove ? Visibility.None : Visibility.Visible)
  ```
5. There are three types of sticker gesture operations: move (single-finger), zoom (two-finger), and rotate (two-finger). Each gesture has three states: start, update, and end. In the end state, the sticker's position, scale, and rotation angle are updated and sent to the backend.
  ```
  @Extend(Image)
  function stickerGestureGroup(stickerManage: StickerManage) {
    .gesture(GestureGroup(GestureMode.Exclusive,
      TapGesture({ count: 1 })
        .onAction((event: GestureEvent) => {
          if (event.fingerList?.[0]) {
            stickerManage.currentLocalX = event.fingerList?.[0]?.localX;
            stickerManage.currentLocalY = event.fingerList?.[0]?.localY;
            stickerManage.sticker.isSelected = !stickerManage.sticker.isSelected;
          }
        }),
      GestureGroup(GestureMode.Parallel,
        PanGesture({ fingers: 1 })
          .onActionStart((event: GestureEvent) => {
            stickerManage.panStart(event);
          })
          .onActionUpdate((event: GestureEvent) => {
            stickerManage.panUpdate(event);
          })
          .onActionEnd((event: GestureEvent) => {
            stickerManage.panEnd();
          })
          .onActionCancel(() => {
            stickerManage.panEnd();
          }),
  
        PinchGesture({ fingers: 2 })
          .onActionStart((event: GestureEvent) => {
            stickerManage.pinchStart(event);
          })
          .onActionUpdate((event: GestureEvent) => {
            stickerManage.pinchUpdate(event);
          })
          .onActionEnd((event: GestureEvent) => {
            stickerManage.pinchEnd();
          })
          .onActionCancel(() => {
          }),
        RotationGesture({ fingers: 2 })
          .onActionStart((event: GestureEvent) => {
            stickerManage.rotateStart();
          })
          .onActionUpdate((event: GestureEvent) => {
            stickerManage.rotateUpdate(event);
          })
          .onActionEnd((event: GestureEvent) => {
            stickerManage.rotateEnd();
          })
          .onActionCancel(() => {
            stickerManage.rotateEnd();
          })
      )
    ))
  }
  ```
6. Use the deleteSticker() method to delete a sticker by its ID.
  ```
  // Delete the specified sticker
  deleteSticker(id: string) {
    if (this.state.isExporting) {
      return;
    }
    this.state.stickers = this.state.stickers.filter(sticker => sticker.id !== id);
    if (this.state.selectedStickerId === id) {
      this.state.selectedStickerId = '';
      sdk.RemoveImage(id);
    }
  }
  ```

#### Background Music Adding for the Video

#### When to Use

In short video editing scenarios, users usually want to flexibly control the audio of a video. They can choose to retain or remove the original audio of the video, and add new background music. For example, the user can add a lively background music to a travel video and mute the original audio, or add a soothing background music while retaining the ambient sound. The user can select an audio file from the audio library. The music will be played immediately after being added. During export, the start point of the music is aligned with the video clipping point. If the music duration is longer than the video duration, the music is clipped. If the music duration is shorter than the video duration, the music is looped.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/NJSK-HZPQiC3xn2NDNo8Sg/en-us_image_0000002795405084.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=38750036D8CE6966543CBF1D3C7E9E6DE63514C8183EBD4CD8CE9DA00DC35A18)

#### How to Implement

The audio decoding module uses a two-layer engine architecture: The outer **AVDecoderEngine** holds two inner decoding engine instances, which are responsible for the decapsulation and decoding of the original audio and the background music. The original audio control and background music overlay capabilities are implemented through different APIs and data channels.

**Original audio control**

Different original audio control policies are used for preview and export:

- Preview: When the original audio is muted, only the volume of the audio renderer is set to 0, and the decoding task continues to run. When the original audio is restored, the audio progress is synchronized with the image, and the response is immediate.
- Export: When the original audio is removed, the audio decoding thread is not started, and the original audio decoding is skipped to reduce computing overhead. In addition, the original audio data is marked as muted during audio mixing to ensure that it is not mistakenly obtained.

**Background music overlay**

When adding background music, create an independent background music decoding engine (which decodes only the audio track and does not involve video processing). The lifecycle of the background music is closely related to the preview/export phase:

- Preview: Decoding is started immediately after the background music decoding engine is created. After receiving the EOS, the decoding output thread automatically seeks to the start position and continues decoding, implementing cyclic playback. When the background music is deleted, the background music decoding engine is stopped and destroyed.
- Export: The background music decoding engine is created in the export preparation phase. The decoding range of the background music is limited by setting the playback duration. When the decoding position exceeds the video clipping duration, frame sending is stopped.

**Data channel**

In the preview and export phases, audio data is transmitted through different output channels:

- Data channel for preview: The two audio channels are played separately through independent audio renderers without audio mixing. Finally, the system performs audio mixing and playback.
- Data channel for export: Both audio channels are sent to the format conversion and audio mixing process through callbacks. The processed PCM data is written into the buffer queue for the encoding engine to consume.

The following figure shows the preview timing (original audio control + background music overlay).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/A-6YkhwmS0iffH2E9ytA2A/en-us_image_0000002795565012.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=A0BB6D59323A62D765650340FFFA7080F05DB5DB6754CCCFA48D225ACDF5D61C)

The following figure shows the export timing (original audio control + background music overlay).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/lN-3eYKISXO966-nZOxGRw/en-us_image_0000002824005053.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=626F98E2EDEEE9181E7E964BEC26C959108BF27884DA07D1DF1A1181CE9EB6A7)

#### How to Develop

1. Tap the button to open the audio library and select different audios for replacement. Obtain the audio URI and FD, and pass them to the backend through sdk.SetBgAudio(audioUri, audioInfo.fd).
  ```
  // Select audio
  async audioPicker() {
    if (this.state.isExporting) {
      return;
    }
    try {
      let audioPicker = new picker.AudioViewPicker();
      audioPicker.select((err: BusinessError, audioSelectResult: string[]) => {
        if (err) {
          Logger.error(TAG,
            `AudioViewPicker.select failed with err: , code is ${err?.code}, message is ${err?.message}`);
          return;
        }
        if (audioSelectResult && audioSelectResult.length > 0) {
          const audioUri = audioSelectResult[0];
          this.getAudioInfo(audioUri).then(audioInfo => {
            this.state.selectedAudio = audioInfo;
            sdk.SetBgAudio(audioUri, audioInfo.fd);
          });
        }
      });
    } catch (error) {
      let err: BusinessError = error as BusinessError;
      Logger.error(TAG, `AudioViewPicker.select failed with err: , code is ${error.code}, message is ${error.message}`);
    }
  }
  ```
2. Add the audio to the preview decoding engine and set the background music on the C++ backend.
  ```
  void Interface::SetBgAudio(const std::string& path, int32_t fd)
  {
      LOGI("Interface::SetBgAudio. path=%{public}s.", path.c_str());
  
      if (fd < 0) {
          LOGE("Interface::SetBgAudio. invalid fd.");
          return;
      }
  
      std::string fullPath = UriToPath(path);
      LOGD("Interface::SetBgAudio. true path is %{public}s.", fullPath.c_str());
  
      std::shared_ptr<Timeline> timeline = Editor::GetInstance().GetTimeline();
      if (timeline == nullptr) {
          LOGE("Interface::SetBgAudio. timeline is nullptr.");
          close(fd);
          return;
      }
      timeline->SetBgAudio(fullPath);
  
      std::shared_ptr<IAVDecoderEngine> previewEngine = Editor::GetInstance().GetPreviewEngine();
      if (previewEngine == nullptr) {
          LOGE("Interface::SetBgAudio. decoderEngine is nullptr.");
          close(fd);
          return;
      }
      previewEngine->AddAudio(fd);
      LOGI("Interface::SetBgAudio. bgAudio fd is %{public}d", fd);
      Editor::GetInstance().TrackFd(fd);
  }
  ```
3. Add the music file to the decoding engine by calling AVDecoderEngine::AddAudio(int fd).
  ```
  int32_t AVDecoderEngine::AddAudio(int fd)
  {
      musicDecoderEngine_ = std::make_shared<AVDecoderEngineImpl>(fd, std::weak_ptr<AVDecodeCallback>{}, true);
      int32_t ret;
      if (avDataDuration_ != -1) {
          ret = musicDecoderEngine_->SetPlayDuration(avDataDuration_);
          CHECK_AND_RETURN_RET_LOG(ret == AV_OK, ret, "music decoder set duration failed");
      }
      ret = musicDecoderEngine_->Init();
      CHECK_AND_RETURN_RET_LOG(ret == AV_OK, ret, "music decoder init failed");
      if (isAvDecodingStarted_) {
          ret = musicDecoderEngine_->Start();
          CHECK_AND_RETURN_RET_LOG(ret == AV_OK, ret, "music decoder start failed");
          isMusicDecodingStarted_.store(true);
      }
      return AV_OK;
  }
  ```
4. Use UnsetBgAudio() to delete the background music.
  ```
  void Interface::UnsetBgAudio()
  {
      LOGI("Interface::UnsetBgAudio.");
  
      std::shared_ptr<Timeline> timeline = Editor::GetInstance().GetTimeline();
      if (timeline == nullptr) {
          LOGE("Interface::UnsetBgAudio. timeline is nullptr.");
          return;
      }
      timeline->UnsetBgAudio();
  
      std::shared_ptr<IAVDecoderEngine> previewEngine = Editor::GetInstance().GetPreviewEngine();
      if (previewEngine == nullptr) {
          LOGE("Interface::UnsetBgAudio. decoderEngine is nullptr.");
          return;
      }
      previewEngine->DeleteAudio(0);
  }
  ```

#### Audio Format Conversion and Mixing

#### When to Use

The source formats of the original audio and background music for a video are usually different. For example, the sampling rate may be 44100 Hz or 48000 Hz, and the number of audio channels may be mono or stereo. However, the encoder requires a unified PCM format as input. Therefore, during export, the two audio streams need to be separately resampled to a fixed sampling rate, and the bit depth and number of audio channels need to be converted. Then, the two audio streams are mixed into a stereo soundtrack as required, encoded into AAC, and written into an MP4 file.

Specifically, format conversion involves the following three steps:

- Resampling: Resample audio with different sampling rates to 44100 Hz. A polyphase filter-based resampling algorithm is used to ensure audio quality.
- Bit depth conversion: The resampler works in the floating-point domain. Therefore, conversion between 16-bit integers and floating-point numbers is required before and after resampling, and overflow protection is also required.
- Channel conversion: Convert audio with any number of channels to stereo (2 channels). For mono audio, duplicate the audio to two channels. For multi-channel audio, use the first two channels.

Audio mixing adds the PCM data of the original audio and the background music sample by sample after the formats are unified, performs saturation and truncation, and outputs the result.

#### How to Implement

In the export scenario, **AVDecoderEngine** functions as the central hub for audio processing. It receives two channels of decoded callback data, performs channel conversion, resampling, and audio mixing in sequence, and finally sends the processed data to the encoding engine through the buffer queue. The processing flow is as follows: decoding output > channel conversion > resampling > audio mixing > encoding input.

**Channel conversion**

Channel conversion is completed in the decoding output callback. The PCM data with any number of channels is converted into stereo (2-channel) data to ensure that the input format for subsequent resampling and audio mixing is consistent.

- Mono: Each sample is copied to the left and right channels.
- Stereo: Transparent transmission is directly performed without conversion.
- Multi-channel (>= 2): The first two channels are used as the left and right audio channels, and other channels are discarded.

**Resample**

Resampling is implemented based on the single-stage resampler of the polyphase filter and supports conversion from any sampling rate to 44100 Hz. The process is as follows:

1. Initialization: Create resampler instances for the original audio and background music, and specify the input/output sampling rate, number of channels, and quality parameters.
2. Sampling rate update: When the decoder callback notification reports the actual sampling rate, dynamically update the resampler parameters and recalculate the input frame length.
3. Block processing: For audio data of 40 ms at a sampling rate of 44100 Hz, the output frame length of the stereo channel is 3528 samples per second (44100 x 40 ms x 2 channels/1000).

**Bit depth conversion**

The resampler works in the floating-point domain, while the decoder output and encoder input are both 16-bit integers. Therefore, bit depth conversion is required before and after each resampling.

- Before input resampling: Map the 16-bit integer to the floating-point range of [-1.0, 1.0].
- After output resampling: Map the floating-point value back to a 16-bit integer. Before mapping, clip the value to a safe range slightly less than [-1.0, 1.0] to avoid overflow caused by floating-point precision.

**Audio mixing**

Audio mixing is performed after both audio channels have been resampled. Data is fetched from the resampled queue in units of the encoder's frame length (2048 samples) for mixing.

- When the original audio is removed, only the background music PCM data is output.
- When there is no background music, only the original audio PCM data is output.
- When both the original audio and background music exist, the data is added sample by sample, and the result is clipped to the INT16 range (saturation and clipping).

The mixed PCM data is written to the buffer queue. The encoding engine consumes the data, encodes it into AAC (44100 Hz, stereo, 96 Kbit/s), and encapsulates it into an MP4 file.

**Tail emptying**

When either decoder completes its task, wait until both decoders are done and then perform tail emptying. Zero-pad the residual data and send it to the resampler. Then, directly append the remaining data that is less than one frame after resampling to the audio mixing queue to ensure no data loss.

#### How to Develop

1. Prepare audio data and ensure that all audio data is in the same format. If the formats are inconsistent, perform format conversion and resampling.
  ```
  void OnAVDataReady(std::shared_ptr<PcmData> pcmData) override;
  void OnMusicDataReady(std::shared_ptr<PcmData> pcmData) override;
  void OnAVSamplingRateChanged(const int32_t samplingRate) override;
  void OnMusicSamplingRateChanged(const int32_t samplingRate) override;
  ```
2. Perform audio resampling to ensure that all audio data is aligned based on time. If the data lengths are inconsistent, padding or clipping is required.
  ```
  int32_t ProResampler::Process(const float *inBuffer, uint32_t inFrameSize, float *outBuffer, uint32_t outFrameSize)
  {
      CHECK_AND_RETURN_RET_LOG(state_ != nullptr, RESAMPLER_ERR_ALLOC_FAILED,
          "ProResampler Process: resampler is %{public}s", ErrCodeToString(RESAMPLER_ERR_ALLOC_FAILED).c_str());
  
      uint32_t expectedOutFrameSize = outFrameSize;
      std::vector<float> tmpOutBuf(expectedOutFrameSize * channels_, 0.0f);
      int32_t ret =
          SingleStagePolyphaseResamplerProcess(state_, inBuffer, &inFrameSize, tmpOutBuf.data(), &outFrameSize);
      CHECK_AND_RETURN_RET_LOG(ret == RESAMPLER_ERR_SUCCESS, ret, "ProResampler process failed with error %{public}s",
          ErrCodeToString(ret).c_str());
  
      if (outFrameSize > expectedOutFrameSize) {
          return RESAMPLER_ERR_OVERFLOW;
      }
  
      uint32_t fillSize = expectedOutFrameSize - outFrameSize;
      size_t outBufferSize = expectedOutFrameSize * channels_ * sizeof(float);
      errno_t err = memset_s(outBuffer, outBufferSize, 0, fillSize * channels_ * sizeof(float));
      if (err != EOK) {
          return RESAMPLER_ERR_OVERFLOW;
      }
  
      ret = memcpy_s(outBuffer + fillSize * channels_, outBufferSize - fillSize * channels_ * sizeof(float),
                     tmpOutBuf.data(), outFrameSize * channels_ * sizeof(float));
      if (ret != EOK) {
          return RESAMPLER_ERR_OVERFLOW;
      }
      return RESAMPLER_ERR_SUCCESS;
  }
  ```
3. Use AVDecoderEngine::MixAudioData() to perform audio mixing. If isAudioDataMute_ is set to true, only the PCM data of the background music is output after the original audio is removed. If musicDecoderEngine_ is null (nullptr), only the PCM data of the original audio is output when there is no background music. Otherwise, when the original audio and background music coexist, the data is added sample by sample, and the result is clipped to the INT16 range (saturation and clipping).
  ```
  void AVDecoderEngine::MixAudioData()
  {
      while ((isAudioDataMute_ || avDataQueueAfterResample_.size() >= CODEC_FRAME_LENGTH) &&
          (!musicDecoderEngine_ || musicDataQueueAfterResample_.size() >= CODEC_FRAME_LENGTH)) {
          // only use data from music data
          if (isAudioDataMute_) {
              mixDataQueue_.insert(mixDataQueue_.end(),
                  musicDataQueueAfterResample_.begin(), musicDataQueueAfterResample_.begin() + CODEC_FRAME_LENGTH);
              musicDataQueueAfterResample_.erase(musicDataQueueAfterResample_.begin(),
                  musicDataQueueAfterResample_.begin() + CODEC_FRAME_LENGTH);
              SendAudioData();
              continue;
          }
          // only use data from av data
          if (!musicDecoderEngine_) {
              mixDataQueue_.insert(mixDataQueue_.end(),
                  avDataQueueAfterResample_.begin(), avDataQueueAfterResample_.begin() + CODEC_FRAME_LENGTH);
              avDataQueueAfterResample_.erase(avDataQueueAfterResample_.begin(),
                  avDataQueueAfterResample_.begin() + CODEC_FRAME_LENGTH);
              SendAudioData();
              continue;
          }
          // mix data from av data and music data
          std::copy(avDataQueueAfterResample_.begin(), avDataQueueAfterResample_.begin() + CODEC_FRAME_LENGTH,
              avDataBuffer_.begin());
          avDataQueueAfterResample_.erase(avDataQueueAfterResample_.begin(),
              avDataQueueAfterResample_.begin() + CODEC_FRAME_LENGTH);
          std::copy(musicDataQueueAfterResample_.begin(), musicDataQueueAfterResample_.begin() + CODEC_FRAME_LENGTH,
              musicDataBuffer_.begin());
          musicDataQueueAfterResample_.erase(musicDataQueueAfterResample_.begin(),
              musicDataQueueAfterResample_.begin() + CODEC_FRAME_LENGTH);
  
          for (int32_t i = 0; i < CODEC_FRAME_LENGTH; ++i) {
              int32_t result = static_cast<int32_t>(avDataBuffer_[i]) + static_cast<int32_t>(musicDataBuffer_[i]);
              if (result > INT16_MAX) {
                  tempOutBuffer_[i] = INT16_MAX;
              } else if (result < INT16_MIN) {
                  tempOutBuffer_[i] = INT16_MIN;
              } else {
                  tempOutBuffer_[i] = static_cast<int16_t>(result);
              }
          }
          mixDataQueue_.insert(mixDataQueue_.end(), tempOutBuffer_.begin(), tempOutBuffer_.begin() + CODEC_FRAME_LENGTH);
          SendAudioData();
      }
  }
  ```
4. Use SendAudioData() to write the mixed PCM data to the buffer queue. The encoding engine consumes the data, encodes it into AAC (44100 Hz, stereo, 96 Kbit/s), and encapsulates it into an MP4 file.
  ```
  void AVDecoderEngine::SendAudioData()
  {
      while (mixDataQueue_.size() >= CODEC_FRAME_LENGTH) {
          std::shared_ptr<PcmData> pcmData = std::make_shared<PcmData>();
          pcmData->data.resize(CODEC_FRAME_SIZE);
          uint8_t *dest = pcmData->data.data();
          for (int32_t i = 0; i < CODEC_FRAME_LENGTH; ++i) {
              auto data = mixDataQueue_.front();
              mixDataQueue_.pop_front();
              memcpy_s(dest + i * sizeof(int16_t), sizeof(int16_t), &data, sizeof(int16_t));
          }
          pcmData->dataSize = CODEC_FRAME_SIZE;
          if (pcmBufferQueue_) {
              pcmBufferQueue_->Enqueue(pcmData);
          }
      }
  }
  ```

#### Video Resolution Adjustment

#### When to Use

The video resolution adjustment feature is used to control the output resolution when a video is reported. The maximum input resolution during video import is 4K. During video export, the output resolution is automatically adjusted and cannot be manually selected on the UI. The output resolution is fixed at 720p.

#### How to Implement

Adjust the encoder parameters and the geometric dimensions of the rendering output surface to ensure that the resolutions of the decoding, rendering, and encoding ends are consistent. In addition, bit rate adaptation needs to be implemented to dynamically adjust the bit rate based on the resolution and frame rate.

| Frame Rate | 720p Baseline Bit Rate |
| --- | --- |
| 30 fps | 1 Mbit/s |
| 60 fps | 1.4 Mbps |
| Others | The bit rate is scaled based on the resolution and frame rate, with a range of 0.8x to 1.5x, using 30 fps as the baseline. |

**Adjustment policy**

1. Read the width and height of the source video. If the rotation metadata is 90° or 270°, swap the width and height first.
2. If min(width, height) < 720, the output resolution is equal to the input resolution.
3. Otherwise, the short edge is fixed at 720, and the long edge is calculated based on the aspect ratio. The long edge is rounded to an even number (to meet the alignment requirements of some encoders).

**Rendering-side linkage:**

- Set OH_MD_KEY_WIDTH and OH_MD_KEY_HEIGHT by calling OH_AVFormat_SetIntValue.
- Set the buffer area width and height for the encoder input window.
- Call IGLRenderEngine::SetViewParams synchronously to set the width and height of the viewport for calculating the coordinates of the overlaid image.

#### How to Develop

1. Obtain the video resolution information. If the rotation metadata is 90° or 270°, swap the width and height first.
  ```
  uint32_t inputWidth;
  uint32_t inputHeight;
  if (mainVideo->GetRotation() == ROTATION_90 || mainVideo->GetRotation() == ROTATION_270) {
      inputWidth = mainVideo->GetHeight();
      inputHeight = mainVideo->GetWidth();
  } else {
      inputWidth = mainVideo->GetWidth();
      inputHeight = mainVideo->GetHeight();
  }
  LOGI("Editor::PrepareExportEngine input video width is %{public}d, height is %{public}d", inputWidth, inputHeight);
  ```
2. Determine whether scaling is required.
  ```
  if (std::min(inputHeight, inputWidth) < LIMIT_PIX) {
      outputWidth = inputWidth;
      outputHeight = inputHeight;
      LOGI("Editor::PrepareExportEngine use original resolution.");
  } else {
      std::tie(outputWidth, outputHeight) = ConvertToLimit(inputWidth, inputHeight, LIMIT_PIX);
      LOGI("Editor::PrepareExportEngine convert resolution to 720P.");
  }
  ```
3. If min(width, height) < 720, the output resolution is equal to the input resolution. Otherwise, the short edge is fixed at 720, and the long edge is calculated based on the aspect ratio. The long edge is rounded to an even number (to meet the alignment requirements of some encoders).
  ```
  std::pair<uint32_t, uint32_t> ConvertToLimit(uint32_t inputWidth, uint32_t inputHeight, uint32_t limitPix)
  {
      if (inputWidth == 0 || inputHeight == 0 || limitPix == 0) {
          LOGE("input invalid");
          return {0, 0};
      }
      
      float aspectRatio = static_cast<float>(inputWidth) / inputHeight;
      uint32_t shortSide = limitPix;
      uint32_t longSide;
      
      if (inputHeight < inputWidth) {
          longSide = static_cast<uint32_t>(std::round(aspectRatio * shortSide));
      } else {
          longSide = static_cast<uint32_t>(std::round(shortSide / aspectRatio));
      }
      
      const uint32_t evenAlignment = 2;
      if (longSide % evenAlignment != 0) {
          longSide += 1;
      }
          
      if (inputWidth > inputHeight) {
          return {longSide, shortSide};
      } else {
          return {shortSide, longSide};
      }
  }
  ```
4. Set the output resolution.
  ```
  CHECK_AND_RETURN_RET_LOG(OH_AVFormat_SetIntValue(exportFormat, OH_MD_KEY_WIDTH, static_cast<int>(outputWidth)),
                           VEditorStatus::STATUS_ERROR, "ConfigExportFormat failed");
  CHECK_AND_RETURN_RET_LOG(OH_AVFormat_SetIntValue(exportFormat, OH_MD_KEY_HEIGHT, static_cast<int>(outputHeight)),
                           VEditorStatus::STATUS_ERROR, "ConfigExportFormat failed");
  ```
5. Calculate the bit rate based on the resolution.
  ```
  VEditorStatus Editor::CalculateBitrate(int64_t& bitrate, uint32_t outputWidth, uint32_t outputHeight, double framerate)
  {
      const int pix720 = 921600;
      const int pix1080 = 2574720;
      const int pix1440 = 3684400;
      const int pix4k = 8294400;
      const int bit720 = 1400000;
      const int bit1080 = 2600000;
      const int bit1440 = 4900000;
      const int bit4k = 5600000;
      
      double scaleRate = 1.0;
      const double baseFR = 30.0;
      
      int pixOut = outputHeight * outputWidth;
      if (pixOut <= pix720) {
          scaleRate = static_cast<double>(pixOut) / pix720;
          scaleRate = scaleRate * (framerate / baseFR);
          bitrate = static_cast<int64_t>(bit720 * scaleRate);
      } else if (pixOut <= pix1080) {
          scaleRate = static_cast<double>(pixOut) / pix1080;
          scaleRate = scaleRate * (framerate / baseFR);
          bitrate = static_cast<int64_t>(bit1080 * scaleRate);
      } else if (pixOut <= pix1440) {
          scaleRate = static_cast<double>(pixOut) / pix1440;
          scaleRate = scaleRate * (framerate / baseFR);
          bitrate = static_cast<int64_t>(bit1440 * scaleRate);
      } else if (pixOut <= pix4k) {
          scaleRate = static_cast<double>(pixOut) / pix4k;
          scaleRate = scaleRate * (framerate / baseFR);
          bitrate = static_cast<int64_t>(bit4k * scaleRate);
      } else {
          LOGE("Resolution is bigger than 4k");
          return VEditorStatus::STATUS_ERROR;
      }
      LOGI("Editor out video FrameRate:%{public}f,BitRate:%{public}lld", framerate, static_cast<long long>(bitrate));
      return VEditorStatus::STATUS_OK;
  }
  ```

#### Video Format Transcoding

#### When to Use

The video format transcoding feature converts the original video into the standard output format. The system encodes the video in H.265 format, encodes the audio in AAC format, encapsulates the video and audio into the MP4 format, and sets appropriate parameters such as the color space and bit rate. When the user imports an MP4 or standard stream MKV video from Gallery for editing, if the imported format is not supported, a message is displayed indicating that the format is not supported.

#### How to Implement

Transcoding runs through the entire link of decapsulation, decoding, HDR processing (optional), rendering and compositing, encoding, and encapsulation, and is one of the core capabilities of the export pipeline.

**Input support:**

- Container: MP4 and MKV (standard stream).
- Video encoding: The decapsulator reads the track information and creates the corresponding decoder by calling OH_VideoDecoder_CreateByMime.
- HDR material: (optional) perform HDR-to-SDR conversion using VideoProcess before rendering.

**Color space conversion (Render module)**

| Direction | Description |
| --- | --- |
| Video input | Four combinations of BT.601/BT.709 full range and limited range (**SetInVideoFormat**) |
| Video output | The rendering engine outputs BT.709 limited range. |

**Rotation processing:**

- The rotation metadata of the source video is set before the first frame using SET_TRANSFORM of the input surface. The rendering engine processes the rotation information.
- Set OH_MD_KEY_ROTATION to 0 during encapsulation to prevent the player from performing secondary rotation.

**Output specifications:**

- Video coding: HEVC
- Audio encoding: AAC
- Container: MP4

#### How to Develop

1. Set video encoding parameters.
  ```
  CHECK_AND_RETURN_RET_LOG(OH_AVFormat_Copy(exportFormat, m_inVideoFormat), VEditorStatus::STATUS_ERROR,
                           "ConfigExportFormat failed");
  CHECK_AND_RETURN_RET_LOG(OH_AVFormat_SetStringValue(exportFormat, OH_MD_KEY_CODEC_MIME, "video/hevc"),
                           VEditorStatus::STATUS_ERROR, "ConfigExportFormat failed");
  CHECK_AND_RETURN_RET_LOG(OH_AVFormat_SetIntValue(exportFormat, OH_MD_KEY_WIDTH, static_cast<int>(outputWidth)),
                           VEditorStatus::STATUS_ERROR, "ConfigExportFormat failed");
  CHECK_AND_RETURN_RET_LOG(OH_AVFormat_SetIntValue(exportFormat, OH_MD_KEY_HEIGHT, static_cast<int>(outputHeight)),
                           VEditorStatus::STATUS_ERROR, "ConfigExportFormat failed");
  CHECK_AND_RETURN_RET_LOG(OH_AVFormat_SetIntValue(exportFormat, OH_MD_KEY_ROTATION, 0), VEditorStatus::STATUS_ERROR,
                           "ConfigExportFormat failed");
  CHECK_AND_RETURN_RET_LOG(
      OH_AVFormat_SetIntValue(exportFormat, OH_MD_KEY_COLOR_PRIMARIES, OH_ColorPrimary::COLOR_PRIMARY_BT709),
      VEditorStatus::STATUS_ERROR, "ConfigExportFormat failed");
  CHECK_AND_RETURN_RET_LOG(OH_AVFormat_SetIntValue(exportFormat, OH_MD_KEY_MATRIX_COEFFICIENTS,
                                                   OH_MatrixCoefficient::MATRIX_COEFFICIENT_BT709),
                           VEditorStatus::STATUS_ERROR, "ConfigExportFormat failed");
  CHECK_AND_RETURN_RET_LOG(OH_AVFormat_SetIntValue(exportFormat, OH_MD_KEY_TRANSFER_CHARACTERISTICS,
                                                   OH_TransferCharacteristic::TRANSFER_CHARACTERISTIC_BT709),
                           VEditorStatus::STATUS_ERROR, "ConfigExportFormat failed");
  CHECK_AND_RETURN_RET_LOG(OH_AVFormat_SetIntValue(exportFormat, OH_MD_KEY_RANGE_FLAG, false),
                           VEditorStatus::STATUS_ERROR, "ConfigExportFormat failed");
  ```
2. Set audio encoding parameters.
  ```
  OH_AVFormat_SetIntValue(encodeParam.audioTrunkFormat, OH_MD_KEY_AUD_SAMPLE_RATE, DEFAULT_AUDIO_SAMPLE_RATE);
  OH_AVFormat_SetIntValue(encodeParam.audioTrunkFormat, OH_MD_KEY_AUDIO_SAMPLE_FORMAT,
                          OH_BitsPerSample::SAMPLE_S16LE);
  OH_AVFormat_SetIntValue(encodeParam.audioTrunkFormat, OH_MD_KEY_AUD_CHANNEL_COUNT, DEFAULT_AUDIO_CHANNEL_COUNT);
  OH_AVFormat_SetLongValue(encodeParam.audioTrunkFormat, OH_MD_KEY_CHANNEL_LAYOUT,
                           OH_AudioChannelLayout::CH_LAYOUT_STEREO);
  OH_AVFormat_SetStringValue(encodeParam.audioTrunkFormat, OH_MD_KEY_CODEC_MIME, OH_AVCODEC_MIMETYPE_AUDIO_AAC);
  OH_AVFormat_SetLongValue(encodeParam.audioTrunkFormat, OH_MD_KEY_BITRATE, DEFAULT_AUDIO_BITRATE);
  ```
3. Creates an encoding engine.
  ```
  // Create decoder for export
  std::shared_ptr<IAVDecoderEngine> decoderEngine = IAVDecoderEngine::Create(fdVideo, exportDecoderCallback);
  if (!decoderEngine) {
      LOGE("Editor::PrepareExportEngine Create export decoder engine failed.");
      return VEditorStatus::STATUS_ERROR;
  }
  
  int32_t status = decoderEngine->SetVideoOutputWindow(m_renderEngine->GetInSurface());
  if (status == AVError::AV_ERROR) {
      LOGE("Editor::PrepareExportEngine Set decoder output window failed.");
      return VEditorStatus::STATUS_ERROR;
  }
  
  decoderEngine->SetHighPerformance(true);
  status = decoderEngine->Init();
  if (status == AVError::AV_ERROR) {
      LOGE("Editor::PrepareExportEngine Init decoder failed.");
      return VEditorStatus::STATUS_ERROR;
  }
  ```
4. Start the encoding engine.
  ```
  status = m_encoderEngine->Start();
  if (status == AVError::AV_ERROR) {
      LOGE("Editor::Export encoder engine start failed.");
      return VEditorStatus::STATUS_ERROR;
  }
  ```

#### Video Clipping

#### When to Use

The video clipping feature allows users to clip the video duration by dragging the handles. Drag the left handle to set the length of the video to be clipped from the beginning, and drag the right handle to set the length of the video to be clipped from the end. During preview, the video is played cyclically from the clipping start point to the clipping end point. During export, the video is exported from the clipping start point to the clipping end point.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/GtqduTUURTecJukr3cb_mg/en-us_image_0000002823965069.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=67408C382A9EDD889D2F827A028E9D188FA363DB1EDAB2214257D625F6F4FA50)

#### How to Implement

The clipping feature uses the real-time preview design. The frontend calculates the start point and end point of video clipping through gesture drag events, and then calls the backend API to set the clipping parameters **trimIn** and **trimOut**. The backend updates the start position (**startPos**) and end position (**endPos**) of the video asset based on the clipping parameters. During preview, the video is played from **startPos** and loops when it reaches **endPos**.

#### How to Develop

1. Define the layout of the video clipping page, including the front global handle, middle border, and rear global handle.
  ```
  Row() {
    // Front global handle
    Row() {
      Row()
        .margin({ left: HANDLER_WIDTH })
        .height(60)
        .width('100%')
        .backgroundColor(0xA0000000)
    }
    .layoutWeight(1)
    .height(60)
  
    Row() {
      Blank()
        .width(3)
        .height(24.8)
        .backgroundColor(Color.Black)
        .borderRadius(3)
    }
    .height(60)
    .width(HANDLER_WIDTH)
    .backgroundColor(Color.White)
    .borderRadius({ topLeft: 8, bottomLeft: 8 })
    .direction(Direction.Ltr)
    .handler(this, true)
  }.width(this.state.trimIn + HANDLER_WIDTH)
  .margin({ left: HANDLER_WIDTH })
  .direction(Direction.Ltr)
  ```
2. During video clipping, listen for and process interaction events related to gesture dragging, including dragStart(), dragMoving(), and dragEnd(). After the dragging ends, pass the clipping parameters curTrimInValue and curTrimOutValue to the backend through SetTrim().
  ```
  // Drag and drop start
  dragStart(isLeft: boolean, windowX: number) {
    sdk.Pause();
    this.state.isDragMoving = true;
    this.state.dragLeft = isLeft;
    this.state.dragTrimValue = isLeft ? this.state.trimIn : this.state.trimOut;
    this.state.dragStartPos = windowX;
    this.changeTrimType(isLeft);
    this.state.curDuration = this.state.newDuration - this.state.curTrimInValue - this.state.curTrimOutValue;
  }
  
  // Change position to time
  toTime(vp: number, roundValue = true): number {
    return roundValue ? Math.round(vp) : vp;
  }
  
  // Minimum trim length in pixels, ensuring the selected segment is at least 1 second
  minTrimPixelValue(): number {
    if (this.state.duration <= 0 || this.state.newDuration <= 0) {
      return MIN_TRIM_VALUE;
    }
    const minOneSecondPixels = (US_PER_SECOND / this.state.newDuration) * this.state.duration;
    return Math.max(MIN_TRIM_VALUE, minOneSecondPixels + 1);
  }
  
  // Dragging in progress
  dragMoving(windowX: number) {
    this.state.isSeekMoving = true;
    sdk.Pause();
    let deltaX = windowX - this.state.dragStartPos;
    let minTrimPixels = this.minTrimPixelValue();
    if (this.state.dragLeft) {
      let newTrimin = this.state.dragTrimValue + this.toTime(deltaX);
      let maxValue = Math.max(0, this.state.duration - this.state.trimOut - minTrimPixels);
      newTrimin = newTrimin < 0 ? 0 : (newTrimin > maxValue ? maxValue : newTrimin);
      this.state.trimIn = newTrimin;
      this.state.curTrimInValue = (newTrimin / this.state.duration) * this.state.newDuration;
      this.state.curDuration = this.state.newDuration - this.state.curTrimInValue - this.state.curTrimOutValue;
    } else {
      let newTrimOut = this.state.dragTrimValue - this.toTime(deltaX);
      let maxValue = Math.max(0, this.state.duration - this.state.trimIn - minTrimPixels);
      newTrimOut = newTrimOut < 0 ? 0 : (newTrimOut > maxValue ? maxValue : newTrimOut);
      this.state.trimOut = newTrimOut;
      this.state.curTrimOutValue = (newTrimOut / this.state.duration) * this.state.newDuration;
      this.state.curDuration = this.state.newDuration - this.state.curTrimInValue - this.state.curTrimOutValue;
    }
  }
  
  // Drag operation completed
  dragEnd() {
    this.state.isSeekMoving = false;
    this.state.isDragMoving = false;
    this.report(this.state.trimType, true);
    sdk.SetTrim(this.state.curTrimInValue, this.state.curTrimOutValue);
    sdk.PlayFromStart();
    this.state.curDuration = this.state.newDuration - this.state.curTrimInValue - this.state.curTrimOutValue;
  }
  ```
3. Set the parameters in the C++ backend to clip the video.
  ```
  void Interface::SetTrim(uint64_t trimIn, uint64_t trimOut)
  {
      LOGI("Interface::SetTrim. TrimIn %{public}lu, TrimOut %{public}lu", trimIn, trimOut);
      
      std::shared_ptr<Timeline> timeline = Editor::GetInstance().GetTimeline();
      if (!timeline) {
          LOGE("Interface::SetTrim. timeline is nullptr.");
          return;
      }
  
      std::shared_ptr<VideoAsset> mainVideo = timeline->GetMainVideo();
      if (!mainVideo) {
          LOGE("Interface::SetTrim. mainVideo is nullptr");
          return;
      }
  
      mainVideo->SetTrim(trimIn, trimOut);
  }
  ```

#### Edited Video Saving and Exporting

#### When to Use

The video saving and exporting feature is the final output phase of Video Editor. After completing all editing operations, the user taps the "Finish" button to trigger the export process. A semi-transparent mask and a progress bar are displayed on the screen, and the video, original audio, and background music playback are paused. The system then combines all the editing effects (such as stickers, text, background music, and clipping) into a new video file and saves it to the system album.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/bWhgO9uBSq6aJskvoPAEAw/en-us_image_0000002795565024.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8F1916F1B698CE98603EB2F7357489EC32289C8546A62AC25561FA46E6EEBE7)

#### How to Implement

Export is the phase with the largest amount of computation in the preview and export pipelines. It involves the creation, connection, and lifecycle management of the rendering engine and encoding/decoding engine. The engine creation sequence (dependency) is as follows:

1. Rendering engine: There is no prerequisite dependency. You can pre-create IGLRenderEngine::Create() before the user taps the export button.
2. Decoding engine: The rendering engine GetInSurface() is used as the video output window.
3. Encoding engine: After initialization, GetVideoInputWindow() is provided as the output surface of the rendering engine.

Therefore, the configuration sequence in **PrepareExportEngine** is as follows: Render (Create + SetViewParams + SetOutSurface + SetInVideoFormat) > Encoder (Init + GetVideoInputWindow) > Decoder (SetVideoOutputWindow + Init + AddAudio + AddImage). The following figure shows the call sequence (export triggered by the user).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/tRkXpBxHRSu-_zF12bhRQQ/en-us_image_0000002795565010.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=76918B10787FA1608A5BD9B79136AB5AD108B809CEF0F71B305FFB6D9A13B20E)

The following figure shows the call sequence (**PrepareExportEngine** preconfigured).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/6PeYSoXcTgmjtk5LBYzZuw/en-us_image_0000002823965073.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5B0621C788CC0F11731C771A717954CC62F3F638062A108EFF5F7FE53797C88)

**Startup sequence**: Render > Encoder > Decoder (different from the configuration creation sequence; during startup, the downstream is ready before the upstream sends frames.)

**Progress and end notification:**

- Export at the Node-API layer registers napi_threadsafe_function. In the decoding/encoding callback, OnExport(pts) calculates the progress and calls back the UI (filtering out invalid values greater than 100%).
- The end of the export is determined by comparing the number of decoded frames with the number of encoded frames. SendEOS must be called in an independent thread to avoid deadlock caused by direct calling in the encoder callback.
- When the export is performed without clipping, the decoder End of Stream (EOS) callback is used to determine the actual number of frames, preventing the system from freezing due to mismatch between the PTS of the last frame and duration.

**File saving:**

1. The exported file is written to the app sandbox path: cacheDir/merge_{timestamp}.mp4.
2. After receiving the end callback, the UI calls showAssetsCreationDialog of phAccessHelper to push the file to Gallery (the ohos.permission.WRITE_MEDIA permission is required).
3. Call sdk.DestroyEditor() to release engine resources.

#### How to Develop

1. Tap the export button to trigger the export process and display the export progress exportProgress.
  ```
  Button($r('app.string.completed'))
    .width(80)
    .height(40)
    .backgroundColor('#007DFF')
    .offset({
      x: -36,
      y: -5
    })
    .borderRadius(40)
    .type(ButtonType.Normal)
    .onClick(() => {
      this.state.exportProgress = 0;
      this.state.isExporting = true;
      this.outputFilePath = `${this.getUIContext()?.getHostContext()?.cacheDir}/merge_${new Date().getTime()}.mp4`;
      sdk.Export(this.outputFilePath,
        (progress: number) => {
          this.state.isExporting = true;
          this.state.exportProgress = progress;
          // Export will be completed when the progress reaches 100%.
        }, this.completeCallback()).catch((error: BusinessError) => {
        this.state.isExporting = false;
        Logger.error(TAG, `Export failed, code is ${error.code}, message is ${error.message}`);
      });
    })
    .enabled(!this.state.isExporting) // Exporting is currently disabled.
  ```
  During the export, a semi-transparent black background is displayed to prevent lower-layer interaction. The **Progress** component is used to display the current export progress.
  ```
  @Builder
  ExportMaskLayer() {
    if (this.state.isExporting) {
      Stack() {
        // Translucent black background, preventing interaction at the lower level
        Column()
          .width('100%')
          .height('100%')
          .backgroundColor('rgba(0, 0, 0, 0.7)')
          .onClick(() => {
          }) // Prevent click-through
  
        // Progress display
        Column() {
          Text($r('app.string.export_video'))
            .fontSize(18)
            .fontColor(Color.White)
            .margin({ bottom: 20 })
          Progress({
            value: Math.min(this.state.exportProgress, 100),
            total: 100,
            type: ProgressType.Linear
          })
            .width(300)
            .height(8)
            .color('#007AFF')
          Text(`${this.state.exportProgress}%`)
            .fontSize(24)
            .fontWeight(FontWeight.Bold)
            .fontColor(Color.White)
            .margin({ top: 20 })
        }
      }
      .zIndex(10) // The highest level
      .width('100%')
      .height('100%')
    }
  }
  ```
2. Prepare the export engine in the C++ backend.
  ```
  VEditorStatus Editor::PrepareExportEngine(std::string savePath)
  {
      LOGI("Editor::PrepareExportEngine");
      if (m_isExportReady) {
          LOGI("Editor::PrepareExportEngine already prepared");
          return VEditorStatus::STATUS_OK;
      }
      isDecoderStopped = false;
      decoderFrameCount = 0;
      encoderFrameCount = 0;
      if (!m_inVideoFormat) {
          LOGE("Editor::PrepareExportEngine export format is nullptr.");
          return VEditorStatus::STATUS_ERROR;
      }
      
      std::shared_ptr<VideoAsset> mainVideo = m_timeline->GetMainVideo();
      if (!mainVideo) {
          LOGE("Editor::PrepareExportEngine no main video.");
          return VEditorStatus::STATUS_ERROR;
      }
         
      if (CreateDecoder(mainVideo) != VEditorStatus::STATUS_OK) {
          return VEditorStatus::STATUS_ERROR;
      }
      
      uint32_t outputWidth;
      uint32_t outputHeight;
      CalculateOutputResolution(mainVideo, outputWidth, outputHeight);
          
      if (CreateEncoder(savePath, outputWidth, outputHeight) != VEditorStatus::STATUS_OK) {
          return VEditorStatus::STATUS_ERROR;
      }
   
      if (ConfigureRender() != VEditorStatus::STATUS_OK) {
          return VEditorStatus::STATUS_ERROR;
      }
  
      if (ConfigureAudioBufferQueue() != VEditorStatus::STATUS_OK) {
          return VEditorStatus::STATUS_ERROR;
      }
      
      m_isExportReady = true;
      return VEditorStatus::STATUS_OK;
  }
  ```
3. Call Editor::Export() to start the export, including starting the rendering engine, encoding engine, and decoding engine.
  ```
  VEditorStatus Editor::Export()
  {
      LOGI("Editor::Export.");
      if (!m_isExportReady) {
          LOGE("Editor::Export export is not ready");
          return VEditorStatus::STATUS_ERROR;
      }
      
      LOGI("Editor::Export render engine start.");
      if (!m_renderEngine) {
          LOGE("Editor::Export m_renderEngine is nullptr");
          return VEditorStatus::STATUS_ERROR;
      }
      int32_t status = m_renderEngine->Start();
      if (status == AVError::AV_ERROR) {
          LOGE("Editor::Export render engine start failed.");
          return VEditorStatus::STATUS_ERROR;
      }
      
      LOGI("Editor::Export encoder engine start.");
      if (!m_encoderEngine) {
          LOGE("Editor::Export m_encoderEngine is nullptr");
          return VEditorStatus::STATUS_ERROR;
      }
      status = m_encoderEngine->Start();
      if (status == AVError::AV_ERROR) {
          LOGE("Editor::Export encoder engine start failed.");
          return VEditorStatus::STATUS_ERROR;
      }
      return StartExportEngine();
  }
  ```
4. Notify the frontend to refresh the export progress. Check whether the video export is complete. If the conditions are met, send an EOS signal to stop the export engine and invoke the callback function.
  ```
  void Editor::OnExport(int64_t pts)
  {
      auto mainVideo = m_timeline->GetMainVideo();
      if (!mainVideo) {
          LOGE("Editor::OnExport main video is nullptr.");
          return;
      }
      auto duration = mainVideo->GetDuration();
      LOGD("Editor::OnExport pts is %{public}ld, duration is %{public}ld.", pts, duration);
      float progress = static_cast<float>(pts) / static_cast<float>(duration);
      if (m_exportSendProgress && progress > m_progress + 0.01f) {
          m_progress = progress;
          LOGD("Editor::OnExport progress is %{public}f.", progress);
          napi_call_threadsafe_function(m_exportSendProgress, &m_progress, napi_tsfn_nonblocking);
      }
      
      if (isDecoderStopped && encoderFrameCount + EOS_BUFFER_FRAMES >= decoderFrameCount) {
          LOGI("Editor::OnExport decoder stopped and encoder received enough frames %{public}zu. Encoder pts is "
               "%{public}ld", encoderFrameCount.load(), pts);
          NotifyExportFinished();
      }
  }
  ```
5. Save the video file to the album by calling showAssetsCreationDialog.
  ```
  // Save video
  async saveFile() {
    try {
      let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
      let phAccessHelper = photoAccessHelper.getPhotoAccessHelper(context);
      let srcFileUris: string[] = [this.outputFilePath];
      let photoCreationConfigs: photoAccessHelper.PhotoCreationConfig[] = [
        {
          title: `VID_${new Date().getTime()}`,
          fileNameExtension: 'mp4',
          photoType: photoAccessHelper.PhotoType.VIDEO,
          subtype: photoAccessHelper.PhotoSubtype.DEFAULT,
        }
      ];
      let desFileUris: string[] = await phAccessHelper.showAssetsCreationDialog(srcFileUris, photoCreationConfigs);
      if (!desFileUris || desFileUris.length === 0) {
        Logger.error(TAG, 'saveFile failed: user cancelled or no URI returned');
        return;
      }
      let srcFile = fs.openSync(this.outputFilePath, fs.OpenMode.READ_ONLY);
      let desFile = fs.openSync(desFileUris[0], fs.OpenMode.WRITE_ONLY);
      fs.copyFileSync(srcFile.fd, desFile.fd);
      fs.closeSync(srcFile);
      fs.closeSync(desFile);
    } catch (error) {
      Logger.error(TAG, `saveFile failed, code is ${error.code}, message is ${error.message}`);
    } finally {
      try {
        fs.unlink(this.outputFilePath);
      } catch (error) {
        Logger.error(TAG, `unlink failed, code is ${error.code}, message is ${error.message}`);
      }
    }
  }
  ```
6. After the export process is complete, call DestroyEditor() to release engine resources and delete the file path and corresponding files in the app sandbox directory.
  ```
  // Exit the program directly after the export is completed.
  private completeCallback(): CallableFunction {
    clearInterval(this.state.exportInterval);
    return () => {
      this.state.isExporting = false;
      this.saveFile()
        .then(() => {
          sdk.DestroyEditor();
          //Delete the text and images in the application sandbox directory
          if (this.state.wordFilePaths.length > 0) {
            this.state.wordFilePaths.forEach(file => {
              try {
                fs.unlink(file);
                Logger.info('delete success!')
              } catch (err) {
                Logger.error(TAG, `delete failed, code is ${err?.code}, message is ${err?.message}`);
              }
            })
          }
          this.getUIContext().getRouter().replaceUrl({ url: 'pages/Index' });
        });
    }
  }
  ```

#### Sample Code

- Lightweight Video Editing
