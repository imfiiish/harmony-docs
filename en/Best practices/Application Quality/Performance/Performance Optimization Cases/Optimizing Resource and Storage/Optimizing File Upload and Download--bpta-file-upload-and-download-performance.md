---
title: "Optimizing File Upload and Download"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-file-upload-and-download-performance
fileName: bpta-file-upload-and-download-performance
lang: en
section: "Best practices > Application Quality > Performance  > Performance Optimization Cases > Optimizing Resource and Storage"
updated: "2026-11-23 13:53:06"
---
# Optimizing File Upload and Download

#### Overview

During application development, file transfer performance directly impacts the efficiency of data exchange between the client and server. Slow data exchange prolongs the loading time and causes page freezing in multiple scenarios, significantly degrading user experience. In contrast, efficient data exchange ensures smoother application performance.

This following explores two techniques—data compression and resumable transfer—to reduce bandwidth usage, improve transfer efficiency, and enhance data exchange.

#### Upload and Download APIs

Currently, file upload and download can be implemented using either the HTTP module or the request module. The HTTP module offers basic HTTP request capabilities, which are basic and not described in this document. The request module provides applications with fundamental capabilities such as file upload/download and background transfer proxy. By leveraging the task management system's default concurrency capability, the request module simplifies download implementation and management while enhancing data transmission security. Additionally, it integrates a notification mechanism and supports task status and progress query, featuring flexibility, efficiency, scalability, reliability, and consistency.

Specifically, the request module has the following functions:

1. Task management: This includes task creation, suspension, resumption, and deletion, file upload and download, and system notification. Foreground tasks and background tasks can be created. Foreground tasks are executed immediately, which are effective on modal pages and closely relevant to the application lifetime. With a small data amount and a short execution duration, these tasks, such as posting on WeChat Moments or Weibo, have high priorities and prefer bandwidth resources. Background tasks are executed asynchronously and can wait on any UI. They usually process a large amount of data and consume a long time in scenarios such as caching movies and synchronizing large-sized files. These tasks have low priorities and are irrelevant to the application lifetime.
2. Task query management: This function is used to query all tasks, filter upload tasks, filter download tasks, filter specific-time tasks, filter front-end tasks, filter background tasks, query specified task information, query specified hidden task information, and clear specified tasks.
3. Automatic task resumption: When the network conditions are poor, tasks are suspended, and can automatically resume once the conditions are met. (The HTTP server must support resumable transfer.)
4. Security and privacy protection: This includes network permission check, secure API operation, task information encryption and storage, sensitive field anonymization during API query, defense against traversal attacks and DoS attacks, and management of malicious silent background tasks and system management API permissions.
5. Log: The debug mode and release mode are provided. In debug mode, all logs about memory modification, disk read/write, network read/write, and logic branches can be printed. In release mode, only logs related to task failures and service exceptions are printed.
6. Retry upon failure: In the case of unrecoverable failures, no retry is provided. In other cases, such as network disconnection and network type mismatch, the task enters the queue and waits for network recovery. If the failure cause is network timeout, the task is retried once. If network timeout is reported again, the task fails.
7. On-demand service and stop: Upload and download services do not automatically start with the system, but automatically start when your application proactively calls any APIs or in the case of network connection events. If there is no task being processed or waiting for network recovery in the task queue and there is still no task after a period of time, the system service framework (SAMGR) is instructed to stop and uninstall the upload and download services. During service exit, new API requests may fail. In this case, check the service status on the client and retry to start the service as required.
8. Notification: Progress notifications are expected from the start through to the end of tasks. Currently, they are triggered every second for foreground tasks and every three seconds for background tasks. A progress notification is required for each change of the task state. A dedicated progress notification is triggered when the task is complete or fails. You can enable the suppression function when creating a task to reduce frequent notifications.

#### State Transition of a Download Task

The **request** module is used to execute the download task. There are four running states: initial task, ready task, suspended task, and network waiting task. You can create, start, pause, resume, remove, or stop a task by executing the **create**, **start**, **pause**, **resume**, **remove**, and **stop** functions, respectively. The task results include **final-failed** (task failed), **final-completed** (download completed), and **recoverable-failed** (retry failed). You can also query the task state. The following figure shows the detailed process.

**Figure 1**Module flowchart 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/le6zO33qQWK6gWR8gjakdw/en-us_image_0000002795404852.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=7DBFDEE9F8B2A4B1C85EFA2E5053FCFA25B068A1C0CA99D8B903570CE73908B2)

