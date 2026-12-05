---
title: "AVSession Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-avsessionkit-5111
fileName: js-apidiff-avsessionkit-5111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.1(19) > OS Capabilities > API Change List > APIs Introduced in 5.1.1(19) Beta1"
updated: "2026-09-14 03:12:14"
---
# AVSession Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: avSession; API declaration: enum DecoderType Difference: enum DecoderType | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: DecoderType; API declaration: OH_AVCODEC_MIMETYPE_VIDEO_AVC = "video/avc" Difference: OH_AVCODEC_MIMETYPE_VIDEO_AVC = "video/avc" | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: DecoderType; API declaration: OH_AVCODEC_MIMETYPE_VIDEO_HEVC = "video/hevc" Difference: OH_AVCODEC_MIMETYPE_VIDEO_HEVC = "video/hevc" | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: DecoderType; API declaration: OH_AVCODEC_MIMETYPE_AUDIO_VIVID = "audio/av3a" Difference: OH_AVCODEC_MIMETYPE_AUDIO_VIVID = "audio/av3a" | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: avSession; API declaration: enum ResolutionLevel Difference: enum ResolutionLevel | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: ResolutionLevel; API declaration: RESOLUTION_480P = 0 Difference: RESOLUTION_480P = 0 | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: ResolutionLevel; API declaration: RESOLUTION_720P = 1 Difference: RESOLUTION_720P = 1 | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: ResolutionLevel; API declaration: RESOLUTION_1080P = 2 Difference: RESOLUTION_1080P = 2 | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: ResolutionLevel; API declaration: RESOLUTION_2K = 3 Difference: RESOLUTION_2K = 3 | api/@ohos.multimedia.avsession.d.ts |
| API added | NA | Class Name: ResolutionLevel; API declaration: RESOLUTION_4K = 4 Difference: RESOLUTION_4K = 4 | api/@ohos.multimedia.avsession.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVCastController; API declaration: getSupportedDecoders(): Promise<Array<DecoderType>>; Difference: getSupportedDecoders(): Promise<Array<DecoderType>>; | api/@ohos.multimedia.avsession.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVCastController; API declaration: getRecommendedResolutionLevel(decoderType: DecoderType): Promise<ResolutionLevel>; Difference: getRecommendedResolutionLevel(decoderType: DecoderType): Promise<ResolutionLevel>; | api/@ohos.multimedia.avsession.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVCastController; API declaration: getSupportedHdrCapabilities(): Promise<Array<hdrCapability.HDRFormat>>; Difference: getSupportedHdrCapabilities(): Promise<Array<hdrCapability.HDRFormat>>; | api/@ohos.multimedia.avsession.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AVCastController; API declaration: getSupportedPlaySpeeds(): Promise<Array<number>>; Difference: getSupportedPlaySpeeds(): Promise<Array<number>>; | api/@ohos.multimedia.avsession.d.ts |
