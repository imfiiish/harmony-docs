---
title: "stack"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-service-widget-container-stack
fileName: js-service-widget-container-stack
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > JS组件 > JS服务卡片UI组件 > 容器组件"
updated: "2026-11-30 07:23:48"
---
# stack

堆叠容器，子组件按照顺序依次入栈，后一个子组件覆盖前一个子组件。

从API version 8 开始支持。后续版本如有新增内容，则采用上角标单独标记该内容的起始版本。

#### 子组件

支持。

#### 属性

支持[通用属性](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-service-widget-common-attributes)。

#### 样式

支持[通用样式](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-service-widget-common-styles)。

#### 事件

支持[通用事件](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-service-widget-common-events)。

#### 示例

```
<!-- xxx.hml -->
<stack class="stack-parent">
  <div class="back-child bd-radius"></div>
  <div class="positioned-child bd-radius"></div>
  <div class="front-child bd-radius"></div>
</stack>
```

```
/* xxx.css */
.stack-parent {
  width: 400px;
  height: 400px;
  margin: 50px;
  background-color: #ffffff;
  border-width: 1px;
  border-style: solid;
}
.back-child {
  width: 300px;
  height: 300px;
  background-color: #3f56ea;
}
.front-child {
  width: 100px;
  height: 100px;
  background-color: #00bfc9;
}
.positioned-child {
  width: 100px;
  height: 100px;
  left: 50px;
  top: 50px;
  background-color: #47cc47;
}
.bd-radius {
  border-radius: 16px;
}
```

**4×4卡片**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/Wjc8Nsh8T1OVr7kBrJzLoQ/zh-cn_image_0000002798154356.png?HW-CC-KV=V1&HW-CC-Date=20261205T121235Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD75551FE104B647C22C500158A1F9BDC6B2D665A36BC7928A6E9DD3F3602162)