#### Common Scenarios and Solutions

**Scenario 1: Uploading Trivial Files on a Low-Bandwidth Network**

In the case of poor network connection and low bandwidth, it takes a much longer time to establish an HTTP connection. You can use data compression to speed up page loading and reduce HTTP requests and data traffic.

**Scenario 2: Processing a Large Number of Resources**

Applications such as app stores and web disks contain a large number of large files. If the user resumes the upload or download after the network is disconnected, the upload or download has to start from the beginning, which takes a long time. In this case, resumable transfer can be a good way to upload and download files.

#### Data Compression

Data compression reduces the storage space and transmission amount, saving bandwidth and improving the loading speed. It plays an important role in network transmission and storage, especially when a large amount of data is processed or frequently transmitted.

In application development, common data compression technologies are classified into the following types:

- Lossy compression: This technique applies only to images, videos, and audio files. It decreases the file size by reducing the image/video resolution or the audio quality to shorten the loading time and lower the bandwidth consumption.
- Lossless compression: You can use zlib to pack and compress fragmented files, thereby reducing the number of upload requests. You can use cache for large files. Specifically, the server caches the MD5 value of the large file that has been uploaded, and the client, before uploading a large file, pre-generates an MD5 value and transfers it to the server for comparison. If the MD5 values are the same, the file exists on the server, and the file does not need to be uploaded again.

The following table lists the test results of uploading images in batches (resolution: 480 x 640; 24-bit; average size: 50 KB to 120 KB).

| Image Count | Time Required Before Optimization (ms) | Time Required After Optimization (ms) |
| --- | --- | --- |
| 10 | 470 | 526 |
| 20 | 1124 | 1091 |
| ... | ... | ... |
| 50 | 2379 | 2138 |
| 80 | 3950 | 3258 |
| ... | ... | ... |
| 100 | 5276 | 3906 |

**Figure 2**Comparison between the image count and upload duration 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/RmRXE4NIRcegcOSIMaWR5A/en-us_image_0000002823964841.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC0383569F7D20D462AB0949772E0056A9F5A0A639BACDD870F2702B97FF0FB4)

The upload duration varies greatly depending on the network status. Therefore, the minimum value among multiple measurement results is used. Despite this, the data still shows that the duration before optimization increases linearly, while the duration after compression optimization does not change significantly when a small number of files are uploaded, and even increases due to additional compression. However, as more photos are uploaded, the difference between the durations before and after optimization gradually increases, indicating a more significant optimization effect.

To implement data compression, proceed as follows:

