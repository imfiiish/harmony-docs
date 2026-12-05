---
title: "SFFT-based High-Speed Concurrent File Transfer"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-file-transmission-based-on-sfft
fileName: bpta-file-transmission-based-on-sfft
lang: en
section: "Best practices > Feature development > Network"
updated: "2026-11-23 13:48:56"
---
# SFFT-based High-Speed Concurrent File Transfer

#### Overview

File transfer (including both upload and download) is a common functionality in applications. However, when applications use the HTTP protocol to transfer large files, such as lengthy videos, datasets, or compressed packages that typically exceed 100 MB, the transfer process may become time-consuming or fail completely due to network instability and other factors. Therefore, performance optimization for large file transfers is particularly essential. Your applications need to implement specific strategies to ensure both efficiency and reliability in the transfer process.

Currently, the **super_fast_file_trans** library (SFFT for short) provides comprehensive encapsulation of features essential for large file transfers, including multi-threaded download, multipart upload, resumable transfer (both upload and download), and automatic retry mechanisms. These features help you quickly implement large file transfer functionality and improve development efficiency. You can refer to [SuperFastFileTrans](https://gitcode.com/HarmonyOS_Samples/SuperFastTrans/blob/master/README.en.md) for installation, configuration, and getting started. The following sections will introduce how to use SFFT by demonstrating each of its supported features.

#### Multi-threaded Download

#### When to Use

Multi-threaded download is a file transfer feature that simultaneously launches multiple threads to download different portions of a file in parallel. This approach maximizes bandwidth utilization and significantly increases download speeds, making it particularly effective for large files or in environments with limited network bandwidth. The core principle involves dividing a file into multiple smaller segments, downloading these segments concurrently through separate threads, and writing them simultaneously to a local file, thereby achieving efficient and stable download performance.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/gFfKUH41TmWCf9awNHyV5A/en-us_image_0000002795564514.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1A0E3514187241B4028F8DB204C782323EBB3BBBE79A285E605CF65FB2BF8F1)

#### How to Implement

SFFT implements multi-threaded download based on [@ohos.taskpool](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-taskpool) and [RCP](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-rcp). The implementation process is as follows:

In multi-threaded downloads:

1. For each download task, SFFT sends a probe connection request before the download begins. This request is sent using RCP's fetch() API with the HTTP HEAD method. It retrieves only the file resource's metadata without downloading the actual file content.
2. After the probe connection succeeds, SFFT obtains the file size from the content-length field in the HEAD response header and divides the remote file into multiple data chunks containing start and end bytes according to the preset download policy.
3. For each chunk, SFFT adds a request task to the TaskGroup of TaskPool. The transferRange field in the request header corresponds to the start and end bytes of the chunk. In the HTTP request, the transferRange value is converted to the Range header field.
4. SFFT uses the taskpool.execute() API of TaskPool to enable multiple threads to concurrently execute tasks in TaskGroup and retrieve file data from the server.
5. By specifying the write position and offset of the data stream in the ResponseBodyDestination field of the Request API of RCP, SFFT concurrently writes the file data retrieved by each thread to the same local file.

#### How to Develop

The SFFT library uses RCP to send HTTP requests, which requires the following permissions. For details about how to set permissions, see [Preparations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/remote-communication-preparations).

- ohos.permission.INTERNET: allows the application to access the Internet.
- ohos.permission.GET_NETWORK_INFO: allows the application to obtain network information.

The following code examples assume that the application has already been installed and the SFFT library has been imported. For instructions on how to install libraries, see [How do I use ohpm to import third- and fourth-party libraries?](https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-command-line-tool-13)

- Create a download instance.
  ```
  await DownloadManager.getInstance().init(context);
  ```
