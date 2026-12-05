---
title: "Spatial Recon Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-spatialreconkit-7001
fileName: js-apidiff-spatialreconkit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:06"
---
# Spatial Recon Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：global； API declaration：declare namespace spatialImage Difference：declare namespace spatialImage | api/@hms.graphics.spatialImage.d.ts |
| API added | NA | Class Name：spatialImage； API declaration：export enum SpatialImageStatus Difference：export enum SpatialImageStatus | api/@hms.graphics.spatialImage.d.ts |
| API added | NA | Class Name：SpatialImageStatus； API declaration：STATUS_SUCCESS = 0 Difference：STATUS_SUCCESS = 0 | api/@hms.graphics.spatialImage.d.ts |
| API added | NA | Class Name：SpatialImageStatus； API declaration：STATUS_NOT_SUPPORT = 1023710001 Difference：STATUS_NOT_SUPPORT = 1023710001 | api/@hms.graphics.spatialImage.d.ts |
| API added | NA | Class Name：SpatialImageStatus； API declaration：STATUS_AIMODEL_NOT_EXIST = 1023710002 Difference：STATUS_AIMODEL_NOT_EXIST = 1023710002 | api/@hms.graphics.spatialImage.d.ts |
| API added | NA | Class Name：SpatialImageStatus； API declaration：STATUS_AIMODEL_DOWNLOAD_FAILED = 1023710003 Difference：STATUS_AIMODEL_DOWNLOAD_FAILED = 1023710003 | api/@hms.graphics.spatialImage.d.ts |
| API added | NA | Class Name：SpatialImageStatus； API declaration：STATUS_GENERATE_CANCELLED = 1023710004 Difference：STATUS_GENERATE_CANCELLED = 1023710004 | api/@hms.graphics.spatialImage.d.ts |
| API added | NA | Class Name：SpatialImageStatus； API declaration：STATUS_GENERATE_FAILED = 1023710005 Difference：STATUS_GENERATE_FAILED = 1023710005 | api/@hms.graphics.spatialImage.d.ts |
| API added | NA | Class Name：spatialImage； API declaration：export enum SpatialImageModelType Difference：export enum SpatialImageModelType | api/@hms.graphics.spatialImage.d.ts |
| API added | NA | Class Name：SpatialImageModelType； API declaration：MODELTYPE_GS = 0 Difference：MODELTYPE_GS = 0 | api/@hms.graphics.spatialImage.d.ts |
| API added | NA | Class Name：SpatialImageModelType； API declaration：MODELTYPE_MESH = 1 Difference：MODELTYPE_MESH = 1 | api/@hms.graphics.spatialImage.d.ts |
| API added | NA | Class Name：spatialImage； API declaration：export interface CameraPose Difference：export interface CameraPose | api/@hms.graphics.spatialImage.d.ts |
| API added | NA | Class Name：CameraPose； API declaration：position: Vec3; Difference：position: Vec3; | api/@hms.graphics.spatialImage.d.ts |
| API added | NA | Class Name：CameraPose； API declaration：rotation: Quaternion; Difference：rotation: Quaternion; | api/@hms.graphics.spatialImage.d.ts |
| API added | NA | Class Name：spatialImage； API declaration：type ProgressCallback = (progress: number) => void; Difference：type ProgressCallback = (progress: number) => void; | api/@hms.graphics.spatialImage.d.ts |
| API added | NA | Class Name：spatialImage； API declaration：export class SpatialImageGenerator Difference：export class SpatialImageGenerator | api/@hms.graphics.spatialImage.d.ts |
| API added | NA | Class Name：SpatialImageGenerator； API declaration：static isSupport(): SpatialImageStatus; Difference：static isSupport(): SpatialImageStatus; | api/@hms.graphics.spatialImage.d.ts |
| API added | NA | Class Name：SpatialImageGenerator； API declaration：prepareEnv(callback: ProgressCallback): Promise<SpatialImageStatus>; Difference：prepareEnv(callback: ProgressCallback): Promise<SpatialImageStatus>; | api/@hms.graphics.spatialImage.d.ts |
| API added | NA | Class Name：SpatialImageGenerator； API declaration：cancelPrepare(): Promise<SpatialImageStatus>; Difference：cancelPrepare(): Promise<SpatialImageStatus>; | api/@hms.graphics.spatialImage.d.ts |
| API added | NA | Class Name：SpatialImageGenerator； API declaration：generate(image: image.PixelMap, type: SpatialImageModelType, uri: string): Promise<SpatialImageStatus>; Difference：generate(image: image.PixelMap, type: SpatialImageModelType, uri: string): Promise<SpatialImageStatus>; | api/@hms.graphics.spatialImage.d.ts |
| API added | NA | Class Name：SpatialImageGenerator； API declaration：cancelGenerate(): Promise<SpatialImageStatus>; Difference：cancelGenerate(): Promise<SpatialImageStatus>; | api/@hms.graphics.spatialImage.d.ts |
| API added | NA | Class Name：spatialImage； API declaration：export class SpatialImageController Difference：export class SpatialImageController | api/@hms.graphics.spatialImage.d.ts |
| API added | NA | Class Name：SpatialImageController； API declaration：calcRenderPos(response: sensor.GyroscopeResponse): CameraPose; Difference：calcRenderPos(response: sensor.GyroscopeResponse): CameraPose; | api/@hms.graphics.spatialImage.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：api@hms.graphics.spatialImage.d.ts Difference：SpatialReconKit | api/@hms.graphics.spatialImage.d.ts |
