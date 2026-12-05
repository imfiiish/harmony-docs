---
title: "ArkGraphics 3D"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-arkgraphics3d-b065
fileName: js-apidiff-arkgraphics3d-b065
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Beta引入的API"
updated: "2026-11-30 09:44:31"
---
# ArkGraphics 3D

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 函数变更 | 类名：Scene； API声明：static load(uri?: Resource): Promise<Scene>; 差异内容：uri?: Resource | 类名：Scene； API声明：static load(uri?: ResourceStr): Promise<Scene>; 差异内容：uri?: ResourceStr | api/graphics3d/Scene.d.ts |
| 属性变更 | 类名：SceneResourceParameters； API声明：uri?: Resource; 差异内容：Resource | 类名：SceneResourceParameters； API声明：uri?: ResourceStr; 差异内容：ResourceStr | api/graphics3d/Scene.d.ts |
| 属性变更 | 类名：SceneResource； API声明：readonly uri?: Resource; 差异内容：Resource | 类名：SceneResource； API声明：readonly uri?: ResourceStr; 差异内容：ResourceStr | api/graphics3d/SceneResources.d.ts |
