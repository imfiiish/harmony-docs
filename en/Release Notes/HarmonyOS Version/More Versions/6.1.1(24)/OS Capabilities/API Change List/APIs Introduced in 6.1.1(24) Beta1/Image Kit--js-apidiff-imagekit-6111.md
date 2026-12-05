---
title: "Image Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-imagekit-6111
fileName: js-apidiff-imagekit-6111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Beta1"
updated: "2026-09-14 03:12:12"
---
# Image Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: ImageSource; API declaration: createPicture(options?: DecodingOptionsForPicture): Promise<Picture>; Difference: NA | Class Name: ImageSource; API declaration: createPicture(options?: DecodingOptionsForPicture): Promise<Picture>; Difference: 7700203 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: function createAuxiliaryPictureUsingAllocator(auxiliaryPictureInfo: AuxiliaryPictureInfo, allocatorType?: AllocatorType, pixels?: ArrayBuffer): AuxiliaryPicture; Difference: function createAuxiliaryPictureUsingAllocator(auxiliaryPictureInfo: AuxiliaryPictureInfo, allocatorType?: AllocatorType, pixels?: ArrayBuffer): AuxiliaryPicture; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MetadataType; API declaration: DNG_METADATA = 16 Difference: DNG_METADATA = 16 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: MetadataType; API declaration: WEBP_METADATA = 17 Difference: WEBP_METADATA = 17 | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: enum DngPropertyKey Difference: enum DngPropertyKey | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: DNG_VERSION = 'DNGVersion' Difference: DNG_VERSION = 'DNGVersion' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: DNG_BACKWARD_VERSION = 'DNGBackwardVersion' Difference: DNG_BACKWARD_VERSION = 'DNGBackwardVersion' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: UNIQUE_CAMERA_MODEL = 'UniqueCameraModel' Difference: UNIQUE_CAMERA_MODEL = 'UniqueCameraModel' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: LOCALIZED_CAMERA_MODEL = 'LocalizedCameraModel' Difference: LOCALIZED_CAMERA_MODEL = 'LocalizedCameraModel' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: CFA_PLANE_COLOR = 'CFAPlaneColor' Difference: CFA_PLANE_COLOR = 'CFAPlaneColor' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: CFA_LAYOUT = 'CFALayout' Difference: CFA_LAYOUT = 'CFALayout' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: LINEARIZATION_TABLE = 'LinearizationTable' Difference: LINEARIZATION_TABLE = 'LinearizationTable' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: BLACK_LEVEL_REPEAT_DIM = 'BlackLevelRepeatDim' Difference: BLACK_LEVEL_REPEAT_DIM = 'BlackLevelRepeatDim' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: BLACK_LEVEL = 'BlackLevel' Difference: BLACK_LEVEL = 'BlackLevel' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: BLACK_LEVEL_DELTA_H = 'BlackLevelDeltaH' Difference: BLACK_LEVEL_DELTA_H = 'BlackLevelDeltaH' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: BLACK_LEVEL_DELTA_V = 'BlackLevelDeltaV' Difference: BLACK_LEVEL_DELTA_V = 'BlackLevelDeltaV' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: WHITE_LEVEL = 'WhiteLevel' Difference: WHITE_LEVEL = 'WhiteLevel' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: DEFAULT_SCALE = 'DefaultScale' Difference: DEFAULT_SCALE = 'DefaultScale' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: DEFAULT_CROP_ORIGIN = 'DefaultCropOrigin' Difference: DEFAULT_CROP_ORIGIN = 'DefaultCropOrigin' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: DEFAULT_CROP_SIZE = 'DefaultCropSize' Difference: DEFAULT_CROP_SIZE = 'DefaultCropSize' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: COLOR_MATRIX1 = 'ColorMatrix1' Difference: COLOR_MATRIX1 = 'ColorMatrix1' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: COLOR_MATRIX2 = 'ColorMatrix2' Difference: COLOR_MATRIX2 = 'ColorMatrix2' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: CAMERA_CALIBRATION1 = 'CameraCalibration1' Difference: CAMERA_CALIBRATION1 = 'CameraCalibration1' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: CAMERA_CALIBRATION2 = 'CameraCalibration2' Difference: CAMERA_CALIBRATION2 = 'CameraCalibration2' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: REDUCTION_MATRIX1 = 'ReductionMatrix1' Difference: REDUCTION_MATRIX1 = 'ReductionMatrix1' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: REDUCTION_MATRIX2 = 'ReductionMatrix2' Difference: REDUCTION_MATRIX2 = 'ReductionMatrix2' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: ANALOG_BALANCE = 'AnalogBalance' Difference: ANALOG_BALANCE = 'AnalogBalance' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: AS_SHOT_NEUTRAL = 'AsShotNeutral' Difference: AS_SHOT_NEUTRAL = 'AsShotNeutral' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: AS_SHOT_WHITEXY = 'AsShotWhiteXY' Difference: AS_SHOT_WHITEXY = 'AsShotWhiteXY' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: BASELINE_EXPOSURE = 'BaselineExposure' Difference: BASELINE_EXPOSURE = 'BaselineExposure' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: BASELINE_NOISE = 'BaselineNoise' Difference: BASELINE_NOISE = 'BaselineNoise' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: BASELINE_SHARPNESS = 'BaselineSharpness' Difference: BASELINE_SHARPNESS = 'BaselineSharpness' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: BAYER_GREEN_SPLIT = 'BayerGreenSplit' Difference: BAYER_GREEN_SPLIT = 'BayerGreenSplit' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: LINEAR_RESPONSE_LIMIT = 'LinearResponseLimit' Difference: LINEAR_RESPONSE_LIMIT = 'LinearResponseLimit' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: CAMERA_SERIAL_NUMBER = 'CameraSerialNumber' Difference: CAMERA_SERIAL_NUMBER = 'CameraSerialNumber' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: LENS_INFO = 'LensInfo' Difference: LENS_INFO = 'LensInfo' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: CHROMA_BLUR_RADIUS = 'ChromaBlurRadius' Difference: CHROMA_BLUR_RADIUS = 'ChromaBlurRadius' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: ANTI_ALIAS_STRENGTH = 'AntiAliasStrength' Difference: ANTI_ALIAS_STRENGTH = 'AntiAliasStrength' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: SHADOW_SCALE = 'ShadowScale' Difference: SHADOW_SCALE = 'ShadowScale' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: DNG_PRIVATE_DATA = 'DNGPrivateData' Difference: DNG_PRIVATE_DATA = 'DNGPrivateData' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: MAKER_NOTE_SAFETY = 'MakerNoteSafety' Difference: MAKER_NOTE_SAFETY = 'MakerNoteSafety' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: CALIBRATION_ILLUMINANT1 = 'CalibrationIlluminant1' Difference: CALIBRATION_ILLUMINANT1 = 'CalibrationIlluminant1' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: CALIBRATION_ILLUMINANT2 = 'CalibrationIlluminant2' Difference: CALIBRATION_ILLUMINANT2 = 'CalibrationIlluminant2' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: BEST_QUALITY_SCALE = 'BestQualityScale' Difference: BEST_QUALITY_SCALE = 'BestQualityScale' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: RAW_DATA_UNIQUE_ID = 'RawDataUniqueID' Difference: RAW_DATA_UNIQUE_ID = 'RawDataUniqueID' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: ORIGINAL_RAW_FILE_NAME = 'OriginalRawFileName' Difference: ORIGINAL_RAW_FILE_NAME = 'OriginalRawFileName' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: ORIGINAL_RAW_FILE_DATA = 'OriginalRawFileData' Difference: ORIGINAL_RAW_FILE_DATA = 'OriginalRawFileData' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: ACTIVE_AREA = 'ActiveArea' Difference: ACTIVE_AREA = 'ActiveArea' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: MASKED_AREAS = 'MaskedAreas' Difference: MASKED_AREAS = 'MaskedAreas' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: AS_SHOT_ICC_PROFILE = 'AsShotICCProfile' Difference: AS_SHOT_ICC_PROFILE = 'AsShotICCProfile' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: AS_SHOT_PRE_PROFILE_MATRIX = 'AsShotPreProfileMatrix' Difference: AS_SHOT_PRE_PROFILE_MATRIX = 'AsShotPreProfileMatrix' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: CURRENT_ICC_PROFILE = 'CurrentICCProfile' Difference: CURRENT_ICC_PROFILE = 'CurrentICCProfile' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: CURRENT_PRE_PROFILE_MATRIX = 'CurrentPreProfileMatrix' Difference: CURRENT_PRE_PROFILE_MATRIX = 'CurrentPreProfileMatrix' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: COLORIMETRIC_REFERENCE = 'ColorimetricReference' Difference: COLORIMETRIC_REFERENCE = 'ColorimetricReference' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: CAMERA_CALIBRATION_SIGNATURE = 'CameraCalibrationSignature' Difference: CAMERA_CALIBRATION_SIGNATURE = 'CameraCalibrationSignature' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: PROFILE_CALIBRATION_SIGNATURE = 'ProfileCalibrationSignature' Difference: PROFILE_CALIBRATION_SIGNATURE = 'ProfileCalibrationSignature' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: EXTRA_CAMERA_PROFILES = 'ExtraCameraProfiles' Difference: EXTRA_CAMERA_PROFILES = 'ExtraCameraProfiles' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: AS_SHOT_PROFILE_NAME = 'AsShotProfileName' Difference: AS_SHOT_PROFILE_NAME = 'AsShotProfileName' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: NOISE_REDUCTION_APPLIED = 'NoiseReductionApplied' Difference: NOISE_REDUCTION_APPLIED = 'NoiseReductionApplied' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: PROFILE_NAME = 'ProfileName' Difference: PROFILE_NAME = 'ProfileName' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: PROFILE_HUE_SAT_MAP_DIMS = 'ProfileHueSatMapDims' Difference: PROFILE_HUE_SAT_MAP_DIMS = 'ProfileHueSatMapDims' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: PROFILE_HUE_SAT_MAP_DATA1 = 'ProfileHueSatMapData1' Difference: PROFILE_HUE_SAT_MAP_DATA1 = 'ProfileHueSatMapData1' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: PROFILE_HUE_SAT_MAP_DATA2 = 'ProfileHueSatMapData2' Difference: PROFILE_HUE_SAT_MAP_DATA2 = 'ProfileHueSatMapData2' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: PROFILE_TONE_CURVE = 'ProfileToneCurve' Difference: PROFILE_TONE_CURVE = 'ProfileToneCurve' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: PROFILE_EMBED_POLICY = 'ProfileEmbedPolicy' Difference: PROFILE_EMBED_POLICY = 'ProfileEmbedPolicy' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: PROFILE_COPYRIGHT = 'ProfileCopyright' Difference: PROFILE_COPYRIGHT = 'ProfileCopyright' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: FORWARD_MATRIX1 = 'ForwardMatrix1' Difference: FORWARD_MATRIX1 = 'ForwardMatrix1' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: FORWARD_MATRIX2 = 'ForwardMatrix2' Difference: FORWARD_MATRIX2 = 'ForwardMatrix2' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: PREVIEW_APPLICATION_NAME = 'PreviewApplicationName' Difference: PREVIEW_APPLICATION_NAME = 'PreviewApplicationName' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: PREVIEW_APPLICATION_VERSION = 'PreviewApplicationVersion' Difference: PREVIEW_APPLICATION_VERSION = 'PreviewApplicationVersion' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: PREVIEW_SETTINGS_NAME = 'PreviewSettingsName' Difference: PREVIEW_SETTINGS_NAME = 'PreviewSettingsName' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: PREVIEW_SETTINGS_DIGEST = 'PreviewSettingsDigest' Difference: PREVIEW_SETTINGS_DIGEST = 'PreviewSettingsDigest' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: PREVIEW_COLOR_SPACE = 'PreviewColorSpace' Difference: PREVIEW_COLOR_SPACE = 'PreviewColorSpace' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: PREVIEW_DATE_TIME = 'PreviewDateTime' Difference: PREVIEW_DATE_TIME = 'PreviewDateTime' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: RAW_IMAGE_DIGEST = 'RawImageDigest' Difference: RAW_IMAGE_DIGEST = 'RawImageDigest' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: ORIGINAL_RAW_FILE_DIGEST = 'OriginalRawFileDigest' Difference: ORIGINAL_RAW_FILE_DIGEST = 'OriginalRawFileDigest' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: SUB_TILE_BLOCK_SIZE = 'SubTileBlockSize' Difference: SUB_TILE_BLOCK_SIZE = 'SubTileBlockSize' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: ROW_INTERLEAVE_FACTOR = 'RowInterleaveFactor' Difference: ROW_INTERLEAVE_FACTOR = 'RowInterleaveFactor' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: PROFILE_LOOK_TABLE_DIMS = 'ProfileLookTableDims' Difference: PROFILE_LOOK_TABLE_DIMS = 'ProfileLookTableDims' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: PROFILE_LOOK_TABLE_DATA = 'ProfileLookTableData' Difference: PROFILE_LOOK_TABLE_DATA = 'ProfileLookTableData' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: OPCODE_LIST1 = 'OpcodeList1' Difference: OPCODE_LIST1 = 'OpcodeList1' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: OPCODE_LIST2 = 'OpcodeList2' Difference: OPCODE_LIST2 = 'OpcodeList2' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: OPCODE_LIST3 = 'OpcodeList3' Difference: OPCODE_LIST3 = 'OpcodeList3' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: NOISE_PROFILE = 'NoiseProfile' Difference: NOISE_PROFILE = 'NoiseProfile' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: ORIGINAL_DEFAULT_FINAL_SIZE = 'OriginalDefaultFinalSize' Difference: ORIGINAL_DEFAULT_FINAL_SIZE = 'OriginalDefaultFinalSize' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: ORIGINAL_BEST_QUALITY_FINAL_SIZE = 'OriginalBestQualityFinalSize' Difference: ORIGINAL_BEST_QUALITY_FINAL_SIZE = 'OriginalBestQualityFinalSize' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: ORIGINAL_DEFAULT_CROP_SIZE = 'OriginalDefaultCropSize' Difference: ORIGINAL_DEFAULT_CROP_SIZE = 'OriginalDefaultCropSize' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: PROFILE_HUE_SAT_MAP_ENCODING = 'ProfileHueSatMapEncoding' Difference: PROFILE_HUE_SAT_MAP_ENCODING = 'ProfileHueSatMapEncoding' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: PROFILE_LOOK_TABLE_ENCODING = 'ProfileLookTableEncoding' Difference: PROFILE_LOOK_TABLE_ENCODING = 'ProfileLookTableEncoding' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: BASELINE_EXPOSURE_OFFSET = 'BaselineExposureOffset' Difference: BASELINE_EXPOSURE_OFFSET = 'BaselineExposureOffset' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: DEFAULT_BLACK_RENDER = 'DefaultBlackRender' Difference: DEFAULT_BLACK_RENDER = 'DefaultBlackRender' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: NEW_RAW_IMAGE_DIGEST = 'NewRawImageDigest' Difference: NEW_RAW_IMAGE_DIGEST = 'NewRawImageDigest' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: RAW_TO_PREVIEW_GAIN = 'RawToPreviewGain' Difference: RAW_TO_PREVIEW_GAIN = 'RawToPreviewGain' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngPropertyKey; API declaration: DEFAULT_USER_CROP = 'DefaultUserCrop' Difference: DEFAULT_USER_CROP = 'DefaultUserCrop' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: class DngMetadata Difference: class DngMetadata | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly dngVersion?: number[]; Difference: readonly dngVersion?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly dngBackwardVersion?: number[]; Difference: readonly dngBackwardVersion?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly uniqueCameraModel?: string; Difference: readonly uniqueCameraModel?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly localizedCameraModel?: string; Difference: readonly localizedCameraModel?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly cfaPlaneColor?: number[]; Difference: readonly cfaPlaneColor?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly cfaLayout?: number; Difference: readonly cfaLayout?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly linearizationTable?: number[]; Difference: readonly linearizationTable?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly blackLevelRepeatDim?: number[]; Difference: readonly blackLevelRepeatDim?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly blackLevel?: number[]; Difference: readonly blackLevel?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly blackLevelDeltaH?: number[]; Difference: readonly blackLevelDeltaH?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly blackLevelDeltaV?: number[]; Difference: readonly blackLevelDeltaV?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly whiteLevel?: number[]; Difference: readonly whiteLevel?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly defaultScale?: number[]; Difference: readonly defaultScale?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly defaultCropOrigin?: number[]; Difference: readonly defaultCropOrigin?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly defaultCropSize?: number[]; Difference: readonly defaultCropSize?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly colorMatrix1?: number[]; Difference: readonly colorMatrix1?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly colorMatrix2?: number[]; Difference: readonly colorMatrix2?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly cameraCalibration1?: number[]; Difference: readonly cameraCalibration1?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly cameraCalibration2?: number[]; Difference: readonly cameraCalibration2?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly reductionMatrix1?: number[]; Difference: readonly reductionMatrix1?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly reductionMatrix2?: number[]; Difference: readonly reductionMatrix2?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly analogBalance?: number[]; Difference: readonly analogBalance?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly asShotNeutral?: number[]; Difference: readonly asShotNeutral?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly asShotWhiteXY?: number[]; Difference: readonly asShotWhiteXY?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly baselineExposure?: number; Difference: readonly baselineExposure?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly baselineNoise?: number; Difference: readonly baselineNoise?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly baselineSharpness?: number; Difference: readonly baselineSharpness?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly bayerGreenSplit?: number; Difference: readonly bayerGreenSplit?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly linearResponseLimit?: number; Difference: readonly linearResponseLimit?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly cameraSerialNumber?: string; Difference: readonly cameraSerialNumber?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly lensInfo?: number[]; Difference: readonly lensInfo?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly chromaBlurRadius?: number; Difference: readonly chromaBlurRadius?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly antiAliasStrength?: number; Difference: readonly antiAliasStrength?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly shadowScale?: number; Difference: readonly shadowScale?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly dngPrivateData?: ArrayBuffer; Difference: readonly dngPrivateData?: ArrayBuffer; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly makerNoteSafety?: boolean; Difference: readonly makerNoteSafety?: boolean; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly calibrationIlluminant1?: number; Difference: readonly calibrationIlluminant1?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly calibrationIlluminant2?: number; Difference: readonly calibrationIlluminant2?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly bestQualityScale?: number; Difference: readonly bestQualityScale?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly rawDataUniqueID?: string; Difference: readonly rawDataUniqueID?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly originalRawFileName?: string; Difference: readonly originalRawFileName?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly originalRawFileData?: ArrayBuffer; Difference: readonly originalRawFileData?: ArrayBuffer; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly activeArea?: number[]; Difference: readonly activeArea?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly maskedAreas?: number[]; Difference: readonly maskedAreas?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly asShotICCProfile?: ArrayBuffer; Difference: readonly asShotICCProfile?: ArrayBuffer; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly asShotPreProfileMatrix?: number[]; Difference: readonly asShotPreProfileMatrix?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly currentICCProfile?: ArrayBuffer; Difference: readonly currentICCProfile?: ArrayBuffer; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly currentPreProfileMatrix?: number[]; Difference: readonly currentPreProfileMatrix?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly colorimetricReference?: number; Difference: readonly colorimetricReference?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly cameraCalibrationSignature?: string; Difference: readonly cameraCalibrationSignature?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly profileCalibrationSignature?: string; Difference: readonly profileCalibrationSignature?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly extraCameraProfiles?: number[]; Difference: readonly extraCameraProfiles?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly asShotProfileName?: string; Difference: readonly asShotProfileName?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly noiseReductionApplied?: number; Difference: readonly noiseReductionApplied?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly profileName?: string; Difference: readonly profileName?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly profileHueSatMapDims?: number[]; Difference: readonly profileHueSatMapDims?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly profileHueSatMapData1?: number[]; Difference: readonly profileHueSatMapData1?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly profileHueSatMapData2?: number[]; Difference: readonly profileHueSatMapData2?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly profileToneCurve?: number[]; Difference: readonly profileToneCurve?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly profileEmbedPolicy?: number; Difference: readonly profileEmbedPolicy?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly profileCopyright?: string; Difference: readonly profileCopyright?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly forwardMatrix1?: number[]; Difference: readonly forwardMatrix1?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly forwardMatrix2?: number[]; Difference: readonly forwardMatrix2?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly previewApplicationName?: string; Difference: readonly previewApplicationName?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly previewApplicationVersion?: string; Difference: readonly previewApplicationVersion?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly previewSettingsName?: string; Difference: readonly previewSettingsName?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly previewSettingsDigest?: string; Difference: readonly previewSettingsDigest?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly previewColorSpace?: number; Difference: readonly previewColorSpace?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly previewDateTime?: string; Difference: readonly previewDateTime?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly rawImageDigest?: string; Difference: readonly rawImageDigest?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly originalRawFileDigest?: string; Difference: readonly originalRawFileDigest?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly subTileBlockSize?: number[]; Difference: readonly subTileBlockSize?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly rowInterleaveFactor?: number; Difference: readonly rowInterleaveFactor?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly profileLookTableDims?: number[]; Difference: readonly profileLookTableDims?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly profileLookTableData?: number[]; Difference: readonly profileLookTableData?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly opcodeList1?: ArrayBuffer; Difference: readonly opcodeList1?: ArrayBuffer; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly opcodeList2?: ArrayBuffer; Difference: readonly opcodeList2?: ArrayBuffer; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly opcodeList3?: ArrayBuffer; Difference: readonly opcodeList3?: ArrayBuffer; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly noiseProfile?: number[]; Difference: readonly noiseProfile?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly originalDefaultFinalSize?: number[]; Difference: readonly originalDefaultFinalSize?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly originalBestQualityFinalSize?: number[]; Difference: readonly originalBestQualityFinalSize?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly originalDefaultCropSize?: number[]; Difference: readonly originalDefaultCropSize?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly profileHueSatMapEncoding?: number; Difference: readonly profileHueSatMapEncoding?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly profileLookTableEncoding?: number; Difference: readonly profileLookTableEncoding?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly baselineExposureOffset?: number; Difference: readonly baselineExposureOffset?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly defaultBlackRender?: number; Difference: readonly defaultBlackRender?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly newRawImageDigest?: string; Difference: readonly newRawImageDigest?: string; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly rawToPreviewGain?: number; Difference: readonly rawToPreviewGain?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DngMetadata; API declaration: readonly defaultUserCrop?: number[]; Difference: readonly defaultUserCrop?: number[]; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: enum WebPPropertyKey Difference: enum WebPPropertyKey | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: WebPPropertyKey; API declaration: CANVAS_WIDTH = 'WebPCanvasWidth' Difference: CANVAS_WIDTH = 'WebPCanvasWidth' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: WebPPropertyKey; API declaration: CANVAS_HEIGHT = 'WebPCanvasHeight' Difference: CANVAS_HEIGHT = 'WebPCanvasHeight' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: WebPPropertyKey; API declaration: DELAY_TIME = 'WebPDelayTime' Difference: DELAY_TIME = 'WebPDelayTime' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: WebPPropertyKey; API declaration: UNCLAMPED_DELAY_TIME = 'WebPUnclampedDelayTime' Difference: UNCLAMPED_DELAY_TIME = 'WebPUnclampedDelayTime' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: WebPPropertyKey; API declaration: LOOP_COUNT = 'WebPLoopCount' Difference: LOOP_COUNT = 'WebPLoopCount' | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: class WebPMetadata Difference: class WebPMetadata | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: WebPMetadata; API declaration: readonly canvasWidth?: number; Difference: readonly canvasWidth?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: WebPMetadata; API declaration: readonly canvasHeight?: number; Difference: readonly canvasHeight?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: WebPMetadata; API declaration: readonly delayTime?: number; Difference: readonly delayTime?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: WebPMetadata; API declaration: readonly unclampedDelayTime?: number; Difference: readonly unclampedDelayTime?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: WebPMetadata; API declaration: readonly loopCount?: number; Difference: readonly loopCount?: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ImageMetadata; API declaration: dngMetadata?: DngMetadata; Difference: dngMetadata?: DngMetadata; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ImageMetadata; API declaration: webPMetadata?: WebPMetadata; Difference: webPMetadata?: WebPMetadata; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DecodingOptionsForPicture; API declaration: desiredSizeForMainPixelMap?: Size; Difference: desiredSizeForMainPixelMap?: Size; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: DecodingOptionsForPicture; API declaration: desiredPixelFormat?: PixelMapFormat; Difference: desiredPixelFormat?: PixelMapFormat; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: image; API declaration: interface ImageRawData Difference: interface ImageRawData | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ImageRawData; API declaration: buffer: ArrayBuffer; Difference: buffer: ArrayBuffer; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ImageRawData; API declaration: bitsPerPixel: number; Difference: bitsPerPixel: number; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ImageSource; API declaration: readImageMetadataByType(metadataTypes?: MetadataType[], index?: number): Promise<ImageMetadata>; Difference: readImageMetadataByType(metadataTypes?: MetadataType[], index?: number): Promise<ImageMetadata>; | api/@ohos.multimedia.image.d.ts |
| API added | NA | Class Name: ImageSource; API declaration: createImageRawData(): Promise<ImageRawData>; Difference: createImageRawData(): Promise<ImageRawData>; | api/@ohos.multimedia.image.d.ts |
