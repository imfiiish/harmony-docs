---
title: "Creating an Asynchronous Thread for AVTranscoder Video Transcoding (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avtranscoder-practice
fileName: avtranscoder-practice
lang: en
section: "Guides and API references > Guides > Media > Media Kit > Media Development (ArkTS) > Video Transcoding"
updated: "2026-12-02 11:48:01"
---
# Creating an Asynchronous Thread for AVTranscoder Video Transcoding (ArkTS)

During development, applications often create asynchronous threads to perform video transcoding tasks to meet various requirements, including:

- Saving storage space
  High-definition video files typically consume a significant amount of storage space, with just a few minutes of video potentially occupying several GB. Video compression can significantly reduce file size, thereby saving storage space.
- Improving device compatibility
  Different devices support various video formats for playback. Video transcoding can convert the source video format into commonly supported formats, meeting the playback needs of different devices and therefore enhancing the compatibility of video files across devices.

#### Basic Concepts

The bit rate and resolution (width × height) of a video are two key factors that affect video quality and file size. Their relationship is not a simple linear correspondence but is influenced by multiple factors, including encoding efficiency and content complexity.

- **Basic concepts of bit rate and resolution (width × height)**
  - Bit rate: amount of data in the video stream per unit of time (measured in kbit/s or Mbit/s). 1 Mbit/s = 1,000,000 bit/s (1,000,000 bits per second).
    A higher bit rate means more data is transmitted per unit of time, potentially resulting in higher quality but also larger file sizes.
  - Resolution: number of pixels in the video frame (for example, 1920 × 1080).
    A higher resolution means more pixels, resulting in clearer details but also requiring more data to process.
- **Relationship between the bit rate and resolution**
  - Intuitive relationship
    Given the same encoding efficiency and content complexity, a higher resolution requires a higher bit rate to maintain quality. If the allocated bit rate is insufficient, the encoder compresses the data (for example, by discarding details or increasing block effects) to reduce the data volume.
  - Formula reference (rule of thumb):
    - The bit rate is proportional to the product of resolution width, resolution height, frame rate, and complexity coefficient.
    - The complexity coefficient is related to the dynamic nature of the video content. For example, static scenes (like lecture videos) have a low complexity coefficient and can maintain clarity with a lower bit rate, whereas dynamic scenes (like sports events) have a high complexity factor and require a higher bit rate.
- **Impact on encoding efficiency**
  Different encoding standards (such as H.264, H.265, and AV1) have different compression efficiencies.
  - Efficient encoders (such as H.265) can achieve approximately 50% lower bit rates at the same resolution and quality when compared with H.264.
  - Inefficient encoders (such as MJPEG) require higher bit rates to avoid quality loss.

#### Choosing the Right Bit Rate and Resolution

- **Bit rate conversion**
  Input: source video width wref, source video height href, source video frame rate fpsref, source video bit rate Rref, target video width wtar, target video height htar, and target video frame rate fpstar
  Output: target video bit rate Rtar
  Computation process:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/5luxr-M1T56Vrtq9dIt2QA/en-us_image_0000002828669903.png?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F94BE373ECD11D53AD6546C84452568AF369F006EA4F2193990EF2D4EA077B2)
  The resolution and frame rate coefficients can be calculated using the following empirical formulas:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/cJI4KUdpTXqEjCDwvjHR8Q/en-us_image_0000002800270018.png?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB8BC0660917E3480824730EA835E66F5DEA1A54FC79DB86EBB5AF490C68F3BA)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/_e8BcOcvSpGgrG6aJ9n7Ug/en-us_image_0000002800110082.png?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=43DD96A132B9A509344199B72C76F8ADC8F10C6DB5A8E4D8E8EFFE9A7B5220E3)
  The formula y=clip (0.5, 2, x) means: if x∈ [0.5, 2.0], then y=x; if x<0.5, then y=0.5; if x>2.0, then y=2.0.
- **Bit rate calculation**
  Select a baseline bit rate, for example, a 720P/30 fps video with a default bit rate of 3 Mbit/s, denoted as V0.
  If you need to transcode video V1 to output video V2, perform the following operations:
  1. Substitute (V0,V2) to get the estimated bit rate R2.
  2. Substitute (V1,V2) to get the estimated bit rate R2'.
  Take the minimum of the two to ensure the target bit rate is lower than the source video.
