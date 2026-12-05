---
title: "Camera Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-camerakit-6004
fileName: js-apidiff-camerakit-6004
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta5"
updated: "2026-09-14 03:12:10"
---
# Camera Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: PhotoSession; API declaration: on(type: 'macroStatusChanged', callback: AsyncCallback<boolean>): void; Difference: on(type: 'macroStatusChanged', callback: AsyncCallback<boolean>): void; | api/@ohos.multimedia.camera.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: PhotoSession; API declaration: off(type: 'macroStatusChanged', callback?: AsyncCallback<boolean>): void; Difference: off(type: 'macroStatusChanged', callback?: AsyncCallback<boolean>): void; | api/@ohos.multimedia.camera.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: VideoSession; API declaration: on(type: 'macroStatusChanged', callback: AsyncCallback<boolean>): void; Difference: on(type: 'macroStatusChanged', callback: AsyncCallback<boolean>): void; | api/@ohos.multimedia.camera.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: VideoSession; API declaration: off(type: 'macroStatusChanged', callback?: AsyncCallback<boolean>): void; Difference: off(type: 'macroStatusChanged', callback?: AsyncCallback<boolean>): void; | api/@ohos.multimedia.camera.d.ts |
