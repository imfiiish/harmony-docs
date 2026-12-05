---
title: "Accessibility Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-accessibilitykit-510
fileName: js-apidiff-accessibilitykit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:09"
---
# Accessibility Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Custom type changed | Class Name: accessibility; API declaration: type EventType = 'accessibilityFocus' \| 'accessibilityFocusClear' \| 'click' \| 'longClick' \| 'focus' \| 'select' \| 'hoverEnter' \| 'hoverExit' \| 'textUpdate' \| 'textSelectionUpdate' \| 'scroll' \| 'requestFocusForAccessibility' \| 'announceForAccessibility'; Difference: 'accessibilityFocus' \| 'accessibilityFocusClear' \| 'click' \| 'longClick' \| 'focus' \| 'select' \| 'hoverEnter' \| 'hoverExit' \| 'textUpdate' \| 'textSelectionUpdate' \| 'scroll' \| 'requestFocusForAccessibility' \| 'announceForAccessibility' | Class Name: accessibility; API declaration: type EventType = 'accessibilityFocus' \| 'accessibilityFocusClear' \| 'click' \| 'longClick' \| 'focus' \| 'select' \| 'hoverEnter' \| 'hoverExit' \| 'textUpdate' \| 'textSelectionUpdate' \| 'scroll' \| 'requestFocusForAccessibility' \| 'announceForAccessibility' \| 'requestFocusForAccessibilityNotInterrupt' \| 'announceForAccessibilityNotInterrupt' \| 'scrolling'; Difference: 'accessibilityFocus' \| 'accessibilityFocusClear' \| 'click' \| 'longClick' \| 'focus' \| 'select' \| 'hoverEnter' \| 'hoverExit' \| 'textUpdate' \| 'textSelectionUpdate' \| 'scroll' \| 'requestFocusForAccessibility' \| 'announceForAccessibility' \| 'requestFocusForAccessibilityNotInterrupt' \| 'announceForAccessibilityNotInterrupt' \| 'scrolling' | api/@ohos.accessibility.d.ts |
| API added | NA | Class Name: accessibility; API declaration: function isScreenReaderOpenSync(): boolean; Difference: function isScreenReaderOpenSync(): boolean; | api/@ohos.accessibility.d.ts |
| API added | NA | Class Name: accessibility; API declaration: function on(type: 'screenReaderStateChange', callback: Callback<boolean>): void; Difference: function on(type: 'screenReaderStateChange', callback: Callback<boolean>): void; | api/@ohos.accessibility.d.ts |
| API added | NA | Class Name: accessibility; API declaration: function off(type: 'screenReaderStateChange', callback?: Callback<boolean>): void; Difference: function off(type: 'screenReaderStateChange', callback?: Callback<boolean>): void; | api/@ohos.accessibility.d.ts |
| Class Added Optional Member | Class Name: global; API declaration: Difference: NA | Class Name: EventInfo; API declaration: textResourceAnnouncedForAccessibility?: Resource; Difference: textResourceAnnouncedForAccessibility?: Resource; | api/@ohos.accessibility.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: ElementAttributeValues; API declaration: accessibilityNextFocusId?: number; Difference: accessibilityNextFocusId?: number; | api/application/AccessibilityExtensionContext.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: ElementAttributeValues; API declaration: customComponentType?: string; Difference: customComponentType?: string; | api/application/AccessibilityExtensionContext.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: ElementAttributeValues; API declaration: extraInfo?: string; Difference: extraInfo?: string; | api/application/AccessibilityExtensionContext.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: ElementAttributeValues; API declaration: accessibilityPreviousFocusId?: number; Difference: accessibilityPreviousFocusId?: number; | api/application/AccessibilityExtensionContext.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: ElementAttributeValues; API declaration: accessibilityScrollable?: boolean; Difference: accessibilityScrollable?: boolean; | api/application/AccessibilityExtensionContext.d.ts |
