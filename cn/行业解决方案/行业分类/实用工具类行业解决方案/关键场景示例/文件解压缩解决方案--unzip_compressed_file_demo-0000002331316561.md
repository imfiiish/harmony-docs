---
title: "文件解压缩解决方案"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/unzip_compressed_file_demo-0000002331316561
fileName: unzip_compressed_file_demo-0000002331316561
lang: cn
section: "行业解决方案 > 行业分类 > 实用工具类行业解决方案 > 关键场景示例"
updated: "2026-10-29 02:18:33"
---
# 文件解压缩解决方案

#### 场景介绍

文件解压缩是工具类应用的高频场景：应用常需要将沙箱内的目录打包为 zip（如文件导出、数据备份），或将已有的 zip 包解压到沙箱目录后使用（如下载的附件、离线资源包）。解压是 CPU/IO 密集型操作，大文件直接在主线程解压会造成 UI 卡顿。本方案围绕"压缩—解压"提供以下解决方案：

| 场景 | 适用场景 | 解决方案 |
| --- | --- | --- |
| 文件压缩 | 将应用沙箱内的目录打包为 zip，如文件导出、数据备份 | 主线程调用 [zlib.compressFile](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-zlib#zlibcompressfile9) 直接压缩 |
| 直接解压 | 小体积、低频次的 zip 解压，追求实现简单 | 主线程调用 [zlib.decompressFile](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-zlib#zlibdecompressfile9) 直接解压 |
| Worker 线程解压 | 大体积压缩包解压，要求解压期间 UI 不卡顿 | [ThreadWorker](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-worker) 创建子线程 + zlib.decompressFile，解压在 worker 线程执行 |
| 批量解压 | 一次解压多个压缩包，如批量导入离线资源 | 依次调用 zlib.decompressFile 逐个解压并同步更新条目状态 |

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/hA0q0OTaS6ui_6GFWcTl5g/zh-cn_image_0000002775608050.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=12AB09E2204844A9587A17D22B03B1D135928E6936BB5E539B83DD65093DA9AA)

#### 实现思路

1. 文件压缩：通过 zlib.compressFile 将沙箱内的源目录压缩为 zip 文件，输出路径与压缩级别（level/memLevel/strategy）均可通过 zlib.Options 配置。本示例在页面 aboutToAppear 中先创建源目录与测试文件，再调用压缩，为解压场景准备数据。
  ```
  /**
   * Compresses the source folder into a zip file under the cache directory via zlib.
   */
  function compressFile(context: Context, name: string, path: string): void {
    // Output zip file placed in the application cache directory
    const outFile: string = `${context.cacheDir}/${name}.zip`
    // Compression options: level, memory usage and strategy all use the defaults
    const options: zlib.Options = {
      level: zlib.CompressLevel.COMPRESS_LEVEL_DEFAULT_COMPRESSION,
      memLevel: zlib.MemLevel.MEM_LEVEL_DEFAULT,
      strategy: zlib.CompressStrategy.COMPRESS_STRATEGY_DEFAULT_STRATEGY
    }
    try {
      zlib.compressFile(path, outFile, options, (errData: BusinessError) => {
        if (errData !== null) {
          hilog.info(0x0000, 'testTag', `errData is errCode:${errData.code}  message:${errData.message}`)
        }
      })
    } catch (errData) {
      const err = errData as BusinessError
      hilog.info(0x0000, 'testTag', `errData is errCode:${err.code}  message:${err.message}`)
    }
  }
  ```
2. 直接解压：主线程调用 zlib.decompressFile，传入 zip 文件路径与解压目标目录，回调中根据 errData 判定解压结果并通过 PromptAction 提示用户。适用于小体积、低频次的解压场景。
  ```
  /**
   * Decompresses the zip file directly on the main thread via zlib and shows the result in a toast.
   * Suitable for small and low-frequency decompression tasks.
   */
  function decompressZlib(context: Context, name: string, promptActionDecompress: PromptAction): void {
    // Target directory for the decompressed files
    const outFileDir: string = `${context.cacheDir}/${name}_unzipped`
    // Source zip file in the application cache directory
    const inFile: string = `${context.cacheDir}/${name}.zip`
    const options: zlib.Options = {
      level: zlib.CompressLevel.COMPRESS_LEVEL_DEFAULT_COMPRESSION
    }
    try {
      zlib.decompressFile(inFile, outFileDir, options, (errData: BusinessError) => {
        if (errData !== null) {
          hilog.info(0x0000, 'testTag', `errData is errCode:${errData.code}  message:${errData.message}`)
          promptActionDecompress.showToast({
            message: $r('app.string.failed')
          })
          return
        }
        // Decompression succeeded, notify the user with a toast
        promptActionDecompress.showToast({
          message: $r('app.string.success')
        })
      })
    } catch (errData) {
      const err = errData as BusinessError
      hilog.info(0x0000, 'testTag', `errData is errCode:${err.code}  message:${err.message}`)
    }
  }
  ```

1. Worker 线程解压：解压大文件时为避免阻塞主线程，宿主线程创建 ThreadWorker 实例，通过 postMessage 将解压任务（目标目录 + zip 路径）下发给 Worker 线程。
  ```
  /**
   * Decompresses the zip file on a worker thread and shows the localized result in a toast.
   * The decompression runs in a separate thread so the UI stays responsive.
   */
  function decompressWorker(context: Context, name: string, promptActionDecompress: PromptAction): void {
    // Create a ThreadWorker instance; the script path is relative to the module src/main directory
    const workerInstance: worker.ThreadWorker = new worker.ThreadWorker('entry/ets/work/Worker.ets')
    // ...
    // Send the decompression task to the worker thread
    const task: UnzipTaskMessage = {
      pathDir: `${context.cacheDir}/${name}_unzipped`,
      rawfileZipName: `${context.cacheDir}/${name}.zip`
    }
    workerInstance.postMessage(task)
  }
  ```
  Worker 线程收到消息后在子线程中执行 zlib.decompressFile，并通过 workerPort.postMessage 将解压结果回传宿主线程；宿主线程在 onmessage 回调中提示结果并调用 terminate() 释放 Worker。
  ```
  // Handle the decompression request sent by the host thread.
  // This handler is executed in the worker thread, so the decompression never blocks the UI.
  WORKERPORT.onmessage = (e: MessageEvents) => {
    let pathDir: string = e.data.pathDir; // Sandbox directory for the decompressed files
    let rawfileZipName: string = e.data.rawfileZipName; // Name of the compressed file with the .zip suffix
  
    let options: zlib.Options = {
      level: zlib.CompressLevel.COMPRESS_LEVEL_DEFAULT_COMPRESSION
    };
  
    try {
      zlib.decompressFile(rawfileZipName, pathDir, options, (errData: BusinessError) => {
        if (errData !== null) {
          hilog.info(0x0000, 'testTag', `errData is errCode:${errData.code}  message:${errData.message}`);
        }
        // The worker thread reports the decompression result to the host thread.
        WORKERPORT.postMessage(errData === null);
      })
    } catch (errData) {
      let code = (errData as BusinessError).code;
      let message = (errData as BusinessError).message;
      hilog.info(0x0000, 'testTag', `errData is errCode:${code}  message:${message}`);
    }
  }
  ```

1. 批量解压：点击底部按钮一次解压列表中的多个压缩包，依次调用 decompressZlib 并同步更新条目状态（isFinish），列表项即时显示解压完成标记。
  ```
  decompressZlib(this.context, LISTCOMPONENT[0].fileName, this.promptAction)
  LISTCOMPONENT[0].isFinish = true
  decompressZlib(this.context, LISTCOMPONENT[1].fileName, this.promptAction)
  LISTCOMPONENT[1].isFinish = true
  ```

#### 环境准备

- 本示例基于DevEco Studio 26.0.0 Release版本进行编译运行。
- 本示例基于API Version 26 Release版本进行开发与验证。
- 本示例基于HarmonyOS 7.0.0 Release版本进行开发。

#### 工程目录

```
├──entry/src/main/ets                       // 代码区
│  ├──entryability
│  │  └──EntryAbility.ets                   // Ability，窗口沉浸式与避让区处理
│  ├──entrybackupability
│  │  └──EntryBackupAbility.ets             // 备份扩展能力
│  ├──model
│  │  └──ListModel.ets                      // 压缩文件列表数据模型
│  ├──pages
│  │  └──UnzipPage.ets                      // 解压主页
│  └──work
│     └──Worker.ets                         // Worker线程文件
└──entry/src/main/resources                 // 应用资源目录（base/zh_CN/en_US多语言）
```

#### 参考文档

[@ohos.zlib (Zip模块)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-zlib)

[@ohos.worker (启动一个Worker)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-worker)

[@ohos.file.fs (文件管理)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-file-fs)

#### 示例代码

- 文件解压缩解决方案示例代码
