---
title: "解码后数据帧送显的两种方式"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkgraphics-2d-7
fileName: faqs-arkgraphics-2d-7
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 图形开发 > 2D图形（ArkGraphics 2D）"
updated: "2026-10-27 03:02:15"
---
# 解码后数据帧送显的两种方式

- 方式一：使用 NativeImage 和 XComponent surface 模式。步骤如下：
  1. 将 NativeImage 对应的 NativeWindow 与解码器绑定（surface 模式）。
  2. 获取解码器输出的纹理。
  3. 通过 OpenGL 将纹理写入 XComponent surface 实现显示。
- 方式二：缓冲模式 + XComponent 表面模式，解码器输出的缓冲区通过 OpenGL 写入 XComponent 表面实现显示。