- **Resolution setting reference (using H.264 as an example)**
  | Resolution | Dynamic Content (Like Games) | Medium Dynamic Content (Like Movies) | Static Content (Like Slides) |
  | --- | --- | --- | --- |
  | 720p (1280 × 720) | 3.5–5 Mbit/s | 2.5–4 Mbit/s | 1–2 Mbit/s |
  | 1080p (1920 × 1080) | 6–8 Mbit/s | 4–6 Mbit/s | 2–3 Mbit/s |
  | 4K (3840 × 2160) | 25–35 Mbit/s | 15–25 Mbit/s | 10–15 Mbit/s |
- **Conversion examples**
  Scenario 1: There is a video with a resolution of 1280 × 720 and 30fps, with a bit rate of 1 Mbit/s, which is a relatively high-quality video. You need to transcode it to a video with a resolution of 640 × 480 and 30fps. The bit rate should be set to 463,463 bit/s. The calculation is as follows:
  Resolution_factor = 0.463463
  fps_factor = 1
  Rtar = 463,463bps
  Scenario 2: There is a video with a resolution of 1280 × 720 and 30fps, with a bit rate of 1 Mbit/s. You need to transcode it to a video with a bit rate of 600,000 bit/s and 30fps. The resolution should be set to 888 × 500. The calculation is as follows:
  fps_factor = 1
  Rtar = 600,000bps
  Resolution_factor = 0.482029

#### Video Transcoding Development Example

```
import { media } from '@kit.MediaKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { fileIo } from '@kit.CoreFileKit';
export class AVTranscoderDemo {
    private avTranscoder: media.AVTranscoder | undefined = undefined;
    private context: Context | undefined;
    constructor(context: Context) {
        this.context = context;
    }
    private avConfig: media.AVTranscoderConfig = {
        // audioBitrate: 100000, // Audio bit rate.
        // audioCodec: media.CodecMimeType.AUDIO_AAC, // Audio encoding format.
        // fileFormat: media.ContainerFormatType.CFT_MPEG_4, // Container format.
        videoBitrate: 1000000, // Video bit rate.
        videoCodec: media.CodecMimeType.VIDEO_AVC, // Video encoding format.
        videoFrameWidth: 1280, // Video frame width.
        videoFrameHeight: 720  // Video frame height.
    };
    // Set AVTranscoder callback functions.
    setAVTranscoderCallback() {
        if (canIUse("SystemCapability.Multimedia.Media.AVTranscoder")) {
            if (this.avTranscoder != undefined) {
                // Callback function for the completion of transcoding.
                this.avTranscoder.on('complete', async () => {
                    console.info(`AVTranscoder is completed`);
                    await this.releaseTranscoderProcess();
                });
                // Callback function for errors.
                this.avTranscoder.on('error', (err: BusinessError) => {
                    console.error(`AVTranscoder failed, code is ${err.code}, message is ${err.message}`);
                });
            }
        }
    }
    // Process of starting transcoding.
    async startTranscoderProcess() {
        if (canIUse("SystemCapability.Multimedia.Media.AVTranscoder") && this.context != undefined) {
            if (this.avTranscoder != undefined) {
                await this.avTranscoder.release();
                this.avTranscoder = undefined;
            }
            // 1. Create an AVTranscoder instance.
            this.avTranscoder = await media.createAVTranscoder();
            this.setAVTranscoderCallback();
            // 2. Obtain the source file FD and output file FD and assign them to avTranscoder. For details, see the FilePicker document.
            let fileDescriptor = await this.context.resourceManager.getRawFd('H264_AAC.mp4');
            this.avTranscoder.fdSrc = fileDescriptor;
            let outputFilePath = this.context.filesDir + "/output.mp4";
            let file = fileIo.openSync(outputFilePath, fileIo.OpenMode.READ_WRITE | fileIo.OpenMode.CREATE);
            this.avTranscoder.fdDst = file.fd;
            // 3. Set transcoding parameters to complete the preparations.
            await this.avTranscoder.prepare(this.avConfig);
            // 4. Start transcoding.
            await this.avTranscoder.start();
        }
    }
    // Process of pausing transcoding.
    async pauseTranscoderProcess() {
        if (canIUse("SystemCapability.Multimedia.Media.AVTranscoder")) {
            if (this.avTranscoder != undefined) { // It is reasonable to call pause only after start is called and returns a value.
                await this.avTranscoder.pause();
            }
        }
    }
    // Resume the transcoding process.
    async resumeTranscoderProcess() {
        if (canIUse("SystemCapability.Multimedia.Media.AVTranscoder")) {
            if (this.avTranscoder != undefined) { // It is reasonable to call resume only after pause is called and returns a value.
                await this.avTranscoder.resume();
            }
        }
    }
    // Release the transcoding process.
    async releaseTranscoderProcess() {
        if (canIUse("SystemCapability.Multimedia.Media.AVTranscoder")) {
            if (this.avTranscoder != undefined) {
                // 1. Release the AVTranscoder instance.
                await this.avTranscoder.release();
                this.avTranscoder = undefined;
                // 2. Close the FD of the output file.
            }
        }
    }
    // A complete example of starting, pausing, resuming, and exiting transcoding.
    async avTranscoderDemo() {
        await this.startTranscoderProcess(); // Start transcoding.
        await this.pauseTranscoderProcess(); // Pause transcoding.
        await this.resumeTranscoderProcess(); // Resume transcoding.
        await this.releaseTranscoderProcess(); // Exit transcoding.
    }
}
```