- Enable multi-threaded download, and specify the number of threads to be used.
  ```
  let downloadConfig: DownloadConfig = {
    url: this.url, // URL of the remote file.
    fileName: this.fileName, // Local file name.
    concurrency: this.concurrency, // Number of download threads. The value is an integer ranging from 1 to 8.
    // ...
  };
  // Create a download task, with downloadListener specified as an optional callback.
  this.downloadInstance = DownloadManager.getInstance().createDownloadTask(downloadConfig, downloadListener);
  // ...
  await this.downloadInstance?.start(); // Enable multi-threaded download.
  ```

- If the number of download threads (that is, concurrency) is not specified, SFFT automatically calculates the optimal number of threads to use based on the file size obtained from the probe connection response. For details, see SuperFastFileTrans.

#### Effect

When using SFFT for multi-threaded downloads of large files, download speeds are significantly enhanced compared to conventional single-threaded downloads.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/5ui1HA-NR4WgEwoPx9Y0iQ/en-us_image_0000002795564504.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D4897B39E0187A4C73686AD2ABB9FFFE4580CF9BAFB4078721B75902B8D27E9)

#### Multipart Upload

#### When to Use

Multipart upload is a feature that divides large local files into multiple smaller chunks (fragments) that are uploaded separately, enhancing transfer efficiency and minimizing the impact of network fluctuations. If any chunk fails to upload, only that specific chunk needs to be retransmitted instead of the entire file. When combined with resumable download functionality, uploads can continue even after interruptions, ensuring stability throughout the process—particularly valuable in complex network environments. Multipart upload requires server support to reassemble these multiple chunks into a complete file.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/DDqHwHFGTpujpahkOATvpw/en-us_image_0000002824004549.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=8053A2C88D78EE1239EEC6853DF7673AC3AD82306675247CC9AA07E637DA94F4)

#### How to Implement

SFFT implements multipart upload based on RCP. The procedure is as follows:

1. For each upload task, SFFT first creates a file stream from the local file path using fileIo.createStream.
2. According to the chunking policy, SFFT divides the local file into multiple smaller chunks (fragments) and creates a mapping promise for each chunk. Each promise calculates the byte offset of its mapping chunk within the file and reads the chunk data using the Stream object's read() API.
3. SFFT manages the concurrency level of these promises and sends upload requests in parallel using RCP's fetch API.

#### How to Develop

- Create an upload instance.
  ```
  await UploadManager.getInstance().init(context);
  ```
- Explicitly enable multipart upload, and configure the chunk size.
  ```
  let uploadConfig: UploadConfig = {
    url: this.isChunk ? CONSTANTS_CONFIG.urls.chunkUploadUrl :
         CONSTANTS_CONFIG.urls.ordinaryUploadUrl, // URL of the upload request
    filePath: this.filePath, // Local file path.
    isChunk: this.isChunk, // Enable chunk upload by setting isChunk to true, which also activates download functionality.
    chunkSize: 1024 * 1024 * 10, // Set chunk size to 10MB. This field is effective only when isChunk is set to true.
    // ...
  };
  // Create a upload task, with uploadListener specified as an optional callback.
  this.uploadInstance = UploadManager.getInstance().createUploadTask(uploadConfig, uploadListener);
  // ...
  await this.uploadInstance?.start(); // Enable chunk upload.
  ```

- When multipart upload is enabled (that is, isChunk is set to true) but no chunk size (chunkSize) is specified, SFFT automatically determines the optimal chunk size based on the source file size. For implementation details, see SuperFastFileTrans.

#### Effect

When utilizing SFFT for multipart uploads of large files, the upload speed significantly improves compared to conventional uploads.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/NTY_G918RuGJZNTnZFzMpA/en-us_image_0000002795564508.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F0C8A4F383728037413D7A6AEBB2A9DF74A9D92DDEABB261351D28B5913E84A)

#### Resumable Upload/Download

#### When to Use

Resumable transfer (both download and upload) refers to the capability of an application to continue file transfer from the point of interruption after unexpected events such as network disconnections or application crashes occur. This functionality allows the system to transfer only the remaining file data rather than restarting the entire process.

