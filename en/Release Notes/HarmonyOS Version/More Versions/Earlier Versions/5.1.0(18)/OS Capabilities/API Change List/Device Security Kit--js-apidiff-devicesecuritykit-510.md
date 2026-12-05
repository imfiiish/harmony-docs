---
title: "Device Security Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-devicesecuritykit-510
fileName: js-apidiff-devicesecuritykit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:12"
---
# Device Security Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: safetyDetect; API declaration: function checkUrlThreat(req: UrlCheckRequest): Promise<UrlCheckResponse>; Difference: NA | Class Name: safetyDetect; API declaration: function checkUrlThreat(req: UrlCheckRequest): Promise<UrlCheckResponse>; Difference: 1010800005,1010800006,1010800007,1010800008,801 | api/@hms.security.safetyDetect.d.ts |
| Error code added | Class Name: safetyDetect; API declaration: function checkSysIntegrity(req: SysIntegrityRequest): Promise<SysIntegrityResponse>; Difference: NA | Class Name: safetyDetect; API declaration: function checkSysIntegrity(req: SysIntegrityRequest): Promise<SysIntegrityResponse>; Difference: 1010800005,1010800006,1010800007,1010800008,801 | api/@hms.security.safetyDetect.d.ts |
| API added | NA | Class Name: safetyDetect; API declaration: function checkSysIntegrityOnLocal(): Promise<string>; Difference: function checkSysIntegrityOnLocal(): Promise<string>; | api/@hms.security.safetyDetect.d.ts |
| API added | NA | Class Name: AttestType; API declaration: ATTEST_TYPE_SECIMAGE_PROCESS = 3 Difference: ATTEST_TYPE_SECIMAGE_PROCESS = 3 | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: AttestExceptionErrCode; API declaration: ATTEST_ERROR_SIGNATURE_VERIFICATION_FAILED = 1011500017 Difference: ATTEST_ERROR_SIGNATURE_VERIFICATION_FAILED = 1011500017 | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: AttestExceptionErrCode; API declaration: ATTEST_ERROR_SECIMAGE_PROCESS_FAILED = 1011500018 Difference: ATTEST_ERROR_SECIMAGE_PROCESS_FAILED = 1011500018 | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: trustedAppService; API declaration: export enum SecImageProcFormat Difference: export enum SecImageProcFormat | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: SecImageProcFormat; API declaration: SECIMAGE_FORMAT_INVALID = 0 Difference: SECIMAGE_FORMAT_INVALID = 0 | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: SecImageProcFormat; API declaration: SECIMAGE_FORMAT_YUV_NV21 = 1 Difference: SECIMAGE_FORMAT_YUV_NV21 = 1 | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: SecImageProcFormat; API declaration: SECIMAGE_FORMAT_JPEG = 2 Difference: SECIMAGE_FORMAT_JPEG = 2 | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: trustedAppService; API declaration: export enum SecImageProcOperation Difference: export enum SecImageProcOperation | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: SecImageProcOperation; API declaration: SECIMAGE_COMPRESSION = 0 Difference: SECIMAGE_COMPRESSION = 0 | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: SecImageProcOperation; API declaration: SECIMAGE_CROPPING = 1 Difference: SECIMAGE_CROPPING = 1 | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: SecImageProcOperation; API declaration: SECIMAGE_COMPRESSION_AND_CROPPING = 2 Difference: SECIMAGE_COMPRESSION_AND_CROPPING = 2 | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: trustedAppService; API declaration: export interface SecImageBuffer Difference: export interface SecImageBuffer | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: SecImageBuffer; API declaration: secImage: ArrayBuffer; Difference: secImage: ArrayBuffer; | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: trustedAppService; API declaration: export interface CropRegion Difference: export interface CropRegion | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: CropRegion; API declaration: x: number; Difference: x: number; | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: CropRegion; API declaration: y: number; Difference: y: number; | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: CropRegion; API declaration: width: number; Difference: width: number; | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: CropRegion; API declaration: height: number; Difference: height: number; | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: trustedAppService; API declaration: export enum SecImageProcTag Difference: export enum SecImageProcTag | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: SecImageProcTag; API declaration: SECIMAGE_TAG_INVALID = AttestTagType.ATTEST_TAG_TYPE_INVALID \| 0 Difference: SECIMAGE_TAG_INVALID = AttestTagType.ATTEST_TAG_TYPE_INVALID \| 0 | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: SecImageProcTag; API declaration: SECIMAGE_TAG_SRC_IMAGE_FORMAT = AttestTagType.ATTEST_TAG_TYPE_UINT \| 1 Difference: SECIMAGE_TAG_SRC_IMAGE_FORMAT = AttestTagType.ATTEST_TAG_TYPE_UINT \| 1 | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: SecImageProcTag; API declaration: SECIMAGE_TAG_DEST_IMAGE_FORMAT = AttestTagType.ATTEST_TAG_TYPE_UINT \| 2 Difference: SECIMAGE_TAG_DEST_IMAGE_FORMAT = AttestTagType.ATTEST_TAG_TYPE_UINT \| 2 | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: SecImageProcTag; API declaration: SECIMAGE_TAG_PROC_OPERATION = AttestTagType.ATTEST_TAG_TYPE_UINT \| 3 Difference: SECIMAGE_TAG_PROC_OPERATION = AttestTagType.ATTEST_TAG_TYPE_UINT \| 3 | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: SecImageProcTag; API declaration: SECIMAGE_TAG_COMPRESSION_QUALITY = AttestTagType.ATTEST_TAG_TYPE_UINT \| 4 Difference: SECIMAGE_TAG_COMPRESSION_QUALITY = AttestTagType.ATTEST_TAG_TYPE_UINT \| 4 | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: SecImageProcTag; API declaration: SECIMAGE_TAG_CROP_REGION = AttestTagType.ATTEST_TAG_TYPE_UINT \| 5 Difference: SECIMAGE_TAG_CROP_REGION = AttestTagType.ATTEST_TAG_TYPE_UINT \| 5 | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: trustedAppService; API declaration: export interface SecImageProcParams Difference: export interface SecImageProcParams | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: SecImageProcParams; API declaration: tag: SecImageProcTag; Difference: tag: SecImageProcTag; | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: SecImageProcParams; API declaration: value: number \| CropRegion; Difference: value: number \| CropRegion; | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: trustedAppService; API declaration: export interface SecImageProcParamsArray Difference: export interface SecImageProcParamsArray | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: SecImageProcParamsArray; API declaration: properties: Array<SecImageProcParams>; Difference: properties: Array<SecImageProcParams>; | api/@hms.security.trustedAppService.d.ts |
| API added | NA | Class Name: trustedAppService; API declaration: function procSecImageTransform(srcSecImage: ArrayBuffer, procParams: SecImageProcParamsArray): Promise<SecImageBuffer>; Difference: function procSecImageTransform(srcSecImage: ArrayBuffer, procParams: SecImageProcParamsArray): Promise<SecImageBuffer>; | api/@hms.security.trustedAppService.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: FraudDetectionRequest; API declaration: version?: number; Difference: version?: number; | api/@hms.security.businessRiskIntelligentDetection.d.ts |
