---
title: "Image Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-imagekit-6003
fileName: js-apidiff-imagekit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:12"
---
# Image Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code changed | Class Name: ImageSource; API declaration: getDelayTimeList(callback: AsyncCallback<Array<number>>): void; Difference: 62980096,62980110,62980113,62980115,62980116,62980118,62980122,62980149 | Class Name: ImageSource; API declaration: getDelayTimeList(callback: AsyncCallback<Array<number>>): void; Difference: 62980096,62980110,62980111,62980115,62980116,62980118,62980122,62980149 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MetadataType; API declaration: GIF_METADATA = 5 Difference: GIF_METADATA = 5 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: enum GifPropertyKey Difference: enum GifPropertyKey | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: GifPropertyKey; API declaration: GIF_DELAY_TIME = 'GifDelayTime' Difference: GIF_DELAY_TIME = 'GifDelayTime' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: GifPropertyKey; API declaration: GIF_DISPOSAL_TYPE = 'GifDisposalType' Difference: GIF_DISPOSAL_TYPE = 'GifDisposalType' | api/@ohos.multimedia.image.d.ts |
| Function with the same name deleted | Class Name: ImageCreator; API declaration: queueImage(interface: Image, callback: AsyncCallback<void>): void; Difference: queueImage(interface: Image, callback: AsyncCallback<void>): void; | Class Name: global; API declaration: Difference: NA | api/@ohos.multimedia.image.d.ts |
| Function with the same name deleted | Class Name: ImageCreator; API declaration: queueImage(interface: Image): Promise<void>; Difference: queueImage(interface: Image): Promise<void>; | Class Name: global; API declaration: Difference: NA | api/@ohos.multimedia.image.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: ImageCreator; API declaration: queueImage(image: Image, callback: AsyncCallback<void>): void; Difference: queueImage(image: Image, callback: AsyncCallback<void>): void; | api/@ohos.multimedia.image.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: ImageCreator; API declaration: queueImage(image: Image): Promise<void>; Difference: queueImage(image: Image): Promise<void>; | api/@ohos.multimedia.image.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: ImageSource; API declaration: createPictureAtIndex(index: number): Promise<Picture>; Difference: createPictureAtIndex(index: number): Promise<Picture>; | api/@ohos.multimedia.image.d.ts |
