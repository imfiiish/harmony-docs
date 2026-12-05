---
title: "RCP下载进度监听"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-remote-communication-14
fileName: faqs-remote-communication-14
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 网络 > 远场通信（Remote Communication）"
updated: "2026-10-27 03:22:22"
---
# RCP下载进度监听

#### 问题现象

RCP进行文件下载时，如何对下载进度实时监听？

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/_K0DR7HFT-KMCr6dgPe81A/zh-cn_image_0000002658851747.png?HW-CC-KV=V1&HW-CC-Date=20261205T121440Z&HW-CC-Expire=31536000000&HW-CC-Sign=03634491376595F70BD4B1B0D2CB4E4AE13D799B55426073F8362D5D2BF1EFE5)

#### 解决方案

使用[OnDownloadProgress](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-rcp#ondownloadprogress)接口实时监听下载进度，回调函数会返回三个参数：

- totalSize：要下载文件的总大小（number类型）。
- transferredSize：已下载文件大小（number类型）。
- request：触发回调的HTTP请求。

以下为文件下载进度监听案例：

```
import rcp from '@hms.collaboration.rcp';
import { common } from '@kit.AbilityKit';

@Entry
@Component
struct ProgressListen {
  @State progress: number = 0;
  downloadUrl: string = 'xxxxxxx'; // 需更换为真实地址
  context = this.getUIContext().getHostContext() as common.UIAbilityContext;
  filePath = `${this.context.filesDir}/test.png`;

  build() {
    Flex({ justifyContent: FlexAlign.Center, alignItems: ItemAlign.Center }) {
      Column({ space: 16 }) {
        Button('下载文件').onClick(() => {
          this.getDownloadProgress(this.downloadUrl);
        });
        Column({ space: 16 }) {
          Flex({ justifyContent: FlexAlign.SpaceBetween }) {
            Text('downloadProgress');
            Text(this.progress.toFixed(2) + '%');
          };

          Progress({ value: 0, total: 100, type: ProgressType.Linear }).value(this.progress).color('#0A59F7');
        }.width('90%').height(50);
      };
    }
    .height('100%')
    .width('100%');
  }

  // 下载文件监听进度
  getDownloadProgress(url: string) {
    const customHttpEventsHandler: rcp.HttpEventsHandler = {
      onDownloadProgress: (totalSize: number, transferredSize: number) => {
        this.progress = transferredSize / totalSize * 100;
      },

      // 数据完成接收监听
      onDataEnd: () => {
        console.info('Data transfer complete');
      },

      // 取消数据接收监听
      onCanceled: () => {
        console.info('Request/response canceled');
      },
    };

    // TracingConfiguration用于获取请求期间详细信息
    const tracingConfig: rcp.TracingConfiguration = {
      verbose: true,
      collectTimeInfo: true,
      httpEventsHandler: customHttpEventsHandler,
    };

    let session = rcp.createSession({
      requestConfiguration: {
        tracing: tracingConfig
      }
    });

    // 下载文件
    session.downloadToFile(url, { kind: 'file', file: this.filePath }).then(() => {
      session.close();
    }).catch(() => {
      session.close();
    });
  }
}
```
