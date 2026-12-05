---
title: "Low-Power Suggestions for Storing Video Sources to the ROM"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-video-rom
fileName: bpta-video-rom
lang: en
section: "Best practices > Application Quality > Power Consumption  > Optimizing Application Power Consumption > Low Power Consumption of Foreground Tasks > Proper Use of Foreground Resources"
updated: "2026-11-23 13:53:28"
---
# Low-Power Suggestions for Storing Video Sources to the ROM

#### Suggestions

During online playback of videos and short videos, do not download the entire media resources to the ROM, as the power consumption for downloading to the ROM is over 100 mA higher than merely loading to the DDR.

#### How to Develop

(Recommended) Use the asynchronous API **fileIo.write()** to write files to the ROM. The return value **number** of the function is the length of the written data (in byte), whose sum is the total size of the file written to the ROM by the application within a period of time. This ensures that the file download speed does not exceed 20 MB/min during online video playback.

```
let filePath: string = pathDir + "/test.txt";
let file: fileIo.File = fileIo.openSync(filePath, fileIo.OpenMode.READ_WRITE | fileIo.OpenMode.CREATE);
let str: string = "hello, world";
// Use asynchronous methods to write files to the ROM
fileIo.write(file.fd, str).then((writeLen: number) => {
  hilog.info(0x0000, 'Sample', 'write data to file succeed and size is:' + writeLen);
}).catch((err: BusinessError) => {
  hilog.error(0x0000, 'Sample', 'write data to file failed with error message: ' + err.message + ', error code: ' + err.code);
}).finally(() => {
  fileIo.closeSync(file);
});
```

#### Debugging and Verification

Check the information on the storage_info node. As shown in the following figure, **Total Host Write Data** indicates the total size (unit: 100 MB) of files downloaded by the entire system. It is recommended that the total file download speed be less than or equal to 20 MB/min. For example, during 10 minutes of video playback, the difference in **Total Host Write Data** values before and after testing should be less than or equal to 2.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/oR-qCVwPTLSEqr8zkM1lhA/en-us_image_0000002795564420.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=5DD6927C29AD0AD888E84DB171B0AC37C2F495056C475C7CB782FF16F3775402)