1. Import related modules.
  ```
  import { common } from '@kit.AbilityKit';
  import { fileIo } from '@kit.CoreFileKit';
  import { BusinessError, zlib } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Create a class related to compression and upload.
  ```
  class ZipUpload {
    // Uri stored before creating the task
    private waitList: Array<string> = [];
    // Files that need to be uploaded uri
    private fileUris: Array<string> = [];
    // ...
  }
  ```
3. Create a temporary folder to receive images from Gallery, compress the temporary folder, and add it to the list to be uploaded.
  ```
  // Data compression processing
  async zipUploadFiles(fileUris: Array<string>): Promise<void> {
    try {
      this.context = this.getUIContext().getHostContext() as common.UIAbilityContext;
      let cacheDir = this.context.cacheDir;
      let tempDir = fileIo.mkdtempSync(`${cacheDir}/XXXXXX`);
      // Put the uri obtained from the library picture into fileUris and copy it to the temporary folder.
      for (let i = 0; i < fileUris.length; i++) {
        let fileName = fileUris[i].split('/').pop();
        let resourceFile: fileIo.File = fileIo.openSync(fileUris[i], fileIo.OpenMode.READ_ONLY);
        fileIo.copyFileSync(resourceFile.fd, `${tempDir}/${fileName}`, 0);
        fileIo.closeSync(resourceFile);
      }
      // File compression, package the previously generated temporary folder into test.zip
      let options: zlib.Options = {
        level: zlib.CompressLevel.COMPRESS_LEVEL_DEFAULT_COMPRESSION,
        memLevel: zlib.MemLevel.MEM_LEVEL_DEFAULT,
        strategy: zlib.CompressStrategy.COMPRESS_STRATEGY_DEFAULT_STRATEGY
      };
      let data = await zlib.compressFile(tempDir, `${cacheDir}/test.zip`, options);
      // Delete temporary folders
      fileIo.rmdirSync(tempDir);
      // Put the generated zip package into the transmission queue.
      this.waitList.push(`${cacheDir}/test.zip`);
    } catch (err) {
      let error = err as BusinessError;
      hilog.error(0x0000, 'FileUploadAndDownloadSlow', `zipUploadFiles error ${error.code} ${error.message}`);
    }
  }
  ```

#### Resumable Transfer

The resumable transfer function requires proper technical collaboration between the application and the server. You do not need to implement resumable transfer by yourself, but only need to properly configure the SDK instead.

The application requires the following technologies and APIs:

- fileIo (file management): processes file upload operations and provides the functions of reading file content, fragmenting files, and combining files.
- hash (file hash): calculates the MD5 value of a file and sends the MD5 value to the server for preprocessing. This implements file transfer in seconds and ensures the accuracy and reliability of file transfer.
- request (upload and download): uploads files and supports resumable transfer during the upload.

The server requires the following technologies:

- Range: used by the server to process resumable transfer during file upload and download.
- File verification: ensures that the file transfer can be resumed after an interruption.

By combining technologies on the application side and the server side, efficient and reliable resumable transfer can be implemented, delivering a better user experience and ensuring stable data transmission.

This topic provides some sample code for resumable transfer based on the background upload scenario in [File Upload and Download](https://gitcode.com/harmonyos_samples/upload-and-down-load). For details, see the project.

#### File Upload

This section uses the **request.agent()** task hosting API in the request module to automatically implement operations such as pausing, resuming, and retrying. You do not need to manually fragment files or record the file fragments. The flowchart is as follows.

**Figure 3**Flowchart of resumable upload 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/Oy6twp0NRTee8_D-qA3QzA/en-us_image_0000002795564788.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=8101C4B21FCE6189127046D3D4EA97A2CDEDF8438C90B7F7B6E55327E65F8E07)

1. Import related modules.
  ```
  import { common } from '@kit.AbilityKit';
  import { BusinessError, request } from '@kit.BasicServicesKit';
  ```
2. Create an upload class.
  ```
  class Upload {
    // ...
    private backgroundTask: request.agent.Task | undefined = undefined;
    private waitList: Array<string> = [];
    // ...
  }
  ```
3. Use Config to create a background upload task.
  ```
  private config: request.agent.Config = {
    action: request.agent.Action.UPLOAD,
    headers: HEADER,
    url: '',
    mode: request.agent.Mode.FOREGROUND,
    method: 'POST',
    title: 'upload',
    network: request.agent.Network.ANY,
    data: [],
    token: UPLOAD_TOKEN
  }
  // ...
  async createBackgroundTask(fileUris: Array<string>) {
    if (this.context === undefined) {
      return;
    }
    this.config.url = await urlUtils.getUrl(this.context);
    this.config.data = await this.getFilesAndData(this.context.cacheDir, fileUris);
    this.config.mode = request.agent.Mode.BACKGROUND;
    try {
      this.backgroundTask = await request.agent.create(this.context, this.config);
      await this.backgroundTask.start();
      let state = AppStorage.get<number>('backTaskState');
      if (state === BackgroundTaskState.PAUSE) {
        await this.backgroundTask.pause();
      }
      logger.info(TAG, `createBackgroundTask success`);
    } catch (err) {
      logger.error(TAG, `task  err, err  = ${JSON.stringify(err)}`);
    }
  }
  
  // ...
  private async getFilesAndData(cacheDir: string, fileUris: Array<string>): Promise<Array<request.agent.FormItem>> {
    // ...
  }
  ```
4. Start the task.
  ```
  await this.backgroundTask.start();
  ```
5. Pauses a task that is in waiting, running, or retrying state.
  ```
  async pause() {
    logger.info(TAG, 'pause');
    if (this.backgroundTask === undefined) {
      return;
    }
    try {
      await this.backgroundTask.pause();
    } catch (err) {
      logger.error(TAG, `pause fail,err= ${JSON.stringify(err)}`);
    }
  }
  ```
6. Resume a task. A suspended task can be resumed.
  ```
  async resume() {
    logger.info(TAG, 'resume');
    if (this.backgroundTask === undefined) {
      return;
    }
    try {
      await this.backgroundTask.resume();
    } catch (err) {
      logger.error(TAG, `resume fail,err= ${JSON.stringify(err)}`);
    }
  }
  ```

#### File Download

For resumable download of large files, you can directly call the **request.agent()** API. This function is implemented based on the **Range** field in the HTTP header. When a task is paused and then resumed, the **Range** field in the header is automatically set.

**Introduction to Range**

The **Range** field in the HTTP protocol allows the server to send partial HTTP messages to the client and therefore helps request partial data.

Generally, the range format is **Range: <unit>=<start>-<end>**, where **<unit>** indicates the range unit (bytes usually), and **<start>** and **<end>** indicate the start byte and end byte of the message, respectively.

The Range syntax is as follows:

```
// Indicates from range-start to the end of the file.
Range: <unit>=<range-start>-
// Indicates from range-start to range-end.
Range: <unit>=<range-start>-<range-end>
// You can select multiple segments simultaneously, separated by commas.
Range: <unit>=<range-start>-<range-end>, <range-start>-<range-end>

