---
title: "fs.writeSync写文件时如何在文件末尾追加内容"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-local-file-manager-64
fileName: faqs-local-file-manager-64
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 本地数据和文件 > 本地文件管理"
updated: "2026-10-27 10:01:24"
---
# fs.writeSync写文件时如何在文件末尾追加内容

#### 问题现象

如何使用fs.writeSync实现在文件末尾追加内容？

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/bqdrJwx0ScKlpzPC8hKouQ/zh-cn_image_0000002629059024.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121435Z&HW-CC-Expire=31536000000&HW-CC-Sign=159F2252BD91BF0A218B5996193634F493DD9C91E43F405306085E1BA0F3BD12)

#### 解决方案

[fs.writeSync](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-file-fs#fileiowritesync)写文件时需要先使用[fs.openSync](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-file-fs#fileioopensync)打开文件，打开文件时可设置模式为“OpenMode.APPEND”，以追加方式打开。

```
import { systemDateTime } from '@kit.BasicServicesKit';
import { fileIo as fs } from '@kit.CoreFileKit';

@Entry
@Component
struct Index {
  @State message: string = '';

  build() {
    Column({ space: 30 }) {
      Text(`当前test.txt为文件的内容是：${this.message}`) // 展示文件内容
        .fontSize(30)
      Button('追加文本')
        .onClick(() => {
          let context = this.getUIContext().getHostContext() as Context;
          let filePath = context.cacheDir + '/test.txt'; // 获取文件路径
          let file =
            fs.openSync(filePath, fs.OpenMode.READ_WRITE | fs.OpenMode.APPEND | fs.OpenMode.CREATE); // 设置以追加方式打开文件
          let str = systemDateTime.getTime().toString() + ','; // 获取当前时间作为写入文件的内容
          let writeLen = fs.writeSync(file.fd, str); // 向文件内写入内容，返回值为写入内容的长度
          console.log(`writeLen：${writeLen}`);
          fs.closeSync(file); // 关闭文件
          this.message = fs.readTextSync(filePath); // 读取文件内容
        })
    }
    .width('100%')
    .height('100%')
    .justifyContent(FlexAlign.Center)
  }
}
```
