---
title: "图片"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-runtime-image-0000002365996960
fileName: games-api-quickgame-runtime-image-0000002365996960
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 小游戏 > 快游戏 > 渲染"
updated: "2026-10-26 08:59:36"
---
# 图片

从1078版本开始，接口前缀由hbs修改为qg，原hbs仍支持。

#### 接口定义

快游戏实现了标准的Image功能，请参见[Image API](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/Image) 。

| 接口 | 描述 |
| --- | --- |
| [qg.createImage()](#section16444791446) | 创建一个图片对象。 |

#### qg.createImage()

- 描述
  创建一个图片对象。
- 返回参数
  图片对象。图片属性如下所示：
  | 属性 | 类型 | 说明 |
  | --- | --- | --- |
  | src | string | 图片的URL。 |
  | width | number | 图片的真实宽度。 |
  | height | number | 图片的真实高度。 |
  | onload | function | 图片加载完成后触发的回调函数。 |
  | onerror | function | 图片加载发生错误后触发的回调函数。 |