// Example: Indicates the file after returning 1024 bytes.
Range: bytes=1024-
```

After receiving the request, the server returns a **206 Partial Content** response if the request is correctly processed, and returns another response code if the request is not properly processed. The following table lists the common response codes returned by the server.

| Server Response Code | Common Cause |
| --- | --- |
| 206 Partial Content | The server successfully processes the message and returns the requested range of data. |
| 416 Range Not Satisfiable | The requested range is invalid, indicating a server error. |
| 200 OK | The server ignores the **Range** field in the header and returns the entire file. |

To implement resumable download, proceed as follows:

1. Import modules.
  ```
  import { common } from '@kit.AbilityKit';
  import { BusinessError, request } from '@kit.BasicServicesKit';
  ```
2. Create a download class.
  ```
  class RequestDownload {
    // ...
    private waitList: Array<string[]> = [];
    private downloadTask: request.agent.Task | undefined = undefined;
    // ...
  }
  ```
3. Use Config to create a background download task.
  ```
  async createBackgroundTask(downloadList: Array<string[]>) {
    if (this.context === undefined) {
      return;
    }
    for (let i = 0; i < downloadList.length; i++) {
      try {
        let splitUrl = downloadList[i][1].split('//')[1].split('/');
        let downloadConfig: request.agent.Config = {
          action: request.agent.Action.DOWNLOAD,
          url: downloadList[i][1],
          method: 'POST',
          title: 'download',
          mode: request.agent.Mode.BACKGROUND,
          network: request.agent.Network.ANY,
          saveas: `./${downloadList[i][0]}/${splitUrl[splitUrl.length-1]}`,
          overwrite: true,
          gauge: true
        }
        let downTask = await request.agent.create(this.context, downloadConfig);
        await downTask.start();
      } catch (error) {
        let err = error as BusinessError;
        logger.error(TAG, `task  err code=${err.code}, message=${err.message}`);
        this.waitList.push(downloadList[i]);
      }
    }
  }
  ```
4. Start the task.
  ```
  await downTask.start();
  ```

During file upload and download, if an inappropriate API is called in an incorrect task status, the task is operated in an unsupported status, or the task group does not exist or has been removed, the file upload and download tasks cannot be stopped or resumed. For details, see [Upload and Download Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-request).

#### Multi-file Download Listening

The file download listening function allows you to listen for the download progress and status of multiple files at the same time based on the single-file download function. In actual development, the request upload and download module needs to be used to listen for the progress of each file download task, whether the task is paused, and whether the download is complete. For details about the specifications, see [request.agent.create()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-request#requestagentcreate10-1).

The following figure shows the common list of file downloads in a specific scenario.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/mhQYTDD2Q6Gk9VE98MbbVQ/en-us_image_0000002823964843.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=18BA8516DD77145D9BA16BC4DDD56594D54151C61C56DD58B14D75730BDCD783)

On the page that is displayed, tap **Start All** to start all file download tasks. Tap **Pause All** to pause all file download tasks. Tap **Start All** again to restart the unfinished download tasks. The downloaded files are saved in the cache path of the application. If files fail to be downloaded, the network may be unstable. Tap **Start All** to download the files again.

**Implementation**

1. Set download parameters. A download task requires a set of download parameters request.agent.Config. In this example, the downloadConfig method is used to configure the URL for downloading files. You can adjust the configuration as required.
  ```
  function downloadConfig(downloadUrl: string): request.agent.Config {
    const config: request.agent.Config = {
      action: request.agent.Action.DOWNLOAD,
      url: downloadUrl,
      overwrite: true,
      method: 'GET',
      saveas: './',
      mode: request.agent.Mode.BACKGROUND,
      gauge: true,
      retry: false
    };
    return config;
  }
  ```
2. Create a multi-file download listener. To listen for the download of a single file, you only need to set download parameters, create a download task, register the task-related listener, and start the download task. To listen for the download of multiple files, register a separate download listener callback for each download task. In this example, the custom component FileDownloadItem is encapsulated, and a download task and a listener callback are created in each FileDownloadItem to implement the multi-file download listener.
  ```
  ForEach(this.downloadConfigArray, (item: request.agent.Config) => {
    ListItem() {
      FileDownloadItem({
        downloadConfig: item,
        isStartAllDownload: this.isStartAllDownload,
        downloadCount: this.downloadCount,
        downloadFailCount: this.downloadFailCount
      })
    }
  }, (item: request.agent.Config) => JSON.stringify(item))
  ```
3. Create a download task and register a listener for the download task. In this example, request.agent.create() is used to create a download task in each FileDownloadItem. After the download task is created, register the callbacks that involve download completion, download failure, progress update, pause, restart, and response header data. Obtain the download status of the current file and other data in the corresponding callback.
  ```
  request.agent.create(context, this.downloadConfig).then((task: request.agent.Task) => {
    task.on('completed', this.completedCallback);
    task.on('failed', this.failedCallback);
    task.on('pause', this.pauseCallback);
    task.on('resume', this.resumeCallback);
    task.on('progress', this.progressCallback);
    task.on('response', this.responseCallback);
  
    task.start().then(() => {
      this.downloadTask = task;
    }).catch((err: Error) => {
      hilog.error(0x0000, TAG, 'task start error:', err);
    })
  }).catch((err: Error) => {
    hilog.error(0x0000, TAG, 'create error:', err);
  });
  ```
  ```
  private completedCallback = (progress: request.agent.Progress) => {
    this.textState = $r("app.string.download_completed");
    if (this.sFileSize === -1) {
      this.sFileSize = this.sCurrentDownloadSize
      this.nCurrentDownloadSize = 1;
    }
    this.downloadCount--;
  }
  ```
4. Start the download task. In this example, the task.start() method is used in each FileDownloadItem component to start the download task. The start() method can also be used to resume the download from where it was paused.
  ```
  task.start().then(() => {
    this.downloadTask = task;
  }).catch((err: Error) => {
    hilog.error(0x0000, TAG, 'task start error:', err);
  })
  ```
5. Manage the download task. In each **FileDownloadItem**, use the **task.pause()** and **task.resume()** methods to pause and resume the download task based on the download task status.
  ```
  pauseOrResumeDownload(): void {
    if (this.downloadTask) {
      request.agent.show(this.downloadTask.tid, (err: Error, taskInfo: request.agent.TaskInfo) => {
        if (err) {
          hilog.error(0x0000, TAG, 'agent show error:', err);
          return;
        }
        if (taskInfo.progress.state === request.agent.State.PAUSED) {
          this.resumeDownload();
        } else {
          this.pauseDownload();
        }
      });
    }
  }
  
  pauseDownload(): void {
    if (this.downloadTask) {
      request.agent.show(this.downloadTask.tid, (err: Error, taskInfo: request.agent.TaskInfo) => {
        if (err) {
          hilog.error(0x0000, TAG, 'agent show error:', err);
          return;
        }
        if (this.downloadTask && (taskInfo.progress.state === request.agent.State.WAITING || taskInfo.progress.state
          === request.agent.State.RUNNING || taskInfo.progress.state === request.agent.State.RETRYING)) {
          this.downloadTask.pause().then(() => {
          }).catch((err: Error) => {
            hilog.error(0x0000, TAG, 'task pause error:', err);
          });
        }
      });
    }
  }
  
  resumeDownload(): void {
    if (this.downloadTask) {
      request.agent.show(this.downloadTask.tid, (err: Error, taskInfo: request.agent.TaskInfo) => {
        if (err) {
          hilog.error(0x0000, TAG, 'agent show error:', err);
          return;
        }
        if (this.downloadTask && taskInfo.progress.state === request.agent.State.PAUSED) {
          this.downloadTask.resume().then(() => {
          }).catch((err: Error) => {
            hilog.error(0x0000, TAG, 'task resume error:', err);
          });
        }
      });
    }
  }
  ```

#### Sample Code

- File Upload and Download
- Multi-file Download Listening
