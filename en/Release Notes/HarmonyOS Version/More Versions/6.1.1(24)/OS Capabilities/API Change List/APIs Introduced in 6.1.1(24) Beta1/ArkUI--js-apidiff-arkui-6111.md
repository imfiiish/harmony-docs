---
title: "ArkUI"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkui-6111
fileName: js-apidiff-arkui-6111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Beta1"
updated: "2026-09-14 03:12:10"
---
# ArkUI

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API deprecated version changed | Class Name: CrownAction; API declaration: BEGIN = 0 Difference: NA | Class Name: CrownAction; API declaration: BEGIN = 0 Difference: 24 dynamic | component/enums.d.ts |
| Error code added | Class Name: WindowProxy; API declaration: createSubWindowWithOptions(name: string, subWindowOptions: window.SubWindowOptions): Promise<window.Window>; Difference: NA | Class Name: WindowProxy; API declaration: createSubWindowWithOptions(name: string, subWindowOptions: window.SubWindowOptions): Promise<window.Window>; Difference: 1300035 | api/@ohos.arkui.uiExtension.d.ts |
| Error code added | Class Name: WindowProxy; API declaration: createSubWindowWithOptions(name: string, subWindowConfig: window.SubWindowOptions, followCreatorLifecycle: boolean): Promise<window.Window>; Difference: NA | Class Name: WindowProxy; API declaration: createSubWindowWithOptions(name: string, subWindowConfig: window.SubWindowOptions, followCreatorLifecycle: boolean): Promise<window.Window>; Difference: 1300035 | api/@ohos.arkui.uiExtension.d.ts |
| Function changed | Class Name: SecurityComponentMethod; API declaration: id(description: string): T; Difference: description: string | Class Name: SecurityComponentMethod; API declaration: id(id: string): T; Difference: id: string | component/security_component.d.ts |
| API added | NA | Class Name: global; API declaration: export interface DynamicLayoutInterface Difference: export interface DynamicLayoutInterface | api/@ohos.arkui.components.ArkDynamicLayout.d.ts |
| API added | NA | Class Name: global; API declaration: export declare class DynamicLayoutAttribute Difference: export declare class DynamicLayoutAttribute | api/@ohos.arkui.components.ArkDynamicLayout.d.ts |
| API added | NA | Class Name: global; API declaration: export declare const DynamicLayout: DynamicLayoutInterface; Difference: export declare const DynamicLayout: DynamicLayoutInterface; | api/@ohos.arkui.components.ArkDynamicLayout.d.ts |
| API added | NA | Class Name: global; API declaration: export declare const DynamicLayoutInstance: DynamicLayoutAttribute; Difference: export declare const DynamicLayoutInstance: DynamicLayoutAttribute; | api/@ohos.arkui.components.ArkDynamicLayout.d.ts |
| API added | NA | Class Name: global; API declaration: export interface LayoutAlgorithm Difference: export interface LayoutAlgorithm | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: global; API declaration: export class CustomLayoutAlgorithm Difference: export class CustomLayoutAlgorithm | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: CustomLayoutAlgorithm; API declaration: onMeasure(self: FrameNode, constraint: LayoutConstraint): void; Difference: onMeasure(self: FrameNode, constraint: LayoutConstraint): void; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: CustomLayoutAlgorithm; API declaration: onLayout(self: FrameNode, position: Position): void; Difference: onLayout(self: FrameNode, position: Position): void; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: global; API declaration: interface ColumnLayoutAlgorithmOptions Difference: interface ColumnLayoutAlgorithmOptions | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: ColumnLayoutAlgorithmOptions; API declaration: space?: LengthMetrics; Difference: space?: LengthMetrics; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: ColumnLayoutAlgorithmOptions; API declaration: alignItems?: HorizontalAlign; Difference: alignItems?: HorizontalAlign; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: ColumnLayoutAlgorithmOptions; API declaration: justifyContent?: FlexAlign; Difference: justifyContent?: FlexAlign; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: ColumnLayoutAlgorithmOptions; API declaration: isReverse?: boolean; Difference: isReverse?: boolean; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: global; API declaration: export class ColumnLayoutAlgorithm Difference: export class ColumnLayoutAlgorithm | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: ColumnLayoutAlgorithm; API declaration: @Trace public space?: LengthMetrics; Difference: @Trace public space?: LengthMetrics; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: ColumnLayoutAlgorithm; API declaration: @Trace public alignItems?: HorizontalAlign; Difference: @Trace public alignItems?: HorizontalAlign; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: ColumnLayoutAlgorithm; API declaration: @Trace public justifyContent?: FlexAlign; Difference: @Trace public justifyContent?: FlexAlign; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: ColumnLayoutAlgorithm; API declaration: @Trace public isReverse?: boolean; Difference: @Trace public isReverse?: boolean; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: global; API declaration: interface RowLayoutAlgorithmOptions Difference: interface RowLayoutAlgorithmOptions | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: RowLayoutAlgorithmOptions; API declaration: space?: LengthMetrics; Difference: space?: LengthMetrics; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: RowLayoutAlgorithmOptions; API declaration: alignItems?: VerticalAlign; Difference: alignItems?: VerticalAlign; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: RowLayoutAlgorithmOptions; API declaration: justifyContent?: FlexAlign; Difference: justifyContent?: FlexAlign; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: RowLayoutAlgorithmOptions; API declaration: isReverse?: boolean; Difference: isReverse?: boolean; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: global; API declaration: export class RowLayoutAlgorithm Difference: export class RowLayoutAlgorithm | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: RowLayoutAlgorithm; API declaration: @Trace public space?: LengthMetrics; Difference: @Trace public space?: LengthMetrics; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: RowLayoutAlgorithm; API declaration: @Trace public alignItems?: VerticalAlign; Difference: @Trace public alignItems?: VerticalAlign; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: RowLayoutAlgorithm; API declaration: @Trace public justifyContent?: FlexAlign; Difference: @Trace public justifyContent?: FlexAlign; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: RowLayoutAlgorithm; API declaration: @Trace public isReverse?: boolean; Difference: @Trace public isReverse?: boolean; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: global; API declaration: interface StackLayoutAlgorithmOptions Difference: interface StackLayoutAlgorithmOptions | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: StackLayoutAlgorithmOptions; API declaration: alignContent?: LocalizedAlignment; Difference: alignContent?: LocalizedAlignment; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: global; API declaration: export class StackLayoutAlgorithm Difference: export class StackLayoutAlgorithm | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: StackLayoutAlgorithm; API declaration: @Trace public alignContent?: LocalizedAlignment; Difference: @Trace public alignContent?: LocalizedAlignment; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: global; API declaration: interface GridLayoutAlgorithmOptions Difference: interface GridLayoutAlgorithmOptions | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: GridLayoutAlgorithmOptions; API declaration: columnsTemplate?: string \| ItemFillPolicy; Difference: columnsTemplate?: string \| ItemFillPolicy; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: GridLayoutAlgorithmOptions; API declaration: columnsGap?: LengthMetrics; Difference: columnsGap?: LengthMetrics; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: GridLayoutAlgorithmOptions; API declaration: rowsGap?: LengthMetrics; Difference: rowsGap?: LengthMetrics; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: global; API declaration: export class GridLayoutAlgorithm Difference: export class GridLayoutAlgorithm | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: GridLayoutAlgorithm; API declaration: @Trace public columnsTemplate?: string \| ItemFillPolicy; Difference: @Trace public columnsTemplate?: string \| ItemFillPolicy; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: GridLayoutAlgorithm; API declaration: @Trace public columnsGap?: LengthMetrics; Difference: @Trace public columnsGap?: LengthMetrics; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: GridLayoutAlgorithm; API declaration: @Trace public rowsGap?: LengthMetrics; Difference: @Trace public rowsGap?: LengthMetrics; | api/arkui/LayoutAlgorithm.d.ts |
| API added | NA | Class Name: EllipsisMode; API declaration: MULTILINE_START = 3 Difference: MULTILINE_START = 3 | component/enums.d.ts |
| API added | NA | Class Name: EllipsisMode; API declaration: MULTILINE_CENTER = 4 Difference: MULTILINE_CENTER = 4 | component/enums.d.ts |
| API added | NA | Class Name: global; API declaration: declare enum CompetitionStrategy Difference: declare enum CompetitionStrategy | component/enums.d.ts |
| API added | NA | Class Name: CompetitionStrategy; API declaration: DEFAULT = 0 Difference: DEFAULT = 0 | component/enums.d.ts |
| API added | NA | Class Name: CompetitionStrategy; API declaration: COMPETITION = 1 Difference: COMPETITION = 1 | component/enums.d.ts |
| API added | NA | Class Name: global; API declaration: declare enum HdrType Difference: declare enum HdrType | component/xcomponent.d.ts |
| API added | NA | Class Name: HdrType; API declaration: DEFAULT = 0 Difference: DEFAULT = 0 | component/xcomponent.d.ts |
| API added | NA | Class Name: HdrType; API declaration: AIHDR = 1 Difference: AIHDR = 1 | component/xcomponent.d.ts |
| API added | NA | Class Name: ButtonOptions; API declaration: textAlign?: TextAlign; Difference: textAlign?: TextAlign; | api/@ohos.arkui.advanced.Dialog.d.ets |
| API added | NA | Class Name: AdvancedDialogV2Button; API declaration: @Trace textAlign?: TextAlign; Difference: @Trace textAlign?: TextAlign; | api/@ohos.arkui.advanced.DialogV2.d.ets |
| API added | NA | Class Name: AdvancedDialogV2ButtonOptions; API declaration: textAlign?: TextAlign; Difference: textAlign?: TextAlign; | api/@ohos.arkui.advanced.DialogV2.d.ets |
| API added | NA | Class Name: SegmentButton; API declaration: @Prop enableStateAnimation: boolean; Difference: @Prop enableStateAnimation: boolean; | api/@ohos.arkui.advanced.SegmentButton.d.ets |
| API added | NA | Class Name: TabSegmentButtonV2; API declaration: @Param readonly enableStateAnimation?: boolean; Difference: @Param readonly enableStateAnimation?: boolean; | api/@ohos.arkui.advanced.SegmentButtonV2.d.ets |
| API added | NA | Class Name: CapsuleSegmentButtonV2; API declaration: @Param readonly enableStateAnimation?: boolean; Difference: @Param readonly enableStateAnimation?: boolean; | api/@ohos.arkui.advanced.SegmentButtonV2.d.ets |
| API added | NA | Class Name: OperationOption; API declaration: id?: string; Difference: id?: string; | api/@ohos.arkui.advanced.SubHeader.d.ets |
| API added | NA | Class Name: SelectOptions; API declaration: id?: string; Difference: id?: string; | api/@ohos.arkui.advanced.SubHeader.d.ets |
| API added | NA | Class Name: SubHeader; API declaration: @Prop titleId?: string; Difference: @Prop titleId?: string; | api/@ohos.arkui.advanced.SubHeader.d.ets |
| API added | NA | Class Name: SubHeaderV2TitleOptions; API declaration: id?: string; Difference: id?: string; | api/@ohos.arkui.advanced.SubHeaderV2.d.ets |
| API added | NA | Class Name: SubHeaderV2Title; API declaration: @Trace id?: string; Difference: @Trace id?: string; | api/@ohos.arkui.advanced.SubHeaderV2.d.ets |
| API added | NA | Class Name: SubHeaderV2SelectOptions; API declaration: id?: string; Difference: id?: string; | api/@ohos.arkui.advanced.SubHeaderV2.d.ets |
| API added | NA | Class Name: SubHeaderV2Select; API declaration: @Trace id?: string; Difference: @Trace id?: string; | api/@ohos.arkui.advanced.SubHeaderV2.d.ets |
| API added | NA | Class Name: SubHeaderV2OperationItemOptions; API declaration: id?: string; Difference: id?: string; | api/@ohos.arkui.advanced.SubHeaderV2.d.ets |
| API added | NA | Class Name: SubHeaderV2OperationItem; API declaration: @Trace id?: string; Difference: @Trace id?: string; | api/@ohos.arkui.advanced.SubHeaderV2.d.ets |
| API added | NA | Class Name: global; API declaration: export enum AnimationStopMode Difference: export enum AnimationStopMode | api/@ohos.arkui.drawableDescriptor.d.ts |
| API added | NA | Class Name: AnimationStopMode; API declaration: FIRST_FRAME = 0 Difference: FIRST_FRAME = 0 | api/@ohos.arkui.drawableDescriptor.d.ts |
| API added | NA | Class Name: AnimationStopMode; API declaration: LAST_FRAME = 1 Difference: LAST_FRAME = 1 | api/@ohos.arkui.drawableDescriptor.d.ts |
| API added | NA | Class Name: AnimationOptions; API declaration: stopMode?: AnimationStopMode; Difference: stopMode?: AnimationStopMode; | api/@ohos.arkui.drawableDescriptor.d.ts |
| API added | NA | Class Name: ComponentObserver; API declaration: onDrawChildren(callback: Callback<number[]>): void; Difference: onDrawChildren(callback: Callback<number[]>): void; | api/@ohos.arkui.inspector.d.ts |
| API added | NA | Class Name: ComponentObserver; API declaration: offDrawChildren(callback?: Callback<number[]>): void; Difference: offDrawChildren(callback?: Callback<number[]>): void; | api/@ohos.arkui.inspector.d.ts |
| API added | NA | Class Name: UIContext; API declaration: isEasySplit(): boolean; Difference: isEasySplit(): boolean; | api/@ohos.arkui.UIContext.d.ts |
| API added | NA | Class Name: UIContext; API declaration: getPageRootNode(): FrameNode \| null; Difference: getPageRootNode(): FrameNode \| null; | api/@ohos.arkui.UIContext.d.ts |
| API added | NA | Class Name: Window; API declaration: clearWindowMask(): Promise<void>; Difference: clearWindowMask(): Promise<void>; | api/@ohos.window.d.ts |
| API added | NA | Class Name: WindowStage; API declaration: releaseUIContent(): Promise<void>; Difference: releaseUIContent(): Promise<void>; | api/@ohos.window.d.ts |
| API added | NA | Class Name: FloatingBallController; API declaration: setFloatingBallVisibilityInApp(isVisible: boolean): Promise<void>; Difference: setFloatingBallVisibilityInApp(isVisible: boolean): Promise<void>; | api/@ohos.window.floatingBall.d.ts |
| API added | NA | Class Name: BuilderNode; API declaration: postInputEventWithStrategy(event: InputEventType, competitionStrategy?: CompetitionStrategy): boolean; Difference: postInputEventWithStrategy(event: InputEventType, competitionStrategy?: CompetitionStrategy): boolean; | api/arkui/BuilderNode.d.ts |
| API added | NA | Class Name: ReactiveBuilderNode; API declaration: postInputEventWithStrategy(event: InputEventType, competitionStrategy?: CompetitionStrategy): boolean; Difference: postInputEventWithStrategy(event: InputEventType, competitionStrategy?: CompetitionStrategy): boolean; | api/arkui/BuilderNode.d.ts |
| API added | NA | Class Name: CanvasRenderer; API declaration: antialias: boolean \| undefined; Difference: antialias: boolean \| undefined; | component/canvas.d.ts |
| API added | NA | Class Name: MouseEvent; API declaration: eventHandleId?: number; Difference: eventHandleId?: number; | component/common.d.ts |
| API added | NA | Class Name: TouchEvent; API declaration: eventHandleId?: number; Difference: eventHandleId?: number; | component/common.d.ts |
| API added | NA | Class Name: AxisEvent; API declaration: eventHandleId?: number; Difference: eventHandleId?: number; | component/common.d.ts |
| API added | NA | Class Name: global; API declaration: declare type OnNeedSoftkeyboardCallback = () => boolean; Difference: declare type OnNeedSoftkeyboardCallback = () => boolean; | component/common.d.ts |
| API added | NA | Class Name: DragResult; API declaration: UNKNOWN = -1 Difference: UNKNOWN = -1 | component/common.d.ts |
| API added | NA | Class Name: CommonMethod; API declaration: enableClickSoundEffect(enabled: boolean \| undefined): T; Difference: enableClickSoundEffect(enabled: boolean \| undefined): T; | component/common.d.ts |
| API added | NA | Class Name: CommonMethod; API declaration: onNeedSoftkeyboard(onNeedSoftkeyboardCallback: OnNeedSoftkeyboardCallback \| undefined): T; Difference: onNeedSoftkeyboard(onNeedSoftkeyboardCallback: OnNeedSoftkeyboardCallback \| undefined): T; | component/common.d.ts |
| API added | NA | Class Name: NavigationMode; API declaration: AUTO_WITH_ASPECT_RATIO Difference: AUTO_WITH_ASPECT_RATIO | component/navigation.d.ts |
| API added | NA | Class Name: RichEditorBaseController; API declaration: setStyledPlaceholder(styledString: StyledString): void; Difference: setStyledPlaceholder(styledString: StyledString): void; | component/rich_editor.d.ts |
| API added | NA | Class Name: TextStyle; API declaration: readonly fontConfigs?: FontConfigs; Difference: readonly fontConfigs?: FontConfigs; | component/styled_string.d.ts |
| API added | NA | Class Name: TextStyleInterface; API declaration: fontConfigs?: FontConfigs; Difference: fontConfigs?: FontConfigs; | component/styled_string.d.ts |
| API added | NA | Class Name: global; API declaration: declare enum TabsNestedScrollMode Difference: declare enum TabsNestedScrollMode | component/tabs.d.ts |
| API added | NA | Class Name: TabsNestedScrollMode; API declaration: SELF_ONLY = 0 Difference: SELF_ONLY = 0 | component/tabs.d.ts |
| API added | NA | Class Name: TabsNestedScrollMode; API declaration: SELF_FIRST = 1 Difference: SELF_FIRST = 1 | component/tabs.d.ts |
| API added | NA | Class Name: TabsAttribute; API declaration: nestedScroll(value: TabsNestedScrollMode \| undefined): TabsAttribute; Difference: nestedScroll(value: TabsNestedScrollMode \| undefined): TabsAttribute; | component/tabs.d.ts |
| API added | NA | Class Name: TextAreaAttribute; API declaration: horizontalScrolling(enabled: Optional<boolean>): TextAreaAttribute; Difference: horizontalScrolling(enabled: Optional<boolean>): TextAreaAttribute; | component/text_area.d.ts |
| API added | NA | Class Name: LayoutManager; API declaration: getCharacterPositionAtCoordinate(x: number, y: number): PositionWithAffinity \| undefined; Difference: getCharacterPositionAtCoordinate(x: number, y: number): PositionWithAffinity \| undefined; | component/text_common.d.ts |
| API added | NA | Class Name: LayoutManager; API declaration: getGlyphRangeForCharacterRange(charRange: TextRange): Array<TextRange> \| undefined; Difference: getGlyphRangeForCharacterRange(charRange: TextRange): Array<TextRange> \| undefined; | component/text_common.d.ts |
| API added | NA | Class Name: LayoutManager; API declaration: getCharacterRangeForGlyphRange(glyphRange: TextRange): Array<TextRange> \| undefined; Difference: getCharacterRangeForGlyphRange(glyphRange: TextRange): Array<TextRange> \| undefined; | component/text_common.d.ts |
| API added | NA | Class Name: global; API declaration: declare interface FontConfigs Difference: declare interface FontConfigs | component/text_common.d.ts |
| API added | NA | Class Name: FontConfigs; API declaration: fontWeightConfigs?: FontWeightConfigs; Difference: fontWeightConfigs?: FontWeightConfigs; | component/text_common.d.ts |
| API added | NA | Class Name: global; API declaration: declare interface FontWeightConfigs Difference: declare interface FontWeightConfigs | component/text_common.d.ts |
| API added | NA | Class Name: FontWeightConfigs; API declaration: enableVariableFontWeight?: boolean; Difference: enableVariableFontWeight?: boolean; | component/text_common.d.ts |
| API added | NA | Class Name: FontWeightConfigs; API declaration: enableDeviceFontWeightCategory?: boolean; Difference: enableDeviceFontWeightCategory?: boolean; | component/text_common.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.arkui.components.ArkDynamicLayout.d.ts Difference: ArkUI | api/@ohos.arkui.components.ArkDynamicLayout.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.arkui.layoutAlgorithm.d.ts Difference: ArkUI | api/@ohos.arkui.layoutAlgorithm.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api\arkui\LayoutAlgorithm.d.ts Difference: ArkUI | api/arkui/LayoutAlgorithm.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to a class | Class Name: SpanAttribute; API declaration: font(value: Font): SpanAttribute; Difference: font(value: Font): SpanAttribute; | Class Name: SpanAttribute; API declaration: font(value: Font, fontConfigs?: FontConfigs): SpanAttribute; Difference: font(value: Font, fontConfigs?: FontConfigs): SpanAttribute; | component/span.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to a class | Class Name: SpanAttribute; API declaration: fontWeight(value: number \| FontWeight \| ResourceStr): SpanAttribute; Difference: fontWeight(value: number \| FontWeight \| ResourceStr): SpanAttribute; | Class Name: SpanAttribute; API declaration: fontWeight(weight: number \| FontWeight \| ResourceStr, fontWeightConfigs?: FontWeightConfigs): SpanAttribute; Difference: fontWeight(weight: number \| FontWeight \| ResourceStr, fontWeightConfigs?: FontWeightConfigs): SpanAttribute; | component/span.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to a class | Class Name: XComponentAttribute; API declaration: hdrBrightness(brightness: number): XComponentAttribute; Difference: hdrBrightness(brightness: number): XComponentAttribute; | Class Name: XComponentAttribute; API declaration: hdrBrightness(brightness: number, type?: HdrType): XComponentAttribute; Difference: hdrBrightness(brightness: number, type?: HdrType): XComponentAttribute; | component/xcomponent.d.ts |
