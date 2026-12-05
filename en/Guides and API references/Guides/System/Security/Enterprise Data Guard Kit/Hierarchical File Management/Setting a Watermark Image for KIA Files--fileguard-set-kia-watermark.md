---
title: "Setting a Watermark Image for KIA Files"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fileguard-set-kia-watermark
fileName: fileguard-set-kia-watermark
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Data Guard Kit > Hierarchical File Management"
updated: "2026-12-02 11:53:21"
---
# Setting a Watermark Image for KIA Files

#### Use Cases

Enterprise Data Guard Kit provides the capability of setting a watermark image for KIA files.

#### API Description

For details about these APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard).

| API | Description |
| --- | --- |
| [setKiaWatermarkImage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#setkiawatermarkimage)(image: Uint8Array, info: string): Promise<void> | Sets the KIA file watermark image using a promise. |

#### Development Procedure

1. Import required modules.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { fileIo } from '@kit.CoreFileKit';
  import { fileGuard } from '@kit.EnterpriseDataGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Initialize the **guard** object of [FileGuard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#fileguard) and call the [setKiaWatermarkImage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#setkiawatermarkimage) API to set the KIA file watermark image.
  ```
  const TAG: string = 'FileGuard_KIAWatermarkImage';
  const DOMAIN: number = 0x0000;
  
  /**
   * Set the watermark image for the KIA file and return the result asynchronously using a promise.
   */
  async function testSetKiaWaterMarkImage() {
    let fd: number = -1;
    try {
      let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
      let imagePath: string = `/data/service/el2/test_water.png`;
      fd = await guard.openFile(imagePath);
      let stat: fileIo.Stat = fileIo.statSync(fd);
      let buffer: ArrayBuffer = new ArrayBuffer(stat.size);
      fileIo.readSync(fd, buffer);
  
      let image: Uint8Array = new Uint8Array(buffer);
      let info: string = new Date().toLocaleString();
      guard.setKiaWatermarkImage(image, info).then(() => {
        hilog.info(DOMAIN, TAG, `Succeeded in setting the watermark image for Kia file.`);
      }).catch((err: BusinessError) => {
        hilog.error(DOMAIN, TAG,
          `Failed to set the watermark image for Kia file. Code: ${err.code}, message: ${err.message}.`);
      })
    } catch (e) {
      hilog.error(DOMAIN, TAG, `testSetKiaWaterMarkImage Exception, Code: ${e.code}, message: ${e.message}`);
    } finally {
      if (fd !== -1) {
        fileIo.close(fd);
      }
    }
  }
  ```