This feature is particularly useful for large file transfers. During data transfer, the application automatically saves breakpoint information at regular intervals to handle sudden interruptions. When the application returns to normal operation, it can retrieve these locally stored breakpoint details and resume transferring only the remaining portions of the file. This method effectively addresses network instability issues, minimizes transfer failures caused by network fluctuations, and reduces bandwidth consumption, thereby providing users with a seamless and reliable transfer experience.

#### How to Implement

**Resumable Download**

In SFFT, resumable download is implemented by combining multi-threaded downloads with a [Relational Database (RDB)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-relationalstore) system.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/ljfq0v23SL6oaWnJbBTayw/en-us_image_0000002824004543.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0C9F5AB60336775A646046A48D6C8FEEFEC5879517F46CE496567E95A0182D4)

Implementation of resumable downloads:

1. Task information management: For each download task, SFFT calls the RDB API to persistently store complete task metadata locally. This information includes the task ID, download URL, filename, destination file path, and the number of threads employed.
2. Chunk information tracking: For each download task, SFFT persistently stores chunk information records equal to the number of threads being used. Each chunk record contains critical tracking data: chunk ID, associated task ID, chunk sequence number, starting byte offset within the complete file, current download progress (bytes already downloaded), and the total byte size to be downloaded for that chunk.
3. Dynamic updates: During multi-threaded downloads, SFFT periodically updates these database fields based on real-time download progress.
4. Interruption handling: In case of network interruptions or application crashes, SFFT retrieves both task and chunk information from the RDB database upon restart, adjusts the transferRange parameter for each thread's request, and seamlessly resumes download from the exact breakpoint.

**Resumable Upload**

In SFFT, resumable uploads are implemented by combining the multipart upload mechanism with an RDB system.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/_g-4lxWBSsKbWMJxgrD6TA/en-us_image_0000002823964563.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B54143CC3FC36BD26023BD4AF6D3664C390C761E1C1E5DFD324DF6B7E781E00)

Implementation of resumable uploads:

1. Task information management: For each upload task, SFFT calls the RDB API to persistently store complete task metadata locally. This information includes the task ID, upload URL, local file path, file hash value, multipart upload status (enabled/disabled), chunk size, and a collection of SNs for pending chunks (that is, chunks that have not been successfully uploaded).
2. Dynamic updates: During multipart uploads, SFFT periodically updates these database fields based on real-time upload progress.
3. Interruption handling: In case of network interruptions or application crashes, SFFT retrieves task information from the RDB database upon restart, traverses through the collection of SNs for pending chunks, and retransmits only the chunk data corresponding to those sequence numbers.

#### How to Develop

- Resumable download:
  ```
  let downloadConfig: DownloadConfig = {
    url: this.url, // URL of the remote file.
    fileName: this.fileName, // Local file name.
    concurrency: this.concurrency, // Number of download threads. The value is an integer ranging from 1 to 8.
    isBreakpointResume: this.isResumable, // Enable resumable download by setting isBreakpointResume to true.
    // ...
  };
  // Create a download task, with downloadListener specified as an optional callback.
  this.downloadInstance = DownloadManager.getInstance().createDownloadTask(downloadConfig, downloadListener);
  // ...
  await this.downloadInstance?.start(); // Enable multi-threaded download.
  // ...
  await this.downloadInstance?.pause(); // Pause the download manually or through other methods.
  // ...
  await this.downloadInstance?.resume(); // Resume the download.
  ```

