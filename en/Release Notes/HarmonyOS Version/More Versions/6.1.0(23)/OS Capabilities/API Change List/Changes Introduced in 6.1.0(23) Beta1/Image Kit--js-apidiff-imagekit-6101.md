---
title: "Image Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-imagekit-6101
fileName: js-apidiff-imagekit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:12"
---
# Image Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: image; API declaration: function createImageReceiver(options?: ImageReceiverOptions): ImageReceiver \| undefined; Difference: function createImageReceiver(options?: ImageReceiverOptions): ImageReceiver \| undefined; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: interface ImageReceiverOptions Difference: interface ImageReceiverOptions | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ImageReceiverOptions; API declaration: size?: Size; Difference: size?: Size; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ImageReceiverOptions; API declaration: capacity?: number; Difference: capacity?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: interface ImageBufferData Difference: interface ImageBufferData | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ImageBufferData; API declaration: readonly rowStride: number[]; Difference: readonly rowStride: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ImageBufferData; API declaration: readonly pixelStride: number[]; Difference: readonly pixelStride: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ImageBufferData; API declaration: readonly byteBuffer: ArrayBuffer; Difference: readonly byteBuffer: ArrayBuffer; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: function createPixelMapFromSurfaceWithTransformation(surfaceId: string, transformEnabled: boolean): Promise<PixelMap>; Difference: function createPixelMapFromSurfaceWithTransformation(surfaceId: string, transformEnabled: boolean): Promise<PixelMap>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: function createPixelMapFromSurfaceWithTransformationSync(surfaceId: string, transformEnabled: boolean): PixelMap; Difference: function createPixelMapFromSurfaceWithTransformationSync(surfaceId: string, transformEnabled: boolean): PixelMap; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: interface HdrComposeOptions Difference: interface HdrComposeOptions | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: HdrComposeOptions; API declaration: desiredPixelFormat?: PixelMapFormat; Difference: desiredPixelFormat?: PixelMapFormat; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: Picture; API declaration: getHdrComposedPixelmapWithOptions(options?: HdrComposeOptions): Promise<PixelMap \| undefined>; Difference: getHdrComposedPixelmapWithOptions(options?: HdrComposeOptions): Promise<PixelMap \| undefined>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MetadataType; API declaration: HEIFS_METADATA = 15 Difference: HEIFS_METADATA = 15 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: Metadata; API declaration: getBlob(): Promise<ArrayBuffer>; Difference: getBlob(): Promise<ArrayBuffer>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: Metadata; API declaration: setBlob(blob: ArrayBuffer): Promise<void>; Difference: setBlob(blob: ArrayBuffer): Promise<void>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: enum HeifsPropertyKey Difference: enum HeifsPropertyKey | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: HeifsPropertyKey; API declaration: HEIFS_DELAY_TIME = 'HeifsDelayTime' Difference: HEIFS_DELAY_TIME = 'HeifsDelayTime' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: class HeifsMetadata Difference: class HeifsMetadata | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: HeifsMetadata; API declaration: readonly heifsDelayTime?: number; Difference: readonly heifsDelayTime?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: HeifsMetadata; API declaration: static createInstance(): HeifsMetadata; Difference: static createInstance(): HeifsMetadata; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: HeifsMetadata; API declaration: getProperties(key: Array<string>): Promise<Record<string, string \| null>>; Difference: getProperties(key: Array<string>): Promise<Record<string, string \| null>>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: HeifsMetadata; API declaration: setProperties(records: Record<string, string \| null>): Promise<void>; Difference: setProperties(records: Record<string, string \| null>): Promise<void>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: HeifsMetadata; API declaration: getAllProperties(): Promise<Record<string, string \| null>>; Difference: getAllProperties(): Promise<Record<string, string \| null>>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: HeifsMetadata; API declaration: clone(): Promise<HeifsMetadata>; Difference: clone(): Promise<HeifsMetadata>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: HeifsMetadata; API declaration: getBlob(): Promise<ArrayBuffer>; Difference: getBlob(): Promise<ArrayBuffer>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: HeifsMetadata; API declaration: setBlob(blob: ArrayBuffer): Promise<void>; Difference: setBlob(blob: ArrayBuffer): Promise<void>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: enum Orientation Difference: enum Orientation | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: Orientation; API declaration: TOP_LEFT = 1 Difference: TOP_LEFT = 1 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: Orientation; API declaration: TOP_RIGHT = 2 Difference: TOP_RIGHT = 2 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: Orientation; API declaration: BOTTOM_RIGHT = 3 Difference: BOTTOM_RIGHT = 3 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: Orientation; API declaration: BOTTOM_LEFT = 4 Difference: BOTTOM_LEFT = 4 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: Orientation; API declaration: LEFT_TOP = 5 Difference: LEFT_TOP = 5 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: Orientation; API declaration: RIGHT_TOP = 6 Difference: RIGHT_TOP = 6 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: Orientation; API declaration: RIGHT_BOTTOM = 7 Difference: RIGHT_BOTTOM = 7 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: Orientation; API declaration: LEFT_BOTTOM = 8 Difference: LEFT_BOTTOM = 8 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: class ExifMetadata Difference: class ExifMetadata | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: newSubfileType?: number; Difference: newSubfileType?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: subfileType?: number; Difference: subfileType?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: imageWidth?: number; Difference: imageWidth?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: imageLength?: number; Difference: imageLength?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: bitsPerSample?: number[]; Difference: bitsPerSample?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: compression?: number; Difference: compression?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: photometricInterpretation?: number; Difference: photometricInterpretation?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: imageDescription?: string; Difference: imageDescription?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: make?: string; Difference: make?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: model?: string; Difference: model?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: stripOffsets?: number[]; Difference: stripOffsets?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: orientation?: Orientation; Difference: orientation?: Orientation; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: samplesPerPixel?: number; Difference: samplesPerPixel?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: rowsPerStrip?: number; Difference: rowsPerStrip?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: stripByteCounts?: number[]; Difference: stripByteCounts?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: xResolution?: number; Difference: xResolution?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: yResolution?: number; Difference: yResolution?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: planarConfiguration?: number; Difference: planarConfiguration?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: resolutionUnit?: number; Difference: resolutionUnit?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: transferFunction?: string; Difference: transferFunction?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: software?: string; Difference: software?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: dateTime?: string; Difference: dateTime?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: artist?: string; Difference: artist?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: whitePoint?: number[]; Difference: whitePoint?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: primaryChromaticities?: number[]; Difference: primaryChromaticities?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: photoMode?: number; Difference: photoMode?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: jpegInterchangeFormat?: number; Difference: jpegInterchangeFormat?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: jpegInterchangeFormatLength?: number; Difference: jpegInterchangeFormatLength?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: yCbCrCoefficients?: number[]; Difference: yCbCrCoefficients?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: yCbCrSubSampling?: number[]; Difference: yCbCrSubSampling?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: yCbCrPositioning?: number; Difference: yCbCrPositioning?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: referenceBlackWhite?: number[]; Difference: referenceBlackWhite?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: copyright?: string; Difference: copyright?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: exposureTime?: number; Difference: exposureTime?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: fNumber?: number; Difference: fNumber?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: exposureProgram?: number; Difference: exposureProgram?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: spectralSensitivity?: string; Difference: spectralSensitivity?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsVersionID?: number[]; Difference: gpsVersionID?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsLatitudeRef?: string; Difference: gpsLatitudeRef?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsLatitude?: number[]; Difference: gpsLatitude?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsLongitudeRef?: string; Difference: gpsLongitudeRef?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsLongitude?: number[]; Difference: gpsLongitude?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsAltitudeRef?: number; Difference: gpsAltitudeRef?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsAltitude?: number; Difference: gpsAltitude?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsTimestamp?: number[]; Difference: gpsTimestamp?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsSatellites?: string; Difference: gpsSatellites?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsStatus?: string; Difference: gpsStatus?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsMeasureMode?: string; Difference: gpsMeasureMode?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsDop?: number; Difference: gpsDop?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsSpeedRef?: string; Difference: gpsSpeedRef?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsSpeed?: number; Difference: gpsSpeed?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsTrackRef?: string; Difference: gpsTrackRef?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsTrack?: number; Difference: gpsTrack?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsImgDirectionRef?: string; Difference: gpsImgDirectionRef?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsImgDirection?: number; Difference: gpsImgDirection?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsMapDatum?: string; Difference: gpsMapDatum?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsDestLatitudeRef?: string; Difference: gpsDestLatitudeRef?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsDestLatitude?: number[]; Difference: gpsDestLatitude?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsDestLongitudeRef?: string; Difference: gpsDestLongitudeRef?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsDestLongitude?: number[]; Difference: gpsDestLongitude?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsDestBearingRef?: string; Difference: gpsDestBearingRef?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsDestBearing?: number; Difference: gpsDestBearing?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsDestDistanceRef?: string; Difference: gpsDestDistanceRef?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsDestDistance?: number; Difference: gpsDestDistance?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsProcessingMethod?: string; Difference: gpsProcessingMethod?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsAreaInformation?: string; Difference: gpsAreaInformation?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsDateStamp?: string; Difference: gpsDateStamp?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsDifferential?: number; Difference: gpsDifferential?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gpsHPositioningError?: number; Difference: gpsHPositioningError?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: isoSpeedRatings?: number; Difference: isoSpeedRatings?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: photographicSensitivity?: number[]; Difference: photographicSensitivity?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: oecf?: ArrayBuffer; Difference: oecf?: ArrayBuffer; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: sensitivityType?: number; Difference: sensitivityType?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: standardOutputSensitivity?: number; Difference: standardOutputSensitivity?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: recommendedExposureIndex?: number; Difference: recommendedExposureIndex?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: isoSpeedLatitudeyyy?: number; Difference: isoSpeedLatitudeyyy?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: isoSpeedLatitudezzz?: number; Difference: isoSpeedLatitudezzz?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: exifVersion?: string; Difference: exifVersion?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: dateTimeOriginal?: string; Difference: dateTimeOriginal?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: dateTimeDigitized?: string; Difference: dateTimeDigitized?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: offsetTime?: string; Difference: offsetTime?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: offsetTimeOriginal?: string; Difference: offsetTimeOriginal?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: offsetTimeDigitized?: string; Difference: offsetTimeDigitized?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: componentsConfiguration?: string; Difference: componentsConfiguration?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: compressedBitsPerPixel?: number; Difference: compressedBitsPerPixel?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: shutterSpeedValue?: number; Difference: shutterSpeedValue?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: apertureValue?: number; Difference: apertureValue?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: brightnessValue?: number; Difference: brightnessValue?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: exposureBiasValue?: number; Difference: exposureBiasValue?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: maxApertureValue?: number; Difference: maxApertureValue?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: subjectDistance?: number; Difference: subjectDistance?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: meteringMode?: number; Difference: meteringMode?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: lightSource?: number; Difference: lightSource?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: flash?: number; Difference: flash?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: focalLength?: number; Difference: focalLength?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: subjectArea?: number[]; Difference: subjectArea?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: makerNote?: ArrayBuffer; Difference: makerNote?: ArrayBuffer; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: userComment?: string; Difference: userComment?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: subsecTime?: string; Difference: subsecTime?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: subsecTimeOriginal?: string; Difference: subsecTimeOriginal?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: subsecTimeDigitized?: string; Difference: subsecTimeDigitized?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: flashpixVersion?: string; Difference: flashpixVersion?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: colorSpace?: number; Difference: colorSpace?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: pixelXDimension?: number; Difference: pixelXDimension?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: pixelYDimension?: number; Difference: pixelYDimension?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: relatedSoundFile?: string; Difference: relatedSoundFile?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: flashEnergy?: number; Difference: flashEnergy?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: spatialFrequencyResponse?: ArrayBuffer; Difference: spatialFrequencyResponse?: ArrayBuffer; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: focalPlaneXResolution?: number; Difference: focalPlaneXResolution?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: focalPlaneYResolution?: number; Difference: focalPlaneYResolution?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: focalPlaneResolutionUnit?: number; Difference: focalPlaneResolutionUnit?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: subjectLocation?: number[]; Difference: subjectLocation?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: exposureIndex?: number; Difference: exposureIndex?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: sensingMethod?: number; Difference: sensingMethod?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: fileSource?: ArrayBuffer; Difference: fileSource?: ArrayBuffer; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: sceneType?: ArrayBuffer; Difference: sceneType?: ArrayBuffer; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: cfaPattern?: ArrayBuffer; Difference: cfaPattern?: ArrayBuffer; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: customRendered?: number; Difference: customRendered?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: exposureMode?: number; Difference: exposureMode?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: whiteBalance?: number; Difference: whiteBalance?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: digitalZoomRatio?: number; Difference: digitalZoomRatio?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: focalLengthIn35mmFilm?: number; Difference: focalLengthIn35mmFilm?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: sceneCaptureType?: number; Difference: sceneCaptureType?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gainControl?: number; Difference: gainControl?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: contrast?: number; Difference: contrast?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: saturation?: number; Difference: saturation?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: sharpness?: number; Difference: sharpness?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: deviceSettingDescription?: ArrayBuffer; Difference: deviceSettingDescription?: ArrayBuffer; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: subjectDistanceRange?: number; Difference: subjectDistanceRange?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: imageUniqueId?: string; Difference: imageUniqueId?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: cameraOwnerName?: string; Difference: cameraOwnerName?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: bodySerialNumber?: string; Difference: bodySerialNumber?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: lensSpecification?: number[]; Difference: lensSpecification?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: lensMake?: string; Difference: lensMake?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: lensModel?: string; Difference: lensModel?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: lensSerialNumber?: string; Difference: lensSerialNumber?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: compositeImage?: number; Difference: compositeImage?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: sourceImageNumberOfCompositeImage?: number[]; Difference: sourceImageNumberOfCompositeImage?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: sourceExposureTimesOfCompositeImage?: ArrayBuffer; Difference: sourceExposureTimesOfCompositeImage?: ArrayBuffer; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: gamma?: number; Difference: gamma?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: static createInstance(): ExifMetadata; Difference: static createInstance(): ExifMetadata; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: getProperties(key: Array<string>): Promise<Record<string, string \| null>>; Difference: getProperties(key: Array<string>): Promise<Record<string, string \| null>>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: setProperties(records: Record<string, string \| null>): Promise<void>; Difference: setProperties(records: Record<string, string \| null>): Promise<void>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: getAllProperties(): Promise<Record<string, string \| null>>; Difference: getAllProperties(): Promise<Record<string, string \| null>>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: clone(): Promise<ExifMetadata>; Difference: clone(): Promise<ExifMetadata>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: getBlob(): Promise<ArrayBuffer>; Difference: getBlob(): Promise<ArrayBuffer>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ExifMetadata; API declaration: setBlob(blob: ArrayBuffer): Promise<void>; Difference: setBlob(blob: ArrayBuffer): Promise<void>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: const XMAGE_WATERMARK_MODE_AT_THE_BOTTOM: number = 9; Difference: const XMAGE_WATERMARK_MODE_AT_THE_BOTTOM: number = 9; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: const XMAGE_WATERMARK_MODE_BORDER: number = 10; Difference: const XMAGE_WATERMARK_MODE_BORDER: number = 10; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: const CAPTURE_MODE_PROFESSIONAL: number = 2; Difference: const CAPTURE_MODE_PROFESSIONAL: number = 2; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: const CAPTURE_MODE_FRONT_LENS_NIGHT_VIEW: number = 7; Difference: const CAPTURE_MODE_FRONT_LENS_NIGHT_VIEW: number = 7; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: const CAPTURE_MODE_PANORAMA: number = 8; Difference: const CAPTURE_MODE_PANORAMA: number = 8; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: const CAPTURE_MODE_TAIL_LIGHT: number = 9; Difference: const CAPTURE_MODE_TAIL_LIGHT: number = 9; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: const CAPTURE_MODE_LIGHT_GRAFFITI: number = 10; Difference: const CAPTURE_MODE_LIGHT_GRAFFITI: number = 10; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: const CAPTURE_MODE_SILKY_WATER: number = 11; Difference: const CAPTURE_MODE_SILKY_WATER: number = 11; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: const CAPTURE_MODE_STAR_TRACK: number = 12; Difference: const CAPTURE_MODE_STAR_TRACK: number = 12; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: const CAPTURE_MODE_WIDEAPERTURE: number = 19; Difference: const CAPTURE_MODE_WIDEAPERTURE: number = 19; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: const CAPTURE_MODE_MOVING_PHOTO: number = 20; Difference: const CAPTURE_MODE_MOVING_PHOTO: number = 20; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: const CAPTURE_MODE_PORTRAIT: number = 23; Difference: const CAPTURE_MODE_PORTRAIT: number = 23; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: const CAPTURE_MODE_REAR_LENS_NIGHT_VIEW: number = 42; Difference: const CAPTURE_MODE_REAR_LENS_NIGHT_VIEW: number = 42; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: const CAPTURE_MODE_SUPER_MACRO: number = 47; Difference: const CAPTURE_MODE_SUPER_MACRO: number = 47; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: const CAPTURE_MODE_SNAP_SHOT: number = 62; Difference: const CAPTURE_MODE_SNAP_SHOT: number = 62; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: enum FocusMode Difference: enum FocusMode | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: FocusMode; API declaration: AF_A = 0 Difference: AF_A = 0 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: FocusMode; API declaration: AF_S = 1 Difference: AF_S = 1 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: FocusMode; API declaration: AF_C = 2 Difference: AF_C = 2 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: FocusMode; API declaration: MF = 3 Difference: MF = 3 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: enum XmageColorMode Difference: enum XmageColorMode | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: XmageColorMode; API declaration: NORMAL = 0 Difference: NORMAL = 0 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: XmageColorMode; API declaration: BRIGHT = 1 Difference: BRIGHT = 1 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: XmageColorMode; API declaration: SOFT = 2 Difference: SOFT = 2 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: XmageColorMode; API declaration: MONO = 3 Difference: MONO = 3 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: class MakerNoteHuaweiMetadata Difference: class MakerNoteHuaweiMetadata | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: isXmageSupported?: boolean; Difference: isXmageSupported?: boolean; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: xmageWatermarkMode?: number; Difference: xmageWatermarkMode?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: xmageLeft?: number; Difference: xmageLeft?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: xmageTop?: number; Difference: xmageTop?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: xmageRight?: number; Difference: xmageRight?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: xmageBottom?: number; Difference: xmageBottom?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: xmageColorMode?: XmageColorMode; Difference: xmageColorMode?: XmageColorMode; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: isCloudEnhanced?: boolean; Difference: isCloudEnhanced?: boolean; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: cloudLabel?: string; Difference: cloudLabel?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: isWindSnapshot?: boolean; Difference: isWindSnapshot?: boolean; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: sceneVersion?: number; Difference: sceneVersion?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: sceneFoodConfidence?: number; Difference: sceneFoodConfidence?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: sceneStageConfidence?: number; Difference: sceneStageConfidence?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: sceneBlueSkyConfidence?: number; Difference: sceneBlueSkyConfidence?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: sceneGreenPlantConfidence?: number; Difference: sceneGreenPlantConfidence?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: sceneBeachConfidence?: number; Difference: sceneBeachConfidence?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: sceneSnowConfidence?: number; Difference: sceneSnowConfidence?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: sceneSunsetConfidence?: number; Difference: sceneSunsetConfidence?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: sceneFlowersConfidence?: number; Difference: sceneFlowersConfidence?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: sceneNightConfidence?: number; Difference: sceneNightConfidence?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: sceneTextConfidence?: number; Difference: sceneTextConfidence?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: faceCount?: number; Difference: faceCount?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: faceConfidences?: number[]; Difference: faceConfidences?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: faceSmileScores?: number[]; Difference: faceSmileScores?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: captureMode?: number; Difference: captureMode?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: burstNumber?: number; Difference: burstNumber?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: isFrontCamera?: boolean; Difference: isFrontCamera?: boolean; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: rollAngle?: number; Difference: rollAngle?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: pitchAngle?: number; Difference: pitchAngle?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: physicalAperture?: number; Difference: physicalAperture?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: focusMode?: FocusMode; Difference: focusMode?: FocusMode; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: static createInstance(): MakerNoteHuaweiMetadata; Difference: static createInstance(): MakerNoteHuaweiMetadata; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: getProperties(key: Array<string>): Promise<Record<string, string \| null>>; Difference: getProperties(key: Array<string>): Promise<Record<string, string \| null>>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: setProperties(records: Record<string, string \| null>): Promise<void>; Difference: setProperties(records: Record<string, string \| null>): Promise<void>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: getAllProperties(): Promise<Record<string, string \| null>>; Difference: getAllProperties(): Promise<Record<string, string \| null>>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: clone(): Promise<MakerNoteHuaweiMetadata>; Difference: clone(): Promise<MakerNoteHuaweiMetadata>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: getBlob(): Promise<ArrayBuffer>; Difference: getBlob(): Promise<ArrayBuffer>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MakerNoteHuaweiMetadata; API declaration: setBlob(blob: ArrayBuffer): Promise<void>; Difference: setBlob(blob: ArrayBuffer): Promise<void>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: interface ImageMetadata Difference: interface ImageMetadata | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ImageMetadata; API declaration: exifMetadata?: ExifMetadata; Difference: exifMetadata?: ExifMetadata; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ImageMetadata; API declaration: makerNoteHuaweiMetadata?: MakerNoteHuaweiMetadata; Difference: makerNoteHuaweiMetadata?: MakerNoteHuaweiMetadata; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ImageMetadata; API declaration: heifsMetadata?: HeifsMetadata; Difference: heifsMetadata?: HeifsMetadata; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ImageSource; API declaration: readImageMetadata(propertyKeys?: string[], index?: number): Promise<ImageMetadata>; Difference: readImageMetadata(propertyKeys?: string[], index?: number): Promise<ImageMetadata>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ImageSource; API declaration: writeImageMetadata(imageMetadata: ImageMetadata): Promise<void>; Difference: writeImageMetadata(imageMetadata: ImageMetadata): Promise<void>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: Image; API declaration: readonly colorSpace: colorSpaceManager.ColorSpace; Difference: readonly colorSpace: colorSpaceManager.ColorSpace; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: Image; API declaration: getBufferData(): ImageBufferData \| null; Difference: getBufferData(): ImageBufferData \| null; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: Image; API declaration: getMetadata(key: HdrMetadataKey): HdrMetadataValue \| null; Difference: getMetadata(key: HdrMetadataKey): HdrMetadataValue \| null; | api/@ohos.multimedia.image.d.ts |
