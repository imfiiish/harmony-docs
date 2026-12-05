---
title: "Attribute Modifier"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier
fileName: ts-universal-attributes-attribute-modifier
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Attributes > Dynamic Attributes and Customization"
updated: "2026-12-02 11:59:18"
---
# Attribute Modifier

With the attribute modifier, you can dynamically set component attributes, complete with the **if/else** syntax and polymorphic style. It is applicable to scenarios where the style needs to be dynamically switched based on the component status (such as pressed, focused, disabled, selected, and hovered), improving the flexibility of style management and code reusability.

- This feature is supported since API version 11. Updates will be marked with a superscript to indicate their earliest API version.
- The APIs of this module can be used only in the stage model.
- Ensure that the attributes set in **attributeModifier** are different from those set in other methods. Otherwise, **attributeModifier** does not take effect when the page is refreshed.
- For simple scenarios requiring conditional assignment of a single component attribute, [ternary operators](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-declarative-ui-description#configuring-attributes) provide a concise alternative. Example: **.width(isFullScreen ? 200 : 100)**.
- **attributeModifier** supports custom components since API version 20.
- If a component is in multiple states at the same time and the same attribute is set for each state, the priority of the final style is as follows: floating state < pressed state < focused state < disabled state < selected state. For example, if a component is in both the floating and pressed states and the background color is set for both states, the background color in the pressed state is displayed.

#### attributeModifier

attributeModifier(modifier: AttributeModifier<T>): T

Creates an attribute modifier.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| modifier | [AttributeModifier<T>](#attributemodifiert) | Yes | Modifier for dynamically setting attributes on the current component. The **if/else** syntax is supported. **modifier**: attribute modifier. You need to customize classes to implement the **AttributeModifier** API. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### AttributeModifier<T>

You need a custom class to implement the **AttributeModifier** API.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

In the following APIs, setting the same value or object for the same attribute of the **instance** object will not trigger an update.

#### applyNormalAttribute

applyNormalAttribute?(instance: T): void

Applies the style of a component in the normal state.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| instance | T | Yes | Component attribute class, which identifies the type of component to which attributes will be applied, for example, [ButtonAttribute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#attributes) for the [Button](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button) component and [TextAttribute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#attributes) for the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) component. For details, see [Supported Attribute Types](#supported-attribute-types). |

#### applyPressedAttribute

applyPressedAttribute?(instance: T): void

Applies the style of a component in the pressed state. For implementation examples, see [Example 2: Implementing the Pressed State Effect with a Modifier](#example-2-implementing-the-pressed-state-effect-with-a-modifier) and [Example 8: Implementing the Pressed State Effect for a Custom Component with a Modifier](#example-8-implementing-the-pressed-state-effect-for-a-custom-component-with-a-modifier).

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| instance | T | Yes | Component attribute class, which identifies the type of component to which attributes will be applied, for example, [ButtonAttribute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#attributes) for the [Button](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button) component and [TextAttribute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#attributes) for the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) component. For details, see [Supported Attribute Types](#supported-attribute-types). |

#### applyFocusedAttribute

applyFocusedAttribute?(instance: T): void

Applies the style of a component in the focused state. For the implementation example, see [Example 5: Setting the Focused State Style with a Modifier](#example-5-setting-the-focused-state-style-with-a-modifier).

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| instance | T | Yes | Component attribute class, which identifies the type of component to which attributes will be applied, for example, [ButtonAttribute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#attributes) for the [Button](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button) component and [TextAttribute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#attributes) for the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) component. For details, see [Supported Attribute Types](#supported-attribute-types). |

#### applyDisabledAttribute

applyDisabledAttribute?(instance: T): void

Applies the style of a component in the disabled state. For the implementation example, see [Example 6: Setting the Disabled State Style with a Modifier](#example-6-setting-the-disabled-state-style-with-a-modifier).

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| instance | T | Yes | Component attribute class, which identifies the type of component to which attributes will be applied, for example, [ButtonAttribute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#attributes) for the [Button](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button) component and [TextAttribute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#attributes) for the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) component. For details, see [Supported Attribute Types](#supported-attribute-types). |

#### applySelectedAttribute

applySelectedAttribute?(instance: T): void

Applies the style of a component in the selected state.

In the preceding APIs, **instance** indicates the component type. You can customize these APIs and use them with the **if/else **syntax. For details, see [Example 7: Setting the Selected State Style with a Modifier](#example-7-setting-the-selected-state-style-with-a-modifier).

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| instance | T | Yes | Component attribute class, which identifies the type of component to which attributes will be applied, for example, [ButtonAttribute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#attributes) for the [Button](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button) component and [TextAttribute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#attributes) for the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) component. For details, see [Supported Attribute Types](#supported-attribute-types). |

#### applyHoveredAttribute

applyHoveredAttribute?(instance: T): void

Defines the style of a component in the floating state. For details, see [Example 9: Implementing the Mouse Hover Effect by Binding a Modifier to a Component](#example-9-implementing-the-mouse-hover-effect-by-binding-a-modifier-to-a-component).

**Since:** 26.0.0

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| instance | T | Yes | Component attribute class, which identifies the type of component to which attributes will be applied, for example, [ButtonAttribute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#attributes) for the [Button](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button) component and [TextAttribute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#attributes) for the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) component. For details, see [Supported Attribute Types](#supported-attribute-types). |

#### Supported Attribute Types

| Name | Description |
| --- | --- |
| AlphabetIndexerAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-alphabet-indexer#attributes) of **AlphabetIndexer**. |
| BadgeAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-badge#attributes) of **Badge**. |
| BlankAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-blank#attributes) of **Blank**. |
| ButtonAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#attributes) of **Button**. |
| CalendarPickerAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-calendarpicker#attributes) of **CalendarPicker**. |
| CanvasAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-canvas#attributes) of **Canvas**. |
| CheckboxAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-checkbox#attributes) of **Checkbox**. |
| CheckboxGroupAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-checkboxgroup#attributes) of **CheckboxGroup**. |
| CircleAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-circle#attributes) of **Circle**. |
| ColumnAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column#attributes) of **Column**. |
| ColumnSplitAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-columnsplit#attributes) of **ColumnSplit**. |
| CommonAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes) of **Common**. |
| CounterAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-counter#attributes) of **Counter**. |
| DataPanelAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-datapanel#attributes) of **DataPanel**. |
| DatePickerAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-datepicker#attributes) of **DatePicker**. |
| DividerAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-divider#attributes) of **Divider**. |
| EllipseAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-ellipse#attributes) of **Ellipse**. |
| FlexAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-flex#attributes) of **Flex**. |
| FlowItemAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-flowitem#attributes) of **FlowItem**. |
| FormLinkAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-formlink#attributes) of **FormLink**. |
| GaugeAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-gauge#attributes) of **Gauge**. |
| GridAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#attributes) of **Grid**. |
| GridColAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol#attributes) of **GridCol**. |
| GridItemAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-griditem#attributes) of **GridItem**. |
| GridRowAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow#attributes) of **GridRow**. |
| HyperlinkAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-hyperlink#attributes) of **Hyperlink**. |
| IndicatorComponentAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-swiper-components-indicator#attributes) of **IndicatorComponent**. |
| ImageAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#attributes) of **Image**. |
| ImageAnimatorAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-imageanimator#attributes) of **ImageAnimator**. |
| ImageSpanAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-imagespan#attributes) of **ImageSpan**. |
| ContainerSpanAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-containerspan#attributes) of **ContainerSpan**. |
| LineAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-line#attributes) of **Line**. |
| ListAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#attributes) of **List**. |
| ListItemAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitem#attributes) of **ListItem**. |
| ListItemGroupAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitemgroup#attributes) of **ListItemGroup**. |
| LoadingProgressAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-loadingprogress#attributes) of **LoadingProgress**. |
| MarqueeAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-marquee#attributes) of **Marquee**. |
| MenuAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menu#attributes) of **Menu**. |
| MenuItemAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitem#attributes) of **MenuItem**. |
| MenuItemGroupAttribute | Attributes of [MenuItemGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitemgroup). |
| NavDestinationAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#attributes) of **NavDestination**. |
| NavigationAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#attributes) of **Navigation**. |
| NavigatorAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-navigator#attributes) of **Navigator**. |
| NavRouterAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navrouter#attributes) of **NavRouter**. |
| PanelAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-panel#attributes) of **Panel**. |
| PathAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-path#attributes) of **Path**. |
| PatternLockAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-patternlock#attributes) of **PatternLock**. |
| PolygonAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-polygon#attributes) of **Polygon**. |
| PolylineAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-polyline#attributes) of **Polyline**. |
| ProgressAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-progress#attributes) of **Progress**. |
| QRCodeAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-qrcode#attributes) of **QRCode**. |
| RadioAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-radio#attributes) of **Radio**. |
| RatingAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-rating#attributes) of **Rating**. |
| RectAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-rect#attributes) of **Rect**. |
| RefreshAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-refresh#attributes) of **Refresh**. |
| RelativeContainerAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-relativecontainer#attributes) of **RelativeContainer**. |
| RichEditorAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#attributes) of **RichEditor**. |
| RichTextAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richtext#attributes) of **RichText**. |
| RowAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row#attributes) of **Row**. |
| RowSplitAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-rowsplit#attributes) of **RowSplit**. |
| ScrollAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#attributes) of **Scroll**. |
| ScrollBarAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-scrollbar#attributes) of **ScrollBar**. |
| SearchAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search#attributes) of **Search**. |
| SelectAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select#attributes) of **Select**. |
| ShapeAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-shape#attributes) of **Shape**. |
| SideBarContainerAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer#attributes) of **SideBarContainer**. |
| SliderAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider#attributes) of **Slider**. |
| SpanAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-span#attributes) of **Span**. |
| SymbolSpanAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolspan#attributes) of **SymbolSpan**. |
| StackAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack#attributes) of **Stack**. |
| StepperAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-stepper#attributes) of **Stepper**. |
| StepperItemAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-stepperitem#attributes) of **StepperItem**. |
| SwiperAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper#attributes) of **Swiper**. |
| SymbolGlyphAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph#attributes) of **SymbolGlyph**. |
| TabContentAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabcontent#attributes) of **TabContent**. |
| TabsAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#attributes) of **Tabs**. |
| TextAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#attributes) of **Text**. |
| TextAreaAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textarea#attributes) of **TextArea**. |
| TextClockAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textclock#attributes) of **TextClock**. |
| TextInputAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#attributes) of **TextInput**. |
| TextPickerAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textpicker#attributes) of **TextPicker**. |
| TextTimerAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-texttimer#attributes) of **TextTimer**. |
| TimePickerAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-timepicker#attributes) of **TimePicker**. |
| ToggleAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-toggle#attributes) of **Toggle**. |
| VideoAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-media-components-video#attributes) of **Video**. |
| WaterFlowAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#attributes) of **WaterFlow**. |
| XComponentAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent#attributes) of **XComponent**. |
| ParticleAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-particle-animation#attributes) of **Particle**. |
| UIPickerComponentAttribute22+ | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-ui-picker-component#attributes) of **UIPickerComponent**. |
| UIExtensionComponentAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-uiextension#properties) of **UIExtensionComponent**. |
| ContainerReaderAttribute | [Attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-containerreader#attributes) of **ContainerReader**. **Since:** 26.0.0 |

- StepperAttribute is supported since API version 11 and is deprecated since API version 22. You are advised to use SwiperAttribute instead.
- StepperItemAttribute is supported since API version 11 and is deprecated since API version 22. You are advised to use SwiperAttribute instead.
- NavigatorAttribute is supported since API version 11 and is deprecated since API version 20. You are advised to use NavigationAttribute instead.
- NavRouterAttribute is supported since API version 11 and is deprecated since API version 20. You are advised to use NavigationAttribute instead.
- PanelAttribute is supported since API version 11 and deprecated since API version 20. You are advised to use the general attribute bindSheet instead.

**Supported attributes**

1. Attributes that accept or return a CustomBuilder are not supported.
2. Attributes whose input is of the modifier type are not supported. The specific attributes are as follows: attributeModifier, drawModifier, and gestureModifier.
3. Attribute related to animation are not supported.
4. Attributes of the gesture type are not supported.
5. The stateStyles attribute is not supported.
6. Deprecated attributes are not supported.

When unsupported or unimplemented attributes are used, exceptions such as "Method not implemented.", "is not callable", or "Builder is not supported." are thrown. For details about the supported modifiers, see [attributeModifier Support for Attributes and Events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-user-defined-extension-attributemodifier#attributemodifier-support-for-attributes-and-events).

#### Custom Modifier

Custom modifiers can be used in building components and configuring attributes since API version 12. Through the custom modifiers, you can call the attribute and style APIs of encapsulated components. This is applicable to scenarios where component property configuration needs to be encapsulated and reused. It simplifies component style management and improves code reusability.

**Supported custom modifiers**

| Name | Description |
| --- | --- |
| CommonModifier | Modifier corresponding to the general attribute. |
| ColumnModifier | - |
| ColumnSplitModifier | - |
| RowModifier | - |
| RowSplitModifier | - |
| SideBarContainerModifier | - |
| BlankModifier | - |
| DividerModifier | - |
| GridColModifier | - |
| GridRowModifier | - |
| NavDestinationModifier | - |
| NavigatorModifier | - |
| StackModifier | - |
| NavigationModifier | - |
| NavRouterModifier | - |
| StepperItemModifier | - |
| StepperModifier20+ | - |
| TabsModifier | - |
| GridModifier | - |
| GridItemModifier | - |
| ListModifier | - |
| ListItemModifier | - |
| ListItemGroupModifier | - |
| ScrollModifier | - |
| SwiperModifier | - |
| WaterFlowModifier | - |
| ButtonModifier | - |
| CounterModifier | - |
| TextPickerModifier | - |
| TimePickerModifier | - |
| ToggleModifier | - |
| CalendarPickerModifier | - |
| CheckboxModifier | - |
| CheckboxGroupModifier | - |
| DatePickerModifier | - |
| RadioModifier | - |
| RatingModifier | - |
| SelectModifier | - |
| SliderModifier | - |
| PatternLockModifier | - |
| SpanModifier | - |
| SymbolSpanModifier | - |
| ContainerSpanModifier | - |
| RichEditorModifier | - |
| RefreshModifier | - |
| SearchModifier | - |
| TextAreaModifier | - |
| TextModifier | - |
| TextInputModifier | - |
| ImageSpanModifier | - |
| ImageAnimatorModifier | - |
| ImageModifier | - |
| VideoModifier | - |
| DataPanelModifier | - |
| GaugeModifier | - |
| LoadingProgressModifier | - |
| MarqueeModifier | - |
| ProgressModifier | - |
| QRCodeModifier | - |
| TextClockModifier | - |
| TextTimerModifier | - |
| LineModifier | - |
| PathModifier | - |
| PolygonModifier | - |
| PolylineModifier | - |
| RectModifier | - |
| ShapeModifier | - |
| AlphabetIndexerModifier | - |
| FormComponentModifier | - |
| HyperlinkModifier | - |
| MenuModifier | - |
| MenuItemModifier | - |
| PanelModifier | - |
| SymbolGlyphModifier | - |
| ParticleModifier | - |
| UIPickerComponentModifier22+ | - |
| ContainerReaderModifier | **Since:** 26.0.0 |

**CommonModifier** can be used for unexposed components.

- StepperModifier is supported since API version 20 and is deprecated since API version 22. You are advised to use SwiperModifier instead.
- StepperItemModifier is supported since API version 12 and is deprecated since API version 22. You are advised to use SwiperModifier instead.
- NavigatorModifier is supported since API version 12 and is deprecated since API version 20. You are advised to use NavigationModifier instead.
- NavRouterModifier is supported since API version 12 and deprecated since API version 20. You are advised to use NavigationModifier instead.
- PanelModifier is supported since API version 12 and deprecated since API version 20. You are advised to use the general attribute bindSheet instead.

**Precautions**

1. When a custom modifier is applied to a component, the corresponding attribute of the component takes effect.
2. Updating the attribute value of a custom modifier changes the corresponding attribute of the component to which the modifier is applied. The custom modifier is a base class, and the constructed object is a child class object. When using the object, use as to assert the type as a child class.
3. With a custom modifier applied to two components, updating the attribute value of the custom modifier changes the corresponding attributes of both components.
4. If attributes A and B are set through a custom modifier, and then attributes C and D are set through other means, all the four attributes take effect on the component.
5. Custom modifiers do not support change detection of state data decorated with @State. For details, see Example 3: Understanding Custom Modifiers Do Not Support State Data Changes.
6. When attributes are set through **attributeModifier **for multiple times, the effective attributes are the union of all attributes. For the same attribute, the value of the last setting prevails.

#### Example

#### Example 1: Switching the Background Color with a Modifier

This example demonstrates how to switch the background color of a **Button** component by binding it to a modifier.

```
// xxx.ets
// Set the custom AttributeModifier for the Button component attributes.
class MyButtonModifier implements AttributeModifier<ButtonAttribute> {
  public isDark: boolean = false;

  applyNormalAttribute(instance: ButtonAttribute): void {
    if (this.isDark) {
      instance.backgroundColor(Color.Black);
    } else {
      instance.backgroundColor(Color.Red);
    }
  }
}

@Entry
@Component
struct AttributeDemo {
  @State modifier: MyButtonModifier = new MyButtonModifier();

  build() {
    Row() {
      Column() {
        Button('Button')
          .attributeModifier(this.modifier)
          .onClick(() => {
            this.modifier.isDark = !this.modifier.isDark;
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/4OpHEvTJSc-b0Nh1A2SFcw/en-us_image_0000002800270964.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B0D9C1A55908F1EEDA5393A33E895C6FB3620101E6E3A7F5745D32A001C6FD4)

#### Example 2: Implementing the Pressed State Effect with a Modifier

This example demonstrates how to implement a pressed state effect for a **Button** component by binding it to a modifier. For details about how to use the attribute modifier with state management V2, see [Modifier](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-v1-v2-migration-inner-object#modifier).

```
// xxx.ets
// Set the custom AttributeModifier for the Button component attributes.
class MyButtonModifier implements AttributeModifier<ButtonAttribute> {
  applyNormalAttribute(instance: ButtonAttribute): void {
    instance.backgroundColor(Color.Black);
  }

  applyPressedAttribute(instance: ButtonAttribute): void {
    instance.backgroundColor(Color.Red);
  }
}

@Entry
@Component
struct AttributePressedDemo {
  @State modifier: MyButtonModifier = new MyButtonModifier();

  build() {
    Row() {
      Column() {
        Button('Button')
          .attributeModifier(this.modifier)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/6-S520bZQqi8bNWDWid0Yg/en-us_image_0000002800270964.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC01F800007EF546D5494E245EAF0C51DC217463DAB3FF7201D5F021514288CA)

#### Example 3: Understanding Custom Modifiers Do Not Support State Data Changes

This example shows how to set the width of a custom modifier using state data. Custom modifiers do not support observing changes in data decorated with the @State decorator. Therefore, the width does not change when the button is clicked.

```
import { CommonModifier } from '@kit.ArkUI';

const TEST_TAG: string = 'AttributeModifier';

// Set the custom AttributeModifier for the universal component attributes.
class MyModifier extends CommonModifier {
  applyNormalAttribute(instance: CommonAttribute): void {
    super.applyNormalAttribute?.(instance);
  }
}

@Component
struct MyImage1 {
  @Link modifier: CommonModifier;

  build() {
    Image($r('app.media.startIcon')).attributeModifier(this.modifier as MyModifier)
  }
}

@Entry
@Component
struct Index {
  index: number = 0;
  @State width1: number = 100;
  @State height1: number = 100;
  @State myModifier: CommonModifier = new MyModifier().width(this.width1).height(this.height1).margin(10);

  build() {
    Column() {
      Button($r('app.string.EntryAbility_label'))
        .margin(10)
        .onClick(() => {
          console.info(TEST_TAG, 'onClick');
          this.index++;
          if (this.index % 2 === 1) {
            this.width1 = 10;
            console.info(TEST_TAG, 'setGroup1');
          } else {
            this.height1 = 10;
            console.info(TEST_TAG, 'setGroup2');
          }
        })
      MyImage1({ modifier: this.myModifier })
    }
    .width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/RyyQS4Y6QkibQtJd01ZHIw/en-us_image_0000002800111026.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=3AF2A350AA2B905305B6E5AC32F93054C01F2F0BF92EA3CD4483B75DD7F6DF7C)

#### Example 4: Combining Modifier and Custom Modifier Attributes

In this example, the **width**, **height**, and **margin** attributes are set using a custom Modifier. When the button is clicked, the [borderStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#borderstyle) and [borderWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#borderwidth) attributes are set. After the button is clicked, the five attributes take effect at the same time.

```
import { CommonModifier } from '@kit.ArkUI';

const TEST_TAG: string = 'AttributeModifier';

// Set the custom AttributeModifier for the universal component attributes.
class MyModifier extends CommonModifier {
  applyNormalAttribute(instance: CommonAttribute): void {
    super.applyNormalAttribute?.(instance);
  }

  public setGroup1(): void {
    this.borderStyle(BorderStyle.Dotted);
    this.borderWidth(8);
  }

  public setGroup2(): void {
    this.borderStyle(BorderStyle.Dashed);
    this.borderWidth(8);
  }
}

@Component
struct MyImage1 {
  @Link modifier: CommonModifier;

  build() {
    Image($r('app.media.startIcon')).attributeModifier(this.modifier as MyModifier)
  }
}

@Entry
@Component
struct Index {
  @State myModifier: CommonModifier = new MyModifier().width(100).height(100).margin(10);
  index: number = 0;

  build() {
    Column() {
      Button($r('app.string.EntryAbility_label'))
        .margin(10)
        .onClick(() => {
          console.info(TEST_TAG, 'onClick');
          this.index++;
          if (this.index % 2 === 1) {
            (this.myModifier as MyModifier).setGroup1();
            console.info(TEST_TAG, 'setGroup1');
          } else {
            (this.myModifier as MyModifier).setGroup2();
            console.info(TEST_TAG, 'setGroup2');
          }
        })
      MyImage1({ modifier: this.myModifier })
    }
    .width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/X1RdOa9qR9yQAVHOld-nJw/en-us_image_0000002828550917.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=660D12EFB0B02EA2898E09E2F432AA628173A58CEC007543DA01CD6E2467ED56)

#### Example 5: Setting the Focused State Style with a Modifier

This example demonstrates how to implement a focused state style for a **Button** component by binding it to a modifier. After **Button2** is clicked, the **Button** component displays the focused style when it has focus.

```
// Set the custom AttributeModifier for the Button component attributes.
class MyButtonModifier implements AttributeModifier<ButtonAttribute> {

  applyNormalAttribute(instance: ButtonAttribute): void {
    instance.backgroundColor(Color.Blue);
  }
  applyFocusedAttribute(instance: ButtonAttribute): void {
    instance.backgroundColor(Color.Green);
  }
}

@Entry
@Component
struct AttributeDemo {
  @State modifier: MyButtonModifier = new MyButtonModifier();
  @State isDisable: boolean = true;

  build() {
    Row() {
      Column() {
        Button('Button')
          .attributeModifier(this.modifier)
          .enabled(this.isDisable)
          .id('app')
        Divider().vertical(false).strokeWidth(15).color(Color.Transparent)
        Button('Button2')
          .onClick(() => {
            this.getUIContext().getFocusController().activate(true);
            this.getUIContext().getFocusController().requestFocus('app');
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/m7ja1Z0tS8-zWL3zjKDh6Q/en-us_image_0000002828670849.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=13D3E4DB3E6F7CD7DEC968E0E994789EE3D7506864DB14FDC8C3F18B263853F4)

#### Example 6: Setting the Disabled State Style with a Modifier

This example demonstrates how to implement a disabled state style for a **Button** component by binding it to a modifier. After **Button2** is clicked, the **Button** component displays the disabled style when it is disabled.

```
// Set the custom AttributeModifier for the Button component attributes.
class MyButtonModifier implements AttributeModifier<ButtonAttribute> {
  applyDisabledAttribute(instance: ButtonAttribute): void {
    instance.width(200);
  }
}

@Entry
@Component
struct AttributeDemo {
  @State modifier: MyButtonModifier = new MyButtonModifier();
  @State isDisable: boolean = true;

  build() {
    Row() {
      Column() {
        Button('Button')
          .attributeModifier(this.modifier)
          .enabled(this.isDisable)
        Divider().vertical(false).strokeWidth(15).color(Color.Transparent)
        Button('Button2')
          .onClick(() => {
            this.isDisable = !this.isDisable;
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/dXZyX812S32YSwKsTeo5Aw/en-us_image_0000002800270966.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=1523A2C44F76114D8FACCFFB1CD8DF744CCCE6253AF7BB094407E64C20E34378)

#### Example 7: Setting the Selected State Style with a Modifier

This example uses **Radio** to bind Modifier to implement the style effect when a component is selected.

```
// Set the custom AttributeModifier for the Radio component attributes.
class MyRadioModifier implements AttributeModifier<RadioAttribute> {
  applyNormalAttribute(instance: RadioAttribute): void {
    instance.backgroundColor(Color.Blue);
  }

  applySelectedAttribute(instance: RadioAttribute): void {
    instance.backgroundColor(Color.Red);
    instance.borderWidth(2);
  }
}

@Entry
@Component
struct AttributeDemo {
  @State modifier: MyRadioModifier = new MyRadioModifier();
  @State value: boolean = false;

  build() {
    Row() {
      Column() {
        Radio({ value: 'Radio1', group: 'radioGroup1' })
          .checked(this.value)
          .height(50)
          .width(50)
          .borderWidth(0)
          .borderRadius(30)
          .onClick(() => {
            this.value = !this.value;
          })
          .attributeModifier(this.modifier)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/QX6APhWpSmOgVEvCls9QKQ/en-us_image_0000002800111028.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A21D2FD7D5AE3D9A8DB4CD1902232472306B82889957601F5A3F2C6A61E25C5)

#### Example 8: Implementing the Pressed State Effect for a Custom Component with a Modifier

This example demonstrates how to implement a pressed state effect for a custom component (**Common**) by binding it to a modifier.

```
// xxx.ets
// Set the custom AttributeModifier for the custom component attributes.
class CustomModifier implements AttributeModifier<CommonAttribute> {
  applyNormalAttribute(instance: CommonAttribute): void {
    instance.backgroundColor(Color.Blue);
  }

  applyPressedAttribute(instance: CommonAttribute): void {
    instance.backgroundColor(Color.Gray);
  }
}

@Entry
@Component
struct AttributePressedDemo {
  @State modifier: CustomModifier = new CustomModifier();

  build() {
    Row() {
      Column() {
        ChildComponent()
          .attributeModifier(this.modifier)
      }
      .width('100%')
    }
    .height('100%')
  }
}

// Custom component
@Component
struct ChildComponent {
  build() {
    Text('common')
      .fontColor(Color.White)
      .fontSize(28)
      .textAlign(TextAlign.Center)
      .width('35%')
      .height('10%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/oPTOwB-5S-myY3TmtD-qJg/en-us_image_0000002828550919.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=86C8A4010460D7B33C9D6A9CE28EB0A860BB772A32DFC1AD00D194C4EA2C63E4)

#### Example 9: Implementing the Mouse Hover Effect by Binding a Modifier to a Component

In this example, the mouse hover state is implemented by binding a button to a Modifier. When the mouse pointer moves to the button, the background color of the button changes to red, indicating the hovered state. When the mouse pointer leaves the button, the background color of the button changes to black, indicating the normal state. In addition, you can use the [applyHoveredAttribute](#applyhoveredattribute) API to set the hovered state style.

The [applyHoveredAttribute](#applyhoveredattribute) API is added since API version 26.0.0.

```
// xxx.ets
// Set the custom AttributeModifier for the Button component attributes.
class MyButtonModifier implements AttributeModifier<ButtonAttribute> {
  applyNormalAttribute(instance: ButtonAttribute): void {
    instance.backgroundColor(Color.Black);
  }

  // Set the hovered state style.
  applyHoveredAttribute(instance: ButtonAttribute): void {
    instance.backgroundColor(Color.Red);
  }
}

@Entry
@Component
struct AttributeHoveredDemo {
  @State modifier: MyButtonModifier = new MyButtonModifier();

  build() {
    Row() {
      Column() {
        Button('Button')
          .attributeModifier(this.modifier)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/KDKNh4z9RWiBmx1zQoGVNA/en-us_image_0000002828670851.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=25B7BCE96EC3EB9A4EC6F29CCBBCA39E6A96B15A6B41071F2EBF213AD30704AE)
