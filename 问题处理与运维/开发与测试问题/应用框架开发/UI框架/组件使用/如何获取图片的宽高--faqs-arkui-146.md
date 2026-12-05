---
title: "如何获取图片的宽高"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-146
fileName: faqs-arkui-146
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:01:29"
---
# 如何获取图片的宽高

通过Image组件的[onComplete](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-image#oncomplete)事件，图片数据加载成功和解码成功时均触发该回调，返回成功加载的图片尺寸。参考代码如下：

```
Image($r('app.media.startIcon'))
  .width(200)
  .height(200)
  .objectFit(ImageFit.Contain)
  .onComplete((event) => {
    let imageWidth = event?.width;
    let imageHeight = event?.height;
    console.info('imageWidth:'+imageWidth,'imageHeight:'+imageHeight);
  })
```

**参考链接**

[Image](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-image)
