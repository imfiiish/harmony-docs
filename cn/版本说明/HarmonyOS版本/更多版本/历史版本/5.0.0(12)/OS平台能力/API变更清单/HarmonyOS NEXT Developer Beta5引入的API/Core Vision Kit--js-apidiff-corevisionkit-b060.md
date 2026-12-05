---
title: "Core Vision Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-corevisionkit-b060
fileName: js-apidiff-corevisionkit-b060
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Developer Beta5引入的API"
updated: "2026-11-30 09:44:32"
---
# Core Vision Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| syscap变更 | 类名：SkeletonDetector； API声明：static create(): Promise<SkeletonDetector>; 差异内容：SystemCapability.AI.Vision.ObjectDetection | 类名：SkeletonDetector； API声明：static create(): Promise<SkeletonDetector>; 差异内容：SystemCapability.AI.Vision.SkeletonDetection | api/@hms.ai.vision.skeletonDetection.d.ts |
| 错误码变更 | 类名：faceComparator； API声明：function compareFaces(visionInfo1: VisionInfo, visionInfo2: VisionInfo): Promise<FaceCompareResult>; 差异内容：1008400001,1008400002,200,401 | 类名：faceComparator； API声明：function compareFaces(visionInfo1: VisionInfo, visionInfo2: VisionInfo): Promise<FaceCompareResult>; 差异内容：1008400001,1008400002,401 | api/@hms.ai.face.faceComparator.d.ts |
| 错误码变更 | 类名：faceDetector； API声明：function detect(visionInfo: VisionInfo): Promise<Array<Face>>; 差异内容：1008800001,1008800002,200,401 | 类名：faceDetector； API声明：function detect(visionInfo: VisionInfo): Promise<Array<Face>>; 差异内容：1008800001,1008800002,401 | api/@hms.ai.face.faceDetector.d.ts |
| 错误码变更 | 类名：subjectSegmentation； API声明：function doSegmentation(visionInfo: VisionInfo, config?: SegmentationConfig): Promise<SegmentationResult>; 差异内容：1011000001,1011000002,200,401 | 类名：subjectSegmentation； API声明：function doSegmentation(visionInfo: VisionInfo, config?: SegmentationConfig): Promise<SegmentationResult>; 差异内容：1011000001,1011000002,401 | api/@hms.ai.vision.subjectSegmentation.d.ts |
