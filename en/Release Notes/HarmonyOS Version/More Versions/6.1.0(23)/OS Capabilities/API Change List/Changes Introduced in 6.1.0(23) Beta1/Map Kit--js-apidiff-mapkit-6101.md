---
title: "Map Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mapkit-6101
fileName: js-apidiff-mapkit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:13"
---
# Map Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: MapComponentController; API declaration: isApproveNumberEnabled(): boolean; Difference: isApproveNumberEnabled(): boolean; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: MapComponentController; API declaration: setApproveNumberEnabled(enabled: boolean): void; Difference: setApproveNumberEnabled(enabled: boolean): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: Marker; API declaration: setPriority(priority: number): void; Difference: setPriority(priority: number): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: Marker; API declaration: getPriority(): number; Difference: getPriority(): number; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: MapOptions; API declaration: approveNumberEnabled?: boolean; Difference: approveNumberEnabled?: boolean; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MarkerOptions; API declaration: forceVisible?: boolean; Difference: forceVisible?: boolean; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MarkerOptions; API declaration: priority?: number; Difference: priority?: number; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MarkerOptions; API declaration: minZoom?: number; Difference: minZoom?: number; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MarkerOptions; API declaration: maxZoom?: number; Difference: maxZoom?: number; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: CollisionRule; API declaration: ICON_CASCADE = 3 Difference: ICON_CASCADE = 3 | api/@hms.core.map.mapCommon.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to a class | Class Name: MapComponentController; API declaration: setSphereEnabled(enabled: boolean, animateDuration: number): void; Difference: setSphereEnabled(enabled: boolean, animateDuration: number): void; | Class Name: MapComponentController; API declaration: setSphereEnabled(enabled: boolean, animateDuration: number, cityLight: boolean): void; Difference: setSphereEnabled(enabled: boolean, animateDuration: number, cityLight: boolean): void; | api/@hms.core.map.map.d.ts |
