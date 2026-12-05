---
title: "Pen Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-penkit-5111
fileName: js-apidiff-penkit-5111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.1(19) > OS Capabilities > API Change List > APIs Introduced in 5.1.1(19) Beta1"
updated: "2026-09-14 03:12:14"
---
# Pen Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace stylusInteraction Difference: declare namespace stylusInteraction | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name: stylusInteraction; API declaration: function on(type: 'squeeze', receiver: Callback<SqueezeEvent>): void; Difference: function on(type: 'squeeze', receiver: Callback<SqueezeEvent>): void; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name: stylusInteraction; API declaration: function off(type: 'squeeze', receiver?: Callback<SqueezeEvent>): void; Difference: function off(type: 'squeeze', receiver?: Callback<SqueezeEvent>): void; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name: stylusInteraction; API declaration: export interface SqueezeEvent Difference: export interface SqueezeEvent | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name: SqueezeEvent; API declaration: timestamp: number; Difference: timestamp: number; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name: stylusInteraction; API declaration: function on(type: 'doubleTap', receiver: Callback<DoubleTapEvent>): void; Difference: function on(type: 'doubleTap', receiver: Callback<DoubleTapEvent>): void; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name: stylusInteraction; API declaration: function off(type: 'doubleTap', receiver?: Callback<DoubleTapEvent>): void; Difference: function off(type: 'doubleTap', receiver?: Callback<DoubleTapEvent>): void; | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name: stylusInteraction; API declaration: export interface DoubleTapEvent Difference: export interface DoubleTapEvent | api/@hms.officeservice.stylusInteraction.d.ts |
| API added | NA | Class Name: DoubleTapEvent; API declaration: timestamp: number; Difference: timestamp: number; | api/@hms.officeservice.stylusInteraction.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.officeservice.stylusInteraction.d.ts Difference: Penkit | api/@hms.officeservice.stylusInteraction.d.ts |
