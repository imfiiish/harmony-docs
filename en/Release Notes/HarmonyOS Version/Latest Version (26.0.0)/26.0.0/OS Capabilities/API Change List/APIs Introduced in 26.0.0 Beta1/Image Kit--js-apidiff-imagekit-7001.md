---
title: "Image Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-imagekit-7001
fileName: js-apidiff-imagekit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:06"
---
# Image Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：PixelMapFormat； API declaration：ALPHA_U8 = 15 Difference：ALPHA_U8 = 15 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PackingOption； API declaration：maxEmbedThumbnailDimension?: number; Difference：maxEmbedThumbnailDimension?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：image； API declaration：function createPixelMapFromPixels(pixels: ArrayBuffer, param: InitializationOptions): Promise<PixelMap>; Difference：function createPixelMapFromPixels(pixels: ArrayBuffer, param: InitializationOptions): Promise<PixelMap>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：image； API declaration：function createPixelMapFromPixelsSync(pixels: ArrayBuffer, param: InitializationOptions): PixelMap; Difference：function createPixelMapFromPixelsSync(pixels: ArrayBuffer, param: InitializationOptions): PixelMap; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：image； API declaration：function createEmptyPixelMap(param: InitializationOptions): PixelMap; Difference：function createEmptyPixelMap(param: InitializationOptions): PixelMap; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PixelMap； API declaration：readAllPixelsToBuffer(dst: ArrayBuffer): Promise<void>; Difference：readAllPixelsToBuffer(dst: ArrayBuffer): Promise<void>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PixelMap； API declaration：readAllPixelsToBufferSync(dst: ArrayBuffer): void; Difference：readAllPixelsToBufferSync(dst: ArrayBuffer): void; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PixelMap； API declaration：readPixelsToArea(area: PositionArea): Promise<void>; Difference：readPixelsToArea(area: PositionArea): Promise<void>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PixelMap； API declaration：readPixelsToAreaSync(area: PositionArea): void; Difference：readPixelsToAreaSync(area: PositionArea): void; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PixelMap； API declaration：writePixelsFromArea(area: PositionArea): Promise<void>; Difference：writePixelsFromArea(area: PositionArea): Promise<void>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PixelMap； API declaration：writePixelsFromAreaSync(area: PositionArea): void; Difference：writePixelsFromAreaSync(area: PositionArea): void; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PixelMap； API declaration：writeAllPixelsFromBuffer(src: ArrayBuffer): Promise<void>; Difference：writeAllPixelsFromBuffer(src: ArrayBuffer): Promise<void>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PixelMap； API declaration：writeAllPixelsFromBufferSync(src: ArrayBuffer): void; Difference：writeAllPixelsFromBufferSync(src: ArrayBuffer): void; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PixelMap； API declaration：setOpacity(value: number): Promise<void>; Difference：setOpacity(value: number): Promise<void>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PixelMap； API declaration：setOpacitySync(value: number): void; Difference：setOpacitySync(value: number): void; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PixelMap； API declaration：extractAlphaPixelMap(): Promise<PixelMap>; Difference：extractAlphaPixelMap(): Promise<PixelMap>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PixelMap； API declaration：extractAlphaPixelMapSync(): PixelMap; Difference：extractAlphaPixelMapSync(): PixelMap; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PixelMap； API declaration：applyScale(x: number, y: number, level?: AntiAliasingLevel): Promise<void>; Difference：applyScale(x: number, y: number, level?: AntiAliasingLevel): Promise<void>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PixelMap； API declaration：applyScaleSync(x: number, y: number, level?: AntiAliasingLevel): void; Difference：applyScaleSync(x: number, y: number, level?: AntiAliasingLevel): void; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PixelMap； API declaration：applyTranslate(x: number, y: number): Promise<void>; Difference：applyTranslate(x: number, y: number): Promise<void>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PixelMap； API declaration：applyTranslateSync(x: number, y: number): void; Difference：applyTranslateSync(x: number, y: number): void; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PixelMap； API declaration：applyRotate(angle: number): Promise<void>; Difference：applyRotate(angle: number): Promise<void>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PixelMap； API declaration：applyRotateSync(angle: number): void; Difference：applyRotateSync(angle: number): void; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PixelMap； API declaration：applyFlip(horizontal: boolean, vertical: boolean): Promise<void>; Difference：applyFlip(horizontal: boolean, vertical: boolean): Promise<void>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PixelMap； API declaration：applyFlipSync(horizontal: boolean, vertical: boolean): void; Difference：applyFlipSync(horizontal: boolean, vertical: boolean): void; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PixelMap； API declaration：applyCrop(region: Region): Promise<void>; Difference：applyCrop(region: Region): Promise<void>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PixelMap； API declaration：applyCropSync(region: Region): void; Difference：applyCropSync(region: Region): void; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：MetadataType； API declaration：PNG_METADATA = 19 Difference：PNG_METADATA = 19 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：MetadataType； API declaration：JFIF_METADATA = 20 Difference：JFIF_METADATA = 20 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：MetadataType； API declaration：TIFF_METADATA = 21 Difference：TIFF_METADATA = 21 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：MetadataType； API declaration：XMP_METADATA = 22 Difference：XMP_METADATA = 22 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：MetadataType； API declaration：AVIS_METADATA = 23 Difference：AVIS_METADATA = 23 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：GifPropertyKey； API declaration：GIF_HAS_GLOBAL_COLOR_MAP = 'GifHasGlobalColorMap' Difference：GIF_HAS_GLOBAL_COLOR_MAP = 'GifHasGlobalColorMap' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：GifPropertyKey； API declaration：GIF_CANVAS_WIDTH = 'GifCanvasWidth' Difference：GIF_CANVAS_WIDTH = 'GifCanvasWidth' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：GifPropertyKey； API declaration：GIF_CANVAS_HEIGHT = 'GifCanvasHeight' Difference：GIF_CANVAS_HEIGHT = 'GifCanvasHeight' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：GifPropertyKey； API declaration：GIF_LOOP_COUNT = 'GifLoopCount' Difference：GIF_LOOP_COUNT = 'GifLoopCount' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：GifPropertyKey； API declaration：GIF_UNCLAMPED_DELAY_TIME = 'GifUnclampedDelayTime' Difference：GIF_UNCLAMPED_DELAY_TIME = 'GifUnclampedDelayTime' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：HeifsPropertyKey； API declaration：HEIFS_UNCLAMPED_DELAY_TIME = 'HeifsUnclampedDelayTime' Difference：HEIFS_UNCLAMPED_DELAY_TIME = 'HeifsUnclampedDelayTime' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：HeifsPropertyKey； API declaration：HEIFS_CANVAS_HEIGHT = 'HeifsCanvasHeight' Difference：HEIFS_CANVAS_HEIGHT = 'HeifsCanvasHeight' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：HeifsPropertyKey； API declaration：HEIFS_CANVAS_WIDTH = 'HeifsCanvasWidth' Difference：HEIFS_CANVAS_WIDTH = 'HeifsCanvasWidth' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：image； API declaration：enum TiffPropertyKey Difference：enum TiffPropertyKey | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffPropertyKey； API declaration：DOCUMENT_NAME = 'TiffDocumentName' Difference：DOCUMENT_NAME = 'TiffDocumentName' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffPropertyKey； API declaration：PHOTOMETRIC_INTERPRETATION = 'TiffPhotometricInterpretation' Difference：PHOTOMETRIC_INTERPRETATION = 'TiffPhotometricInterpretation' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffPropertyKey； API declaration：ORIENTATION = 'TiffOrientation' Difference：ORIENTATION = 'TiffOrientation' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffPropertyKey； API declaration：RESOLUTION_UNIT = 'TiffResolutionUnit' Difference：RESOLUTION_UNIT = 'TiffResolutionUnit' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffPropertyKey； API declaration：COPYRIGHT = 'TiffCopyright' Difference：COPYRIGHT = 'TiffCopyright' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffPropertyKey； API declaration：DATE_TIME = 'TiffDateTime' Difference：DATE_TIME = 'TiffDateTime' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffPropertyKey； API declaration：IMAGE_DESCRIPTION = 'TiffImageDescription' Difference：IMAGE_DESCRIPTION = 'TiffImageDescription' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffPropertyKey； API declaration：Y_RESOLUTION = 'TiffYResolution' Difference：Y_RESOLUTION = 'TiffYResolution' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffPropertyKey； API declaration：X_RESOLUTION = 'TiffXResolution' Difference：X_RESOLUTION = 'TiffXResolution' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffPropertyKey； API declaration：WHITE_POINT = 'TiffWhitePoint' Difference：WHITE_POINT = 'TiffWhitePoint' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffPropertyKey； API declaration：TILE_LENGTH = 'TiffTileLength' Difference：TILE_LENGTH = 'TiffTileLength' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffPropertyKey； API declaration：TRANSFER_FUNCTION = 'TiffTransferFunction' Difference：TRANSFER_FUNCTION = 'TiffTransferFunction' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffPropertyKey； API declaration：TILE_WIDTH = 'TiffTileWidth' Difference：TILE_WIDTH = 'TiffTileWidth' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffPropertyKey； API declaration：MAKE = 'TiffMake' Difference：MAKE = 'TiffMake' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffPropertyKey； API declaration：MODEL = 'TiffModel' Difference：MODEL = 'TiffModel' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffPropertyKey； API declaration：HOST_COMPUTER = 'TiffHostComputer' Difference：HOST_COMPUTER = 'TiffHostComputer' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffPropertyKey； API declaration：COMPRESSION = 'TiffCompression' Difference：COMPRESSION = 'TiffCompression' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffPropertyKey； API declaration：SOFTWARE = 'TiffSoftware' Difference：SOFTWARE = 'TiffSoftware' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffPropertyKey； API declaration：PRIMARY_CHROMATICITIES = 'TiffPrimaryChromaticities' Difference：PRIMARY_CHROMATICITIES = 'TiffPrimaryChromaticities' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffPropertyKey； API declaration：ARTIST = 'TiffArtist' Difference：ARTIST = 'TiffArtist' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：image； API declaration：enum JfifPropertyKey Difference：enum JfifPropertyKey | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：JfifPropertyKey； API declaration：DENSITY_UNIT = 'JfifDensityUnit' Difference：DENSITY_UNIT = 'JfifDensityUnit' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：JfifPropertyKey； API declaration：X_DENSITY = 'JfifXDensity' Difference：X_DENSITY = 'JfifXDensity' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：JfifPropertyKey； API declaration：Y_DENSITY = 'JfifYDensity' Difference：Y_DENSITY = 'JfifYDensity' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：JfifPropertyKey； API declaration：VERSION = 'JfifVersion' Difference：VERSION = 'JfifVersion' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：JfifPropertyKey； API declaration：IS_PROGRESSIVE = 'JfifIsProgressive' Difference：IS_PROGRESSIVE = 'JfifIsProgressive' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：image； API declaration：enum PngPropertyKey Difference：enum PngPropertyKey | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngPropertyKey； API declaration：X_PIXELS_PER_METER = 'PngXPixelsPerMeter' Difference：X_PIXELS_PER_METER = 'PngXPixelsPerMeter' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngPropertyKey； API declaration：MODIFICATION_TIME = 'PngModificationTime' Difference：MODIFICATION_TIME = 'PngModificationTime' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngPropertyKey； API declaration：SOFTWARE = 'PngSoftware' Difference：SOFTWARE = 'PngSoftware' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngPropertyKey； API declaration：COPYRIGHT = 'PngCopyright' Difference：COPYRIGHT = 'PngCopyright' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngPropertyKey； API declaration：CREATION_TIME = 'PngCreationTime' Difference：CREATION_TIME = 'PngCreationTime' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngPropertyKey； API declaration：SRGB_INTENT = 'PngSRGBIntent' Difference：SRGB_INTENT = 'PngSRGBIntent' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngPropertyKey； API declaration：AUTHOR = 'PngAuthor' Difference：AUTHOR = 'PngAuthor' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngPropertyKey； API declaration：INTERLACE_TYPE = 'PngInterlaceType' Difference：INTERLACE_TYPE = 'PngInterlaceType' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngPropertyKey； API declaration：WARNING = 'PngWarning' Difference：WARNING = 'PngWarning' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngPropertyKey； API declaration：Y_PIXELS_PER_METER = 'PngYPixelsPerMeter' Difference：Y_PIXELS_PER_METER = 'PngYPixelsPerMeter' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngPropertyKey； API declaration：GAMMA = 'PngGamma' Difference：GAMMA = 'PngGamma' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngPropertyKey； API declaration：CHROMATICITIES = 'PngChromaticities' Difference：CHROMATICITIES = 'PngChromaticities' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngPropertyKey； API declaration：DESCRIPTION = 'PngDescription' Difference：DESCRIPTION = 'PngDescription' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngPropertyKey； API declaration：TITLE = 'PngTitle' Difference：TITLE = 'PngTitle' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngPropertyKey； API declaration：COMMENT = 'PngComment' Difference：COMMENT = 'PngComment' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngPropertyKey； API declaration：DISCLAIMER = 'PngDisclaimer' Difference：DISCLAIMER = 'PngDisclaimer' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：HeifsMetadata； API declaration：readonly heifsCanvasHeight?: number; Difference：readonly heifsCanvasHeight?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：HeifsMetadata； API declaration：readonly heifsCanvasWidth?: number; Difference：readonly heifsCanvasWidth?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：HeifsMetadata； API declaration：readonly heifsUnclampedDelayTime?: number; Difference：readonly heifsUnclampedDelayTime?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：image； API declaration：class JfifMetadata Difference：class JfifMetadata | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：JfifMetadata； API declaration：readonly densityUnit?: number; Difference：readonly densityUnit?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：JfifMetadata； API declaration：readonly xDensity?: number; Difference：readonly xDensity?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：JfifMetadata； API declaration：readonly yDensity?: number; Difference：readonly yDensity?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：JfifMetadata； API declaration：readonly isProgressive?: boolean; Difference：readonly isProgressive?: boolean; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：JfifMetadata； API declaration：readonly version?: number[]; Difference：readonly version?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：image； API declaration：class GifMetadata Difference：class GifMetadata | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：GifMetadata； API declaration：readonly delayTime?: number; Difference：readonly delayTime?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：GifMetadata； API declaration：readonly unclampedDelayTime?: number; Difference：readonly unclampedDelayTime?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：GifMetadata； API declaration：readonly hasGlobalColorMap?: boolean; Difference：readonly hasGlobalColorMap?: boolean; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：GifMetadata； API declaration：readonly loopCount?: number; Difference：readonly loopCount?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：GifMetadata； API declaration：readonly disposalType?: number; Difference：readonly disposalType?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：GifMetadata； API declaration：readonly canvasHeight?: number; Difference：readonly canvasHeight?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：GifMetadata； API declaration：readonly canvasWidth?: number; Difference：readonly canvasWidth?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：image； API declaration：class TiffMetadata Difference：class TiffMetadata | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffMetadata； API declaration：readonly primaryChromaticities?: number[]; Difference：readonly primaryChromaticities?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffMetadata； API declaration：readonly tileWidth?: number; Difference：readonly tileWidth?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffMetadata； API declaration：readonly tileLength?: number; Difference：readonly tileLength?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffMetadata； API declaration：readonly dateTime?: string; Difference：readonly dateTime?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffMetadata； API declaration：readonly make?: string; Difference：readonly make?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffMetadata； API declaration：readonly photometricInterpretation?: number; Difference：readonly photometricInterpretation?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffMetadata； API declaration：readonly whitePoint?: number[]; Difference：readonly whitePoint?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffMetadata； API declaration：readonly documentName?: string; Difference：readonly documentName?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffMetadata； API declaration：readonly imageDescription?: string; Difference：readonly imageDescription?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffMetadata； API declaration：readonly software?: string; Difference：readonly software?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffMetadata； API declaration：readonly xResolution?: number; Difference：readonly xResolution?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffMetadata； API declaration：readonly yResolution?: number; Difference：readonly yResolution?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffMetadata； API declaration：readonly hostComputer?: string; Difference：readonly hostComputer?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffMetadata； API declaration：readonly transferFunction?: string; Difference：readonly transferFunction?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffMetadata； API declaration：readonly artist?: string; Difference：readonly artist?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffMetadata； API declaration：readonly orientation?: Orientation; Difference：readonly orientation?: Orientation; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffMetadata； API declaration：readonly model?: string; Difference：readonly model?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffMetadata； API declaration：readonly resolutionUnit?: number; Difference：readonly resolutionUnit?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffMetadata； API declaration：readonly compression?: number; Difference：readonly compression?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：TiffMetadata； API declaration：readonly copyright?: string; Difference：readonly copyright?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：image； API declaration：class PngMetadata Difference：class PngMetadata | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngMetadata； API declaration：readonly xPixelsPerMeter?: number; Difference：readonly xPixelsPerMeter?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngMetadata； API declaration：readonly software?: string; Difference：readonly software?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngMetadata； API declaration：readonly disclaimer?: string; Difference：readonly disclaimer?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngMetadata； API declaration：readonly description?: string; Difference：readonly description?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngMetadata； API declaration：readonly copyright?: string; Difference：readonly copyright?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngMetadata； API declaration：readonly interlaceType?: number; Difference：readonly interlaceType?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngMetadata； API declaration：readonly comment?: string; Difference：readonly comment?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngMetadata； API declaration：readonly author?: string; Difference：readonly author?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngMetadata； API declaration：readonly chromaticities?: number[]; Difference：readonly chromaticities?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngMetadata； API declaration：readonly creationTime?: string; Difference：readonly creationTime?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngMetadata； API declaration：readonly modificationTime?: string; Difference：readonly modificationTime?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngMetadata； API declaration：readonly gamma?: number; Difference：readonly gamma?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngMetadata； API declaration：readonly yPixelsPerMeter?: number; Difference：readonly yPixelsPerMeter?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngMetadata； API declaration：readonly sRGBIntent?: number; Difference：readonly sRGBIntent?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngMetadata； API declaration：readonly title?: string; Difference：readonly title?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：PngMetadata； API declaration：readonly warning?: string; Difference：readonly warning?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：image； API declaration：enum XMPTagType Difference：enum XMPTagType | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：XMPTagType； API declaration：UNKNOWN = 0 Difference：UNKNOWN = 0 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：XMPTagType； API declaration：STRING = 1 Difference：STRING = 1 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：XMPTagType； API declaration：UNORDERED_ARRAY = 2 Difference：UNORDERED_ARRAY = 2 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：XMPTagType； API declaration：ORDERED_ARRAY = 3 Difference：ORDERED_ARRAY = 3 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：XMPTagType； API declaration：ALTERNATE_ARRAY = 4 Difference：ALTERNATE_ARRAY = 4 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：XMPTagType； API declaration：ALTERNATE_TEXT = 5 Difference：ALTERNATE_TEXT = 5 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：XMPTagType； API declaration：STRUCTURE = 6 Difference：STRUCTURE = 6 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：image； API declaration：interface XMPNamespace Difference：interface XMPNamespace | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：XMPNamespace； API declaration：uri: string; Difference：uri: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：XMPNamespace； API declaration：prefix: string; Difference：prefix: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：image； API declaration：const XMP_BASIC: XMPNamespace; Difference：const XMP_BASIC: XMPNamespace; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：image； API declaration：const XMP_RIGHTS: XMPNamespace; Difference：const XMP_RIGHTS: XMPNamespace; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：image； API declaration：const EXIF: XMPNamespace; Difference：const EXIF: XMPNamespace; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：image； API declaration：const DUBLIN_CORE: XMPNamespace; Difference：const DUBLIN_CORE: XMPNamespace; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：image； API declaration：const TIFF: XMPNamespace; Difference：const TIFF: XMPNamespace; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：image； API declaration：interface XMPTag Difference：interface XMPTag | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：XMPTag； API declaration：xmpNamespace: XMPNamespace; Difference：xmpNamespace: XMPNamespace; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：XMPTag； API declaration：name: string; Difference：name: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：XMPTag； API declaration：type: XMPTagType; Difference：type: XMPTagType; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：XMPTag； API declaration：value?: string; Difference：value?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：image； API declaration：interface XMPEnumerateOptions Difference：interface XMPEnumerateOptions | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：XMPEnumerateOptions； API declaration：isRecursive?: boolean; Difference：isRecursive?: boolean; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：XMPEnumerateOptions； API declaration：onlyQualifier?: boolean; Difference：onlyQualifier?: boolean; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：image； API declaration：class XMPMetadata Difference：class XMPMetadata | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：XMPMetadata； API declaration：public registerXMPNamespace(xmpNamespace: XMPNamespace): Promise<void>; Difference：public registerXMPNamespace(xmpNamespace: XMPNamespace): Promise<void>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：XMPMetadata； API declaration：public setValue(path: string, type: XMPTagType, value?: string): Promise<void>; Difference：public setValue(path: string, type: XMPTagType, value?: string): Promise<void>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：XMPMetadata； API declaration：public getTag(path: string): Promise<XMPTag \| null>; Difference：public getTag(path: string): Promise<XMPTag \| null>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：XMPMetadata； API declaration：public removeTag(path: string): Promise<void>; Difference：public removeTag(path: string): Promise<void>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：XMPMetadata； API declaration：public enumerateTags(callback: (path: string, tag: XMPTag) => boolean, rootPath?: string, options?: XMPEnumerateOptions): void; Difference：public enumerateTags(callback: (path: string, tag: XMPTag) => boolean, rootPath?: string, options?: XMPEnumerateOptions): void; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：XMPMetadata； API declaration：public getTags(rootPath?: string, options?: XMPEnumerateOptions): Promise<Record<string, XMPTag>>; Difference：public getTags(rootPath?: string, options?: XMPEnumerateOptions): Promise<Record<string, XMPTag>>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：XMPMetadata； API declaration：public setBlob(buffer: ArrayBuffer): Promise<void>; Difference：public setBlob(buffer: ArrayBuffer): Promise<void>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：XMPMetadata； API declaration：public getBlob(): Promise<ArrayBuffer>; Difference：public getBlob(): Promise<ArrayBuffer>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：image； API declaration：enum AvisPropertyKey Difference：enum AvisPropertyKey | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：AvisPropertyKey； API declaration：DELAY_TIME = 'AvisDelayTime' Difference：DELAY_TIME = 'AvisDelayTime' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：image； API declaration：class AvisMetadata Difference：class AvisMetadata | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：AvisMetadata； API declaration：readonly delayTime?: number; Difference：readonly delayTime?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：ImageMetadata； API declaration：gifMetadata?: GifMetadata; Difference：gifMetadata?: GifMetadata; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：ImageMetadata； API declaration：tiffMetadata?: TiffMetadata; Difference：tiffMetadata?: TiffMetadata; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：ImageMetadata； API declaration：jfifMetadata?: JfifMetadata; Difference：jfifMetadata?: JfifMetadata; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：ImageMetadata； API declaration：pngMetadata?: PngMetadata; Difference：pngMetadata?: PngMetadata; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：ImageMetadata； API declaration：xmpMetadata?: XMPMetadata; Difference：xmpMetadata?: XMPMetadata; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：ImageMetadata； API declaration：avisMetadata?: AvisMetadata; Difference：avisMetadata?: AvisMetadata; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：image； API declaration：interface DecodingOptionsForThumbnail Difference：interface DecodingOptionsForThumbnail | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：DecodingOptionsForThumbnail； API declaration：generateThumbnailIfAbsent?: boolean; Difference：generateThumbnailIfAbsent?: boolean; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：DecodingOptionsForThumbnail； API declaration：maxGeneratedPixelDimension?: number; Difference：maxGeneratedPixelDimension?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：ImageSource； API declaration：createThumbnail(options?: DecodingOptionsForThumbnail): Promise<PixelMap \| undefined>; Difference：createThumbnail(options?: DecodingOptionsForThumbnail): Promise<PixelMap \| undefined>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name：ImageSource； API declaration：createThumbnailSync(options?: DecodingOptionsForThumbnail): PixelMap \| undefined; Difference：createThumbnailSync(options?: DecodingOptionsForThumbnail): PixelMap \| undefined; | api/@ohos.multimedia.image.d.ts |
