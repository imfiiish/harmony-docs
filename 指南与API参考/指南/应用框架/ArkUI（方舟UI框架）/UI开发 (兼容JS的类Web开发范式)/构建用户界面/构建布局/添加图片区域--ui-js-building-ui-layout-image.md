---
title: "添加图片区域"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ui-js-building-ui-layout-image
fileName: ui-js-building-ui-layout-image
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > ArkUI（方舟UI框架） > UI开发 (兼容JS的类Web开发范式) > 构建用户界面 > 构建布局"
updated: "2026-11-30 07:12:31"
---
# 添加图片区域

添加图片区域通常用[image](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-basic-image)组件来实现，使用的方法和[text](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-basic-text)组件类似。

图片资源建议放在js\default\common目录下，common目录需自行创建，详细的目录结构见[目录结构](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/js-framework-file#目录结构)。代码示例如下：

```
<!-- xxx.hml -->
<image class="img" src="{{middleImage}}"></image>
```

```
/* xxx.css */
.img {
  margin-top: 30px;
  margin-bottom: 30px;
  height: 385px;
}
```

```
// xxx.js
export default {
  data: {
    middleImage: '/common/ice.png',
  },
}
```