For details about how to use the transcoding capability to transcode videos, see [Using AVTranscoder to Transcode Audio and Video (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-avtranscoder-for-transcoding).

#### Using Asynchronous Threads for Transcoding

This example uses a Worker thread to perform asynchronous transcoding. For details about how to use Worker threads, refer to the following documents:

- @ohos.worker (Starting the Worker)
- Worker

#### How to Develop

1. Import header files, create a Worker thread, and register callback functions.
  ```
  import { ErrorEvent, MessageEvents, worker } from '@kit.ArkTS'
  import { SendableObject } from '../util/SendableObject';
  import { common, sendableContextManager } from '@kit.AbilityKit';
  ```
  ```
  // ...
    private workerInstance?: worker.ThreadWorker;
    // ...
    @State currentProgress: number = 0;
    // ...
      this.workerInstance = new worker.ThreadWorker('entry/ets/workers/task.ets');
  
  
      // Register an onmessage callback, which is invoked when the host thread receives a message sent by its worker through workerPort.postMessage.
      // This callback runs in the host thread.
      this.workerInstance.onmessage = (e: MessageEvents) => {
        let data: string | number = e.data;
        if (typeof data === 'string') {
          console.info('workerInstance onmessage is: ', data);
          if (data === 'complete') {
            console.info('complete: ', data);
            this.workerInstance?.terminate();
          }
        } else if (typeof data === 'number') {
          this.currentProgress = data;
        }
      }
  
  
      // Register an onErrors callback to catch global exceptions from the worker thread's onmessage and timer callbacks, file execution, and other operations.
      // This callback runs in the host thread.
      this.workerInstance.onerror = (err: ErrorEvent) => {
        console.error('workerInstance onerror message is: ' + err.message);
      }
  
  
      // Register the onmessageerror callback. When the Worker object receives a message that cannot be serialized, this callback is invoked and executed in the host thread.
      this.workerInstance.onmessageerror = () => {
        console.error('workerInstance onmessageerror');
      }
  
  
      // Register the onexit callback. When the Worker object is destroyed, this callback is invoked and executed in the host thread.
      this.workerInstance.onexit = (e: number) => {
        // When the Worker object exits normally, the code is 0. When the Worker object exits abnormally, the code is 1.
        console.info('workerInstance onexit code is: ', e);
      }
  ```
2. Create a parameter object and send it to the Worker thread.
  The parameter object model is as follows:
  ```
  import { sendableContextManager } from '@kit.AbilityKit';
  
  
  // Decorate the parameters with @Sendable.
  @Sendable
  export class SendableObject {
    constructor(sendableContext: sendableContextManager.SendableContext, data: string = '') {
      this.sendableContext = sendableContext;
      this.data = data;
    }
  
  
    private sendableContext: sendableContextManager.SendableContext;
    private data: string;
  
  
    public getSendableContext() {
      return this.sendableContext;
    }
  
  
    public getData() {
      return this.data;
    }
  }
  ```
  The logic for sending parameters is as follows:
  ```
  private context: Context | undefined;
  // ...
    // Send a message to the Worker thread.
    this.context = this.getUIContext().getHostContext();
    if (this.context != undefined) {
      const sendableContext: sendableContextManager.SendableContext =sendableContextManager.convertFromContext(
        this.context);
      const sendableObject: SendableObject = new SendableObject(sendableContext, 'some information');
      this.workerInstance.postMessageWithSharedSendable(sendableObject);
    }
  ```
3. The Worker thread receives the parameters and executes the transcoding logic.
  Receiving parameters:
  ```
  // Receive the parameters.
  const sendableObject: SendableObject = event.data;
  const sendableContext: sendableContextManager.SendableContext =
    sendableObject.getSendableContext() as sendableContextManager.SendableContext;
  const context: common.Context =
    sendableContextManager.convertToContext(sendableContext) as common.Context;
  // Execute the transcoding logic.
  await doSome(context);
  // Send a message to the main thread.
  workerPort.postMessage('start end');
  ```
  Executing transcoding logic:
  ```
  async function doSome(context: common.Context) {
    console.info(`doSome in`);
    try {
      let transcoder = await media.createAVTranscoder();
      
      // Callback function for the completion of transcoding.
      transcoder.on('complete', async () => {
        console.info(`transcode complete`);
        await transcoder?.release()
        if (transcoder.fdDst != undefined) {
          fs.closeSync(transcoder.fdDst);
        }
        if (transcoder.fdSrc != undefined) {
          fs.closeSync(transcoder.fdSrc.fd);
        }
        // Send a message to the main thread indicating that transcoding is complete.
        workerPort.postMessage('complete');
      })
  
      // Callback function for transcoding errors.
      transcoder.on('error', async (err: BusinessError) => {
        await transcoder?.release();
        if (transcoder.fdDst != undefined) {
          fs.closeSync(transcoder.fdDst);
        }
        if (transcoder.fdSrc != undefined) {
          fs.closeSync(transcoder.fdSrc.fd);
        }
      })
      // Callback function for updating the transcoding progress.
      transcoder.on('progressUpdate', (progress: number) => {
        console.info(`AVTranscoder progressUpdate = ${progress}`);
        workerPort.postMessage(progress);
      })
  
      try {
        // Obtain the file descriptor of the input file. H264_AAC.mp4 is a preset resource in the rawfile directory. Replace it with the actual one.
        let fileDescriptor = await context.resourceManager.getRawFd('H264_AAC.mp4');
        transcoder.fdSrc = fileDescriptor; // Set fdSrc.
      } catch (error) {
        console.error('Failed to get the file descriptor, please check the resource and path.');
      }
      let fdPath = context.filesDir + '/' + 'VID_' + Date.parse(new Date().toString()) + '.mp4';
      let file = fs.openSync(fdPath, fs.OpenMode.READ_WRITE | fs.OpenMode.CREATE);
      let fd = file.fd;
      console.info(`file fd ${fd}`);
      transcoder.fdDst = file.fd;
  
      let config: media.AVTranscoderConfig = {
        fileFormat: media.ContainerFormatType.CFT_MPEG_4, // Container format.
        audioCodec: media.CodecMimeType.AUDIO_AAC, // Audio encoding format.
        videoCodec: media.CodecMimeType.VIDEO_AVC, // Video encoding format.
        videoBitrate: 200000, // Video bit rate.
      }
      await transcoder?.prepare(config);
      await transcoder?.start();
    } catch (e) {
      console.error(`transcode error: code = ` + e.code.toString() + `, message = ${JSON.stringify(e.message)}`);
    }
  }
  ```
4. Listen for the **complete** callback and send a message to the main thread when transcoding is complete.
  ```
  // Callback function for the completion of transcoding.
  transcoder.on('complete', async () => {
    console.info(`transcode complete`);
    await transcoder?.release()
    if (transcoder.fdDst != undefined) {
      fs.closeSync(transcoder.fdDst);
    }
    if (transcoder.fdSrc != undefined) {
      fs.closeSync(transcoder.fdSrc.fd);
    }
    // Send a message to the main thread indicating that transcoding is complete.
    workerPort.postMessage('complete');
  })
  ```
5. The main thread receives the message from the Worker thread indicating transcoding completion and destroys the Worker thread.
  ```
  // Register an onmessage callback, which is invoked when the host thread receives a message sent by its worker through workerPort.postMessage.
  // This callback runs in the host thread.
  this.workerInstance.onmessage = (e: MessageEvents) => {
    let data: string | number = e.data;
    if (typeof data === 'string') {
      console.info('workerInstance onmessage is: ', data);
      if (data === 'complete') {
        console.info('complete: ', data);
        this.workerInstance?.terminate();
      }
    } else if (typeof data === 'number') {
      this.currentProgress = data;
    }
  }
  ```

#### Running the Sample Project

Refer to the sample project to use a Worker thread to implement asynchronous transcoding.

1. Create a project, download the sample project, and copy its resources to the corresponding directories.
  ```
  AsyncTranscoder
  entry/build-profile.json5 (Configure fields to package Worker thread files into the application.)
  entry/src/main/ets/
  ├── pages
  │    └── Index.ets (Transcoding UI)
  ├── util
  │    └── SendableObject.ets (Sendable object)
  │
  └── workers
      └── task.ets (Transcoding task)
  
  entry/src/main/resources/
  ├── base
  │   ├── element
  │   │   ├── color.json
  │   │   ├── float.json
  │   │   └── string.json
  │   └── media
  │
  └── rawfile
      └── H264_AAC.mp4 (Video resource)
  ```
2. Compile and run the project.
