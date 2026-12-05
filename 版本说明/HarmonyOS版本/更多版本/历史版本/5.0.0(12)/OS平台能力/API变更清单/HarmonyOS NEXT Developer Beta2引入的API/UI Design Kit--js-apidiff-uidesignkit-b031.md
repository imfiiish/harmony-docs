---
title: "UI Design Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-uidesignkit-b031
fileName: js-apidiff-uidesignkit-b031
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Developer Beta2引入的API"
updated: "2026-11-30 09:44:39"
---
# UI Design Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：global； API声明： declare namespace hdsDrawable 差异内容： declare namespace hdsDrawable | api/@hms.hds.hdsDrawable.d.ts |
| 新增API | NA | 类名：hdsDrawable； API声明：function getHdsLayeredIcon(bundleName: string, layeredDrawableDescriptor: LayeredDrawableDescriptor, size: number, hasBorder?: boolean): image.PixelMap; 差异内容：function getHdsLayeredIcon(bundleName: string, layeredDrawableDescriptor: LayeredDrawableDescriptor, size: number, hasBorder?: boolean): image.PixelMap; | api/@hms.hds.hdsDrawable.d.ts |
| 新增API | NA | 类名：hdsDrawable； API声明：function getHdsIcon(bundleName: string, pixelMap: image.PixelMap, size: number, mask: image.PixelMap, hasBorder?: boolean): image.PixelMap; 差异内容：function getHdsIcon(bundleName: string, pixelMap: image.PixelMap, size: number, mask: image.PixelMap, hasBorder?: boolean): image.PixelMap; | api/@hms.hds.hdsDrawable.d.ts |
| 新增API | NA | 类名：hdsDrawable； API声明：function getHdsIcons(icons: Array<Icon>, mask: image.PixelMap, options: Options): Promise<Array<ProcessedIcon>>; 差异内容：function getHdsIcons(icons: Array<Icon>, mask: image.PixelMap, options: Options): Promise<Array<ProcessedIcon>>; | api/@hms.hds.hdsDrawable.d.ts |
| 新增API | NA | 类名：hdsDrawable； API声明：function getHdsLayeredIcons(icons: Array<LayeredIcon>, options: Options): Promise<Array<ProcessedIcon>>; 差异内容：function getHdsLayeredIcons(icons: Array<LayeredIcon>, options: Options): Promise<Array<ProcessedIcon>>; | api/@hms.hds.hdsDrawable.d.ts |
| 新增API | NA | 类名：hdsDrawable； API声明： export interface LayeredIcon 差异内容： export interface LayeredIcon | api/@hms.hds.hdsDrawable.d.ts |
| 新增API | NA | 类名：LayeredIcon； API声明：bundleName: string; 差异内容：bundleName: string; | api/@hms.hds.hdsDrawable.d.ts |
| 新增API | NA | 类名：LayeredIcon； API声明：layeredDrawableDescriptor: LayeredDrawableDescriptor; 差异内容：layeredDrawableDescriptor: LayeredDrawableDescriptor; | api/@hms.hds.hdsDrawable.d.ts |
| 新增API | NA | 类名：hdsDrawable； API声明： export interface Icon 差异内容： export interface Icon | api/@hms.hds.hdsDrawable.d.ts |
| 新增API | NA | 类名：Icon； API声明：bundleName: string; 差异内容：bundleName: string; | api/@hms.hds.hdsDrawable.d.ts |
| 新增API | NA | 类名：Icon； API声明：pixelMap: image.PixelMap; 差异内容：pixelMap: image.PixelMap; | api/@hms.hds.hdsDrawable.d.ts |
| 新增API | NA | 类名：hdsDrawable； API声明： export interface ProcessedIcon 差异内容： export interface ProcessedIcon | api/@hms.hds.hdsDrawable.d.ts |
| 新增API | NA | 类名：ProcessedIcon； API声明：readonly bundleName: string; 差异内容：readonly bundleName: string; | api/@hms.hds.hdsDrawable.d.ts |
| 新增API | NA | 类名：ProcessedIcon； API声明：readonly pixelMap: image.PixelMap; 差异内容：readonly pixelMap: image.PixelMap; | api/@hms.hds.hdsDrawable.d.ts |
| 新增API | NA | 类名：hdsDrawable； API声明： export interface Options 差异内容： export interface Options | api/@hms.hds.hdsDrawable.d.ts |
| 新增API | NA | 类名：Options； API声明：size: number; 差异内容：size: number; | api/@hms.hds.hdsDrawable.d.ts |
| 新增API | NA | 类名：Options； API声明：hasBorder?: boolean; 差异内容：hasBorder?: boolean; | api/@hms.hds.hdsDrawable.d.ts |
| 新增API | NA | 类名：Options； API声明：parallelNumber?: number; 差异内容：parallelNumber?: number; | api/@hms.hds.hdsDrawable.d.ts |