- Resumable upload:
  ```
  let uploadConfig: UploadConfig = {
    url: this.isChunk ? CONSTANTS_CONFIG.urls.chunkUploadUrl :
         CONSTANTS_CONFIG.urls.ordinaryUploadUrl, // URL of the upload request
    filePath: this.filePath, // Local file path.
    isChunk: this.isChunk, // Enable chunk upload by setting isChunk to true, which also activates download functionality.
    chunkSize: 1024 * 1024 * 10, // Set chunk size to 10MB. This field is effective only when isChunk is set to true.
    // ...
  };
  // Create a upload task, with uploadListener specified as an optional callback.
  this.uploadInstance = UploadManager.getInstance().createUploadTask(uploadConfig, uploadListener);
  // ...
  await this.uploadInstance?.start(); // Enable chunk upload.
  // ...
  await this.uploadInstance?.pause(); // Pause the upload manually or through other methods.
  // ...
  await this.uploadInstance?.resume(); // Resume the upload.
  ```

#### Effect

When using SFFT for large file transfers, transmission can seamlessly resume from the exact breakpoint at application exit.

| Resumable download | Resumable upload |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/4k2Yl7_lSSeYuJoL7phT2g/en-us_image_0000002823964569.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=8FF5550DA1A5CCDCB442243754EBBF5DB4D7AEDF2A16C670D6EF3C17B2429AFF) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/uuQx2QFfQhu3HERqKzB1cg/en-us_image_0000002823964559.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=377EE3631B4F589AA4062885728F13D43B0757348ACC805824D8CD2F63CF081A) |

#### Automatic reconnection

#### When to Use

Automatic reconnection allows an application to automatically reconnect to the server and resume file transfer when transmission fails. This feature determines the appropriate action to take based on the exception type, reducing the need for manual intervention and ensuring successful task completion. Implementation of this feature requires support for resumable downloads or uploads.

#### How to Implement

Implementation of automatic reconnection:

- If file transfer is interrupted due to network instability or server outages, SFFT automatically detects and captures these exceptions.
- Based on the specific exception type, SFFT determines whether automatic reconnection is appropriate, and then attempts to reestablish the connection according to the specified retry interval and maximum retry attempts, resuming transmission from the breakpoint.

#### How to Develop

- The following example demonstrates how to implement automatic reconnection for file downloads. In this configuration, the system will automatically attempt to reconnect three times with a 2000 ms interval between attempts if the download fails.
  ```
  let downloadConfig: DownloadConfig = {
    url: this.url, // URL of the remote file.
    fileName: this.fileName, // Local file name.
    concurrency: this.concurrency, // Number of download threads. The value is an integer ranging from 1 to 8.
    isBreakpointResume: this.isResumable, // Enable resumable download by setting isBreakpointResume to true.
    maxRetries: 3, // Set the maximum retry attempts to 3.
    retryInterval: 2000, // Set the retry interval to 2000 ms.
    // ...
  };
  // Create a download task, with downloadListener specified as an optional callback.
  this.downloadInstance = DownloadManager.getInstance().createDownloadTask(downloadConfig, downloadListener);
  ```

#### Effect

When using SFFT for large file transfers, the application automatically reestablishes connections once network conditions stabilize, ensuring seamless transmission without requiring user intervention.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/G8Sj_FwnTnWGdhY6l9eO0Q/en-us_image_0000002824004547.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D987F8FC5127A6A0802C2367D6F4B78C21DA9F0E0B1145045430ED020286AC2)

#### Server Requirements

#### File Downloads

SFFT relies on server support for multi-threaded downloads. The server must meet the following requirements:

1. Support for HEAD requests.
2. Support for the Range request header in the HTTP protocol to enable multipart downloads. This allows clients to specify byte ranges of data rather than downloading the entire file at once.

#### File Uploads

SFFT relies on server support for multipart uploads. The server must meet the following requirements:

1. Support for multipart/form-data requests, which allow file data and other form data to be transmitted within the same HTTP request.
2. Capability to receive and parse chunk data, accurately extract form data (such as chunk content and chunk information) from upload requests, and store this data in the designated location. Ability to ensure the integrity and proper sequencing of chunks to correctly reassemble them into a complete file.

#### Sample Code

- SuperFastFileTrans
