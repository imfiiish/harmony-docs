---
title: "Menu Control"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-menu
fileName: ts-universal-attributes-menu
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Attributes > Dialog Box Control"
updated: "2026-12-02 11:59:41"
---
# Menu Control

A context menu – a vertical list of items – can be bound to a component and displayed by long-pressing, clicking, or right-clicking the component. Menu control is applicable to scenarios where shortcut operations, setting options, or context-related operations are required. It provides users with convenient operation entries and improves the interaction experience of applications. The menu content and style can be customized to flexibly adapt to different service requirements.

- The feature is supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.
- Multi-level menus cannot be displayed using **bindMenu** and **bindContextMenu** in **CustomBuilder**. Use the [Menu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menu) component instead.
- The text in the context menu cannot be selected by long-pressing.
- When the window size changes or the menu content area is tapped, the menu is automatically hidden.
- If the component bound to the menu is a draggable node and **preview** is not specified for **bindContextMenu**, the drag preview will be displayed when the menu is displayed, and the menu options and preview will not avoid each other. You can set preview or set the target node to be non-draggable based on the application scenario.
- Since API version 12, menus allow users to display a submenu with a 500 ms long press, with the pressed state following the movement of the finger.
  1. This feature is only available in scenarios where the [Menu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menu) component is used and the child components include [MenuItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitem) or [MenuItemGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitemgroup).
  2. This feature is only available for menus with [MenuPreviewMode](#menupreviewmode11) set to **NONE**.
- The maximum width of a menu is limited by the grids occupied by the device. Even if the width is set to 100%, the menu does not occupy the entire screen.
- When the component object bound to the menu is destroyed, the menu disappears.
- [bindContextMenu](#bindcontextmenu8) can be displayed only in the subwindow. [bindMenu](#bindmenu) can be configured to display in subwindows by setting the **showInSubWindow** property in [MenuOptions](#menuoptions10).

#### bindMenu

bindMenu(content: Array<MenuElement> | CustomBuilder, options?: MenuOptions): T

Binds a menu to this component, which is displayed when the user clicks the component. The displayed menu items support icon+text arrangement and component customization.

This API can be called within [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier) since API version 20 only if the input parameter type of **content** is Array<MenuElement>.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| content | Array<[MenuElement](#menuelement)> \| [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | Yes | Array of menu item icons and text, or custom component. |
| options | [MenuOptions](#menuoptions10) | No | Parameters of the context menu. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### bindMenu11+

bindMenu(isShow: boolean, content: Array<MenuElement> | CustomBuilder, options?: MenuOptions): T

Binds a menu to a component. **isShow** specifies whether to display a menu. The displayed menu items support icon+text arrangement and component customization.

This API can be called within [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier) since API version 20 only if the input parameter type of **content** is Array<MenuElement>.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| isShow | boolean | Yes | Menu visibility. The menu can be displayed only after the entire page is fully constructed. Setting this parameter to **true** during page construction will cause incorrect positioning and layout. Since API version 18, this parameter supports two-way binding through the [!! syntax](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-binding#two-way-binding-between-built-in-component-parameters). **true**: Display the menu. **false**: Close the menu. Default value: **false** |
| content | Array<[MenuElement](#menuelement)> \| [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | Yes | Array of menu item icons and text, or custom component. |
| options | [MenuOptions](#menuoptions10) | No | Parameters of the context menu. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### bindContextMenu8+

bindContextMenu(content: CustomBuilder, responseType: ResponseType, options?: ContextMenuOptions): T

Binds a menu to a component. The display or hiding of the menu is triggered via long press or right-click, with custom menu items. To use the code logic to control the display and hiding of menus, use [bindContextMenu12+](#bindcontextmenu12).

- **bindContextMenu** (implemented in subwindows by default) is not supported in input method windows. For details, see the constraints in [createPanel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethodengine#createpanel10-1) of the input method framework documentation.
- This API cannot be called within [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier).

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| content | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | Yes | Builder of the custom menu content. |
| responseType | [ResponseType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#responsetype8) | Yes | How the context menu is triggered, which can be long-press or right-click. Long pressing with a mouse device is not supported. |
| options | [ContextMenuOptions](#contextmenuoptions10) | No | Parameters of the context menu. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### bindContextMenu12+

bindContextMenu(isShown: boolean, content: CustomBuilder, options?: ContextMenuOptions): T

Binds a menu to a component. **isShown** specifies whether to display a menu.

When **isShown** is **true**, the menu is displayed. When **isShown** is **false**, the menu is hidden. Menu items can be customized.

The position where the menu is displayed is determined only by the [placement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#placement8) parameter, and is irrelevant to the position where the menu is clicked.

- **bindContextMenu** (implemented in subwindows by default) is not supported in input method windows. For details, see the constraints in [createPanel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethodengine#createpanel10-1) of the input method framework documentation.
- This API cannot be called within [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier).

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Atomic service API**: This API can be used in atomic services since API version 12.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| isShown | boolean | Yes | Menu visibility. The menu can be displayed properly only when the related page has been constructed. If this parameter is set to **true** before the construction is complete, display issues, such as misplacement, distortion, or failure to pop up, may occur. To trigger dragging by long presses is not supported. Since API version 18, this parameter supports two-way binding through the [!! syntax](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-binding#two-way-binding-between-built-in-component-parameters). **true**: Display the menu. **false**: Close the menu. Default value: **false** |
| content | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | Yes | Builder of the custom menu content. |
| options | [ContextMenuOptions](#contextmenuoptions10) | No | Parameters of the context menu. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### bindContextMenuWithResponse23+

bindContextMenuWithResponse(content: CustomBuilderT<ResponseType> | undefined, options?: ContextMenuOptions): T

Binds a menu to a component. The display or hiding of the menu is triggered via long press or right-click, with custom styles and content.

- **bindContextMenuWithResponse** (implemented in subwindows by default) is not supported in input method windows. For details, see the constraints in [createPanel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethodengine#createpanel10-1) of the input method framework documentation.
- This API cannot be called within [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier).

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| content | [CustomBuilderT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuildertt23)<[ResponseType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#responsetype8)> \| undefined | Yes | Builder of the custom menu content. The input parameter is the menu triggering mode, which can be used to implement differentiated content. If this parameter is set to **undefined**, no menu is displayed. |
| options | [ContextMenuOptions](#contextmenuoptions10) | No | Parameters of the context menu. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### bindContextMenuByResponseType

bindContextMenuByResponseType(content: CustomBuilder | Array<MenuElement>, responseType: ResponseType, options?: ContextMenuOptions): T

Binds a menu to the component. The menu is displayed or hidden when the user presses and holds or right-clicks the component. Menu items in custom or fixed styles are supported.

- The **bindContextMenuByResponseType** method (implemented by the default subwindow) cannot be used in the input method window. For details, see the restrictions of the input method framework [createPanel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethodengine#createpanel10-1).
- This API cannot be called within [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier).

**Since:** 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| content | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) \| Array<[MenuElement](#menuelement)> | Yes | Custom menu content builder, or a menu with a fixed style. If this parameter is set to **undefined**, no menu is displayed. |
| responseType | [ResponseType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#responsetype8) | Yes | How the context menu is triggered, which can be long-press or right-click. Long pressing with a mouse device is not supported. |
| options | [ContextMenuOptions](#contextmenuoptions10) | No | Parameters of the context menu. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### bindContextMenuWithResponse

bindContextMenuWithResponse(content: CustomBuilderT<ResponseType> | Array<MenuElement> | undefined, options?: ContextMenuOptions): T

Binds a menu to the component. The menu is displayed or hidden by pressing and holding or right-clicking. The menu items can be customized or have a fixed style. When the menu items are customized, you can implement differentiated content based on the triggering mode.

- **bindContextMenuWithResponse** (implemented in subwindows by default) is not supported in input method windows. For details, see the constraints in [createPanel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethodengine#createpanel10-1) of the input method framework documentation.
- This API cannot be called within [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier).

**Since:** 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| content | [CustomBuilderT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuildertt23)<[ResponseType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#responsetype8)> \| Array<[MenuElement](#menuelement)> \| undefined | Yes | Builder of the custom menu content. The input parameter is the menu triggering mode, which can be used to implement differentiated content. Alternatively, use a fixed-style menu. If this parameter is set to **undefined**, no menu is displayed. |
| options | [ContextMenuOptions](#contextmenuoptions10) | No | Parameters of the context menu. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### bindContextMenuByIsShow

bindContextMenuByIsShow(isShow: boolean, content: CustomBuilder | Array<MenuElement>, options?: ContextMenuOptions): T

Binds a menu to a component. **isShow** specifies whether to display a menu.

The menu items support custom and fixed style arrays.

The position where the menu is displayed is determined only by the [placement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#placement8) parameter, and is irrelevant to the position where the menu is tapped.

- The **bindContextMenuByIsShow** method (implemented by the default subwindow) cannot be used in the input method window. For details, see the restrictions of the input method framework [createPanel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethodengine#createpanel10-1).
- This API cannot be called within [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier).

**Since:** 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| isShow | boolean | Yes | Allows you to control the display and hiding of the menu through status variables. The menu can be displayed properly only when the related page has been constructed. If this parameter is set to **true** before the construction is complete, display issues, such as misplacement, distortion, or failure to pop up, may occur. To trigger dragging by long presses is not supported. This parameter supports two-way binding through the [!! syntax](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-binding#two-way-binding-between-built-in-component-parameters). **true**: Display the menu. **false**: Close the menu. Default value: **false** |
| content | [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) \| Array<[MenuElement](#menuelement)> | Yes | Custom menu content builder or menu with a fixed style. |
| options | [ContextMenuOptions](#contextmenuoptions10) | No | Parameters of the context menu. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### MenuElement

Configures icon, text, and interaction information of a menu item.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| value | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | No | Menu item text. **Atomic service API**: This API can be used in atomic services since API version 11. |
| icon10+ | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Menu item icon. **Atomic service API**: This API can be used in atomic services since API version 11. **Model restriction**: This API can be used only in the stage model. |
| enabled11+ | boolean | No | Yes | Whether the menu item can be interacted with. **true**: The menu item can be interacted with. **false**: The menu item cannot be interacted with. Default value: **true**. **Atomic service API**: This API can be used in atomic services since API version 12. **Model restriction**: This API can be used only in the stage model. |
| action | () => void | No | No | Action triggered when a menu item is clicked. **Atomic service API**: This API can be used in atomic services since API version 11. |
| symbolIcon12+ | [SymbolGlyphModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-text-style#symbolglyphmodifier12) | No | Yes | Icon of a menu item. You can configure the menu item icon using **Modifier**. If both **symbolIcon** and **icon** are configured, the icon is not displayed. **Atomic service API**: This API can be used in atomic services since API version 12. **Model restriction**: This API can be used only in the stage model. |

#### MenuOptions10+

Sets the parameters of the pop-up menu, which are inherited from [ContextMenuOptions](#contextmenuoptions10).

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| title | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Menu title. **NOTE** This parameter is effective only when **content** is set to Array<[MenuElement](#menuelement)>. **Atomic service API**: This API can be used in atomic services since API version 11. |
| showInSubWindow11+ | boolean | No | Yes | Whether to show the menu in a subwindow. **true**: The menu is displayed in a subwindow. **false**: The menu is not displayed in a subwindow. Default value: **true** for PCs and 2-in-1 devices, and **false** for other devices. **NOTE** This parameter can be set to **false** only on devices whose default value is **true**. On devices whose default value is **false**, setting this parameter to **true** does not take effect. **Atomic service API**: This API can be used in atomic services since API version 12. |

#### ContextMenuOptions10+

Configures menu item information.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| offset | [Position](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#position) | No | Yes | Offset for showing the context menu, which should not cause the menu to extend beyond the screen. Default value: **{ x: 0, y: 0 }**, in vp. The percentage cannot be set. **NOTE** When the menu is displayed relative to the parent component area, the width or height of the area is automatically counted into the offset based on the **placement** attribute of the menu. Table 1 describes the relationship between the final **offset** value and the **placement** value. If this parameter is not set, or set to an abnormal value or **undefined**, the default value **{ x: 0, y: 0 }** is used. If the offset exceeds the screen range, it will be constrained to the nearest point within the screen range. If the display position of the menu is adjusted (different from the main direction of the initial **placement** value), the offset value is invalid. **Atomic service API**: This API can be used in atomic services since API version 11. |
| placement | [Placement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#placement8) | No | Yes | Preferred position of the context menu. If the set position is insufficient for holding the component, it will be automatically adjusted. **NOTE** 1. When this parameter is used as the input parameter of [bindMenu](#bindmenu11), its default value is **Placement.BottomLeft**. 2. When this parameter is used as the input parameter of [bindContextMenu8+](#bindcontextmenu8) or [bindContextMenuWithResponse23+](#bindcontextmenuwithresponse23), the menu is displayed at the click position. 3. When this parameter is used as the input parameter of [bindContextMenu12+](#bindcontextmenu12), its default value is **Placement.BottomLeft**. 4. If the value of **placement** is **undefined**, **null**, or empty, the default value is used. **Atomic service API**: This API can be used in atomic services since API version 11. |
| enableArrow | boolean | No | Yes | Whether to display an arrow. If the size and position of the context menu are insufficient for holding an arrow, no arrow is displayed. Default value: **false**, indicating that no arrow is displayed. **NOTE** When **enableArrow** is set to **true** and **placement** is not set or set to an invalid value, the arrow is displayed above the target object by default. (For details about the relationship between the default menu position and the API, see Table 3.) Otherwise, the arrow is displayed based on the position specified by **placement**. If the position is insufficient for holding the arrow, it is automatically adjusted. When **enableArrow** is **undefined**, no arrow is displayed. If **preview** is set to **MenuPreviewMode.IMAGE** or **CustomBuilder**, no arrow will be displayed even when **enableArrow** is **true**. This API is supported in **bindContextMenu** since API version 10 and **bindMenu** since API version 12. **Atomic service API**: This API can be used in atomic services since API version 11. |
| enableHoverMode18+ | boolean | No | Yes | Whether to respond when the device is in hover mode (semi-folded state), that is, whether it triggers avoidance of the crease area in hover mode. Default value: **false**. For PC and 2-in-1 devices, the default value is **true**. If this parameter is not set or set to an invalid value, the default value is used. **NOTE** 1. If the menu display position is within the crease area in hover mode, it will not respond in hover mode. 2. This parameter is supported on PCs and 2-in-1 devices as of API version 20. 3. This parameter is supported only on PCs and 2-in-1 devices in waterfall layout mode. **Atomic service API**: This API can be used in atomic services since API version 18. |
| arrowOffset | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | Yes | Offset of the arrow relative to the context menu. The offset settings take effect only when the value is valid, can be converted to a number greater than 0, and does not cause the arrow to extend beyond the safe area of the context menu. Default value: **0** Unit: vp **NOTE** The safe distance of the arrow from the four sides of the menu is the sum of the menu's corner radius and half the width of the arrow. The value of **placement** determines whether the offset is horizontal or vertical. When the arrow is in the horizontal direction of the menu, the offset is the distance from the arrow to the leftmost arrow's safe distance. When the arrow is in the vertical direction of the menu, the offset is the distance from the arrow to the topmost arrow's safe distance. The default position where the arrow is displayed varies with the value of **placement**: Table 2 describes the relationship between the final position of the arrow and the value of **placement** in cases where the menu does not trigger repositioning. This API is supported in **bindContextMenu** since API version 10 and **bindMenu** since API version 12. **Atomic service API**: This API can be used in atomic services since API version 11. |
| preview11+ | [MenuPreviewMode](#menupreviewmode11) \| [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) | No | Yes | Preview displayed when the context menu is triggered by a long-press or by calling [bindContextMenu12+](#bindcontextmenu12). It can be a screenshot of the target component or custom content. Default value: **MenuPreviewMode.NONE**, indicating no preview. **NOTE** - This parameter has no effect when **responseType** is set to **ResponseType.RightClick**. - If **preview** is set to **MenuPreviewMode.NONE** or is not set, the **enableArrow** parameter is effective. - If **preview** is set to **MenuPreviewMode.IMAGE** or **CustomBuilder**, no arrow will be displayed even when **enableArrow** is **true**. **Atomic service API**: This API can be used in atomic services since API version 12. |
| previewAnimationOptions11+ | [ContextMenuAnimationOptions](#contextmenuanimationoptions11) | No | Yes | Display effect of the long-press preview. Default value: **{ scale: [0.95, 1.1], transition: undefined, hoverScale: undefined }** **NOTE** If the value is less than or equal to **0**, this parameter does not take effect. **Atomic service API**: This API can be used in atomic services since API version 12. |
| previewBorderRadius19+ | [BorderRadiusType](#borderradiustype19) | No | Yes | Border corner radius for the preview image. Default value: **16vp** **NOTE** If the sum of the two corner radii in the horizontal direction exceeds the width of the preview image, or the sum of the two corner radii in the vertical direction exceeds the height of the preview image, the maximum allowable radius should be used. A larger corner radius results in a faster animation change for the corners. **Atomic service API**: This API can be used in atomic services since API version 19. |
| layoutRegionMargin13+ | [Margin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#margin) | No | Yes | Minimum margin between the preview and menu layout for top, bottom, left, and right edges. **NOTE** Only vp, px, fp, lpx, and percentage units are supported. Any abnormal or negative values will be treated as the default values. If **preview** is set to **CustomBuilder**, setting **margin.left** or **margin.right** will remove the maximum grid width restriction for the preview. Be cautious not to set excessively large margins that are too large, which could reduce the layout area and affect the proper layout of the preview and menu. If the sum of horizontal margins exceeds the maximum layout width, **margin.left** and **margin.right** will be ignored and default values will be applied. If the sum of vertical margins exceeds the maximum layout width, **margin.top** and **margin.bottom** will be ignored and default values will be applied. The default margin values are 16 vp for the left and right, 16 vp for top, and 4 vp for bottom. **Atomic service API**: This API can be used in atomic services since API version 13. |
| previewScaleMode20+ | [PreviewScaleMode](#previewscalemode20) | No | Yes | Preview image scaling mode. Default value: **PreviewScaleMode.AUTO** **NOTE** This parameter applies to the scenarios where the layout space is insufficient. If this parameter is not set or is set to **undefined**, the value **PreviewScaleMode.AUTO** will be used. When this parameter is set to **PreviewScaleMode.CONSTANT**, if the preview image is too large and the remaining space is insufficient for placing the menu, the menu is displayed under the preview image. The maximum width and height of the preview image do not exceed the maximum available layout area of the preview image (the window size minus the safe margins on all sides). **Atomic service API**: This API can be used in atomic services since API version 20. |
| availableLayoutArea20+ | [AvailableLayoutArea](#availablelayoutarea20) | No | Yes | Available layout area of the preview image. The percentage of the preview image is calculated based on this setting. The preview image may be compressed or cropped due to the safe area restriction. **NOTE** If this parameter is not set or is set to **undefined**, the percentage is calculated based on the window size. If this parameter is set to **AvailableLayoutArea.SAFE_AREA**, the available layout area of the preview image is the window size minus the safe margins on all sides. **Atomic service API**: This API can be used in atomic services since API version 20. |
| onAppear | () => void | No | Yes | Callback invoked after the menu appears. **Atomic service API**: This API can be used in atomic services since API version 11. |
| onDisappear | () => void | No | Yes | Callback invoked after the menu disappears. **Atomic service API**: This API can be used in atomic services since API version 11. |
| aboutToAppear11+ | () => void | No | Yes | Callback triggered when the menu is about to appear. **Atomic service API**: This API can be used in atomic services since API version 12. |
| aboutToDisappear11+ | () => void | No | Yes | Callback triggered when the menu is about to disappear. **Atomic service API**: This API can be used in atomic services since API version 12. |
| backgroundColor11+ | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Background color of the menu. Default value: **Color.Transparent** **Atomic service API**: This API can be used in atomic services since API version 12. |
| backgroundBlurStyle11+ | [BlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#blurstyle9) | No | Yes | Background blur style of the menu. Default value: **BlurStyle.COMPONENT_ULTRA_THICK** **Atomic service API**: This API can be used in atomic services since API version 12. |
| transition12+ | [TransitionEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-transition-animation-component#transitioneffect10) | No | Yes | Transition effect for the entrance and exit of the menu. **NOTE** During the exit animation of the menu, if there is a switch between landscape and portrait modes, the menu will make way. Level-2 menus do not inherit custom animations. The level-2 menu can be clicked during the pop-up process, but not during the execution of the exit animation. For details, see [TransitionEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-transition-animation-component#transitioneffect10). The menu animation uses a spring curve. Due to the rebound and oscillation of the spring curve during the exit of the animation, there is a prolonged tail effect, which prevents the menu from responding to other events after it disappears. When the custom **transition** animation is set, the default display and exit animations of the menu do not take effect. **Atomic service API**: This API can be used in atomic services since API version 12. |
| borderRadius12+ | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) \| [BorderRadiuses](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#borderradiuses9) \| [LocalizedBorderRadiuses](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#localizedborderradiuses12) | No | Yes | Border radius of the menu. Default value: 8 vp on PCs and 2-in-1 devices, and 20 vp on other devices. **NOTE** The value can be in percentage. If the sum of the two maximum corner radii in the horizontal direction exceeds the menu's width, or if the sum of the two maximum corner radii in the vertical direction exceeds the menu's height, the default corner radius of the menu will be used. When the Length type is used: Invalid input values will trigger a fallback to the default corner radius. When the BorderRadiuses or LocalizedBorderRadiuses type is used: Invalid input values will result in the menu having no rounded corners by default. **Atomic service API**: This API can be used in atomic services since API version 12. |
| backgroundBlurStyleOptions18+ | [BackgroundBlurStyleOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundblurstyleoptions10) | No | Yes | Background blur style. **Atomic service API**: This API can be used in atomic services since API version 18. |
| backgroundEffect18+ | [BackgroundEffectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundeffectoptions11) | No | Yes | Background effect. **Atomic service API**: This API can be used in atomic services since API version 18. |
| hapticFeedbackMode18+ | [HapticFeedbackMode](#hapticfeedbackmode18) | No | Yes | Haptic feedback mode when the menu is displayed. Default value: **HapticFeedbackMode.DISABLED**, indicating no vibration when the menu is displayed. **NOTE** The haptic feedback mode is only configurable for level-1 menus. This parameter takes effect only when the user enables the haptic feedback function and the **ohos.permission.VIBRATE** permission is added to the **requestPermissions** field in the [module.json5](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) file. The configuration is as follows: ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/c9QGroALSsmTa7AzIDrJbw/en-us_image_0000002828670827.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=846174C8285C271E6D1F1AB35B4C023E226165386E2EDEFD30B7727D1EB332C7) **Atomic service API**: This API can be used in atomic services since API version 18. |
| outlineWidth20+ | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) \| [EdgeOutlineWidths](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#edgeoutlinewidths11) | No | Yes | Outline width of the menu border. Default value: **0vp** **NOTE** Percentage values are not supported. **outlineWidth** is mandatory for customizing an outline effect. **Atomic service API**: This API can be used in atomic services since API version 20. |
| outlineColor20+ | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) \| [EdgeColors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#edgecolors9) | No | Yes | Outline color of the menu border. **NOTE** Default value: **'#19ffffff'** **Atomic service API**: This API can be used in atomic services since API version 20. |
| mask20+ | boolean \| [MenuMaskType](#menumasktype20) | No | Yes | Sets whether a menu has a mask and the mask style. **true**: yes; **false**: no; **MenuMaskType**: custom mask style Default value: If a preview image is displayed for a menu, a mask is displayed by default. Otherwise, no mask is displayed. **NOTE** This API takes effect only when **$r('sys.string.ohos_id_menu_has_filter') **is set to **true**. If it is set to **false**, this API does not take effect. **Atomic service API**: This API can be used in atomic services since API version 20. |
| modalMode20+ | [ModalMode](#modalmode20) | No | Yes | Modal mode of a menu. **NOTE** Default value: **ModalMode.AUTO** **Atomic service API**: This API can be used in atomic services since API version 20. |
| anchorPosition20+ | [Position](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#position) | No | Yes | Display position of the menu relative to the upper left corner of the bound component by setting the horizontal and vertical offsets. Unlike using the **offset** API alone, this allows the menu to overlay the bound component. Default value: **{ x: undefined, y: undefined }**, in vp. Percentages are not supported. **NOTE** 1. Offsets do not apply during menu preview state. 2. The preset value of **placement** does not take effect. 3. The **offset** parameter is added to determine the exact display position of the menu. 4. When both horizontal and vertical offsets are set to negative values, the menu is reset to **Placement.BottomLeft** for display. 5. If the horizontal or vertical offset is **undefined** or **null**, the effect is the same as that of not setting **anchorPosition**. In this case, the preset value of **placement** can take effect. **Atomic service API**: This API can be used in atomic services since API version 20. |
| onWillAppear20+ | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> | No | Yes | Callback triggered when the menu is about to appear. **NOTE** 1. The normal sequence is **aboutToAppear** > **onWillAppear** > **onAppear** > **onDidAppear** > **aboutToDisappear** > **onWillDisappear** > **onDisappear** > **onDidDisappear**. 2. **aboutToAppear** is invoked during initialization; **onWillAppear** is invoked before the animation starts but after **aboutToAppear**. **Atomic service API**: This API can be used in atomic services since API version 20. |
| onDidAppear20+ | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> | No | Yes | Callback invoked after the menu appears. **NOTE** 1. The normal sequence is **aboutToAppear** > **onWillAppear** > **onAppear** > **onDidAppear** > **aboutToDisappear** > **onWillDisappear** > **onDisappear** > **onDidDisappear**. 2. If rapid clicks are triggered to display and then dismiss the menu, there may be cases where **onWillDisappear** is invoked before **onDidAppear**. 3. If the menu is closed before the menu entrance animation is complete, this callback is not triggered. 4. **onAppear** and **onDidAppear** are invoked at the same time. **onDidAppear** takes effect after **onAppear**. **Atomic service API**: This API can be used in atomic services since API version 20. |
| onWillDisappear20+ | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> | No | Yes | Callback triggered when the menu is about to disappear. **NOTE** 1. The normal sequence is **aboutToAppear** > **onWillAppear** > **onAppear** > **onDidAppear** > **aboutToDisappear** > **onWillDisappear** > **onDisappear** > **onDidDisappear**. 2. If rapid clicks are triggered to display and then dismiss the menu, there may be cases where **onWillDisappear** is invoked before **onDidAppear**. 3. **aboutToDisappear** and **onWillDisappear** are invoked at the same time, but **onWillDisappear** takes effect after **aboutToDisappear**. **Atomic service API**: This API can be used in atomic services since API version 20. |
| onDidDisappear20+ | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#callback12)<void> | No | Yes | Callback invoked after the menu disappears. **NOTE** 1. The normal sequence is **aboutToAppear** > **onWillAppear** > **onAppear** > **onDidAppear** > **aboutToDisappear** > **onWillDisappear** > **onDisappear** > **onDidDisappear**. 2. **onDisappear** and **onDidDisappear** are triggered at the same time, but **onDidDisappear** takes effect after **onDisappear**. **Atomic service API**: This API can be used in atomic services since API version 20. |
| keyboardAvoidMode23+ | [MenuKeyboardAvoidMode](#menukeyboardavoidmode23) | No | Yes | Whether the menu avoids the soft keyboard. **NOTE** If this parameter is not set or is set to **undefined**, the value **MenuKeyboardAvoidMode.NONE** will be used. **Atomic service API**: This API can be used in atomic services since API version 23. **Model restriction**: This API can be used only in the stage model. |
| minKeyboardAvoidDistance23+ | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | Minimum distance for the menu to avoid the soft keyboard. **NOTE** If this parameter is not set, or set to a negative value or **undefined**, the value will be treated as 8 vp. This API is valid only when **keyboardAvoidMode** is set to avoid the soft keyboard. **Atomic service API**: This API can be used in atomic services since API version 23. **Model restriction**: This API can be used only in the stage model. |
| scrollBar | [BarState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#barstate) | No | Yes | Scrollbar status of the menu. Default value: **BarState.Auto** If this parameter is not set or is set to **undefined**, the value is processed as **BarState.Auto**. **Since:** 26.0.0 **Atomic service API**: This API can be used in atomic services since API version 26.0.0. **Model restriction**: This API can be used only in the stage model. |
| maxHeight | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | Maximum height of the menu. **Note**: The default maximum height is 80% of the available height. If this parameter is set to **0** or a negative number, or is set to **undefined**, the default maximum height is used. The maximum height of the menu cannot exceed 100% of the available height. This capability is not supported in the preview image scenario. The menu is displayed with the default maximum height. If the total height of all menu options is less than the specified height, the menu is displayed with the actual height. **Since:** 26.0.0 **Atomic service API**: This API can be used in atomic services since API version 26.0.0. **Model restriction**: This API can be used only in the stage model. |
| colorMode | [AnchoredColorMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-popup#anchoredcolormode) | No | Yes | Dark/light color mode of the menu. By default, the dark/light color mode of the bound component is used. Default value: **AnchoredColorMode.FOLLOW_TARGET** **NOTE** 1. This parameter takes effect only when the bound component uses the [WithTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-with-theme#apis) tag. 2. This attribute affects only the default style of the component and the attributes related to the dark/light color resource set by the developer. 3. If this parameter is set to **AnchoredColorMode.FOLLOW_SYSTEM**, the blurred material can follow the dark/light color mode, and the text color and attributes that involve dark/light color resources still follow the dark/light color configuration of the bound component. **Since:** 26.0.0 **Atomic service API**: This API can be used in atomic services since API version 26.0.0. **Model restriction**: This API can be used only in the stage model. |
| targetSpace | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | Spacing between the menu and the target component. **NOTE** - When both **targetSpace** and **offset** are used, they take effect together. You are advised to use the **targetSpace** attribute to set the spacing between the menu and the target, and use the **offset** attribute to set the offset of the menu pop-up position. - The level-2 menu will avoid the **targetSpace** range. - If this attribute is set to a negative value or **undefined**, the spacing between the menu and the target component is 8 vp by default, and the submenu does not avoid the **targetSpace** range. - The **targetSpace** attribute takes effect directly when there is a default placement. If there is no default placement, the targetSpace attribute takes effect only when used together with the placement attribute. - The priority of **anchorPosition** is higher than that of **targetSpace**. - This attribute cannot be set in percentage. **Since:** 26.0.0 **Atomic service API**: This API can be used in atomic services since API version 26.0.0. **Model restriction**: This API can be used only in the stage model. |
| systemMaterial | [SystemUiMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemuimaterial) | No | Yes | System material of the menu. Different system materials correspond to different attribute effects. This API affects the background color [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor), border color [borderColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#bordercolor), border width [borderWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#borderwidth), and shadow [shadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow). When the system material is set, the preceding APIs do not take effect. If the material is set to an invalid value or **undefined**, no system material is set. Default value: **undefined** **Since:** 26.0.0 **Atomic service API**: This API can be used in atomic services since API version 26.0.0. **Model restriction**: This API can be used only in the stage model. |
| gridStyle | [MenuGridStyleOptions](#menugridstyleoptions) | No | Yes | Grid style of the menu. Only the fixed style menu takes effect. For example, [MenuElement](#menuelement) is used in [bindMenu](#bindmenu), [bindContextMenu](#bindcontextmenu8), [bindContextMenuByResponseType](#bindcontextmenubyresponsetype), [bindContextMenuByIsShow](#bindcontextmenubyisshow) or [bindContextMenuWithResponse](#bindcontextmenuwithresponse), or MenuItemOptions is used in [MenuItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitem). **Since:** 26.0.0 **Atomic service API**: This API can be used in atomic services since API version 26.0.0. **Model restriction**: This API can be used only in the stage model. |

**Table 1: Menu offset when both offset and placement are set**

| Value of placement | Menu Offset |
| --- | --- |
| Placement.TopLeft, Placement.Top, or Placement.TopRight | If the value of **x** is a positive number for **offset**, the menu shifts to the right relative to the component. If the value of **y** is a positive number, the menu shifts upward relative to the component. |
| Placement.BottomLeft, Placement.Bottom, or Placement.BottomRight | If the value of **x** is a positive number for **offset**, the menu shifts to the left relative to the component. If the value of **y** is a positive number, the menu shifts downward relative to the component. |
| Placement.RightTop, Placement.Right, or Placement.RightBottom | If the value of **x** is a positive number for **offset**, the menu shifts to the right relative to the component. If the value of **y** is a positive number, the menu shifts downward relative to the component. |

**Table 2: Default position of the menu arrow when both arrowOffset and placement are set**

| Value of placement | Menu Arrow Position |
| --- | --- |
| Placement.Top or Placement.Bottom | The arrow is displayed horizontally and centered by default, with a distance from the left edge of the menu equal to the arrow's safe distance. |
| Placement.Left or Placement.Right | The arrow is displayed vertically and centered by default, with a distance from the top edge of the menu equal to the arrow's safe distance. |
| Placement.TopLeft or Placement.BottomLeft | The arrow is displayed horizontally by default, with a distance from the left edge of the menu equal to the arrow's safe distance. |
| Placement.TopRight or Placement.BottomRight | The arrow is displayed horizontally by default, with a distance from the right edge of the menu equal to the arrow's safe distance. |
| Placement.LeftTop or Placement.RightTop | The arrow is displayed vertically by default, with a distance from the top edge of the menu equal to the arrow's safe distance. |
| Placement.LeftBottom or Placement.RightBottom | The arrow is displayed vertically by default, with a distance from the bottom edge of the menu equal to the arrow's safe distance. |

**Table 3 Default menu position when enableArrow is set to true and placement is not set or set to an invalid value**

| API | Default Menu Position |
| --- | --- |
| [bindMenu](#bindmenu) | Placement.BottomLeft |
| [bindMenu11+](#bindmenu11) | Placement.BottomLeft |
| [bindContextMenu8+](#bindcontextmenu8) | Placement.Top |
| [bindContextMenu12+](#bindcontextmenu12) | Placement.BottomLeft |
| [bindContextMenuWithResponse23+](#bindcontextmenuwithresponse23) | Placement.Top |

#### MenuPreviewMode11+

Defines the preview style of a menu.

**Atomic service API**: This API can be used in atomic services since API version 12.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| NONE | 0 | No preview is displayed. |
| IMAGE | 1 | The preview is a screenshot of the component on which a long-press triggers the context menu. |

#### ContextMenuAnimationOptions11+

Defines the style for displaying a long-press preview.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| scale | [AnimationRange](#animationrange11)<number> | No | Yes | Relative scale ratio at the start and end of the animation compared to the original preview image. Default value: **[0.95, 1.1]** **NOTE** The scale ratio must be set based on the specific use case. It is recommended that it be less than the width of the preview image or the maximum constraint of the layout. **Atomic service API**: This API can be used in atomic services since API version 12. |
| transition12+ | [TransitionEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-transition-animation-component#transitioneffect10) | No | Yes | Transition effect for the entrance and exit of the menu. **NOTE** If the screen orientation is switched during the exit animation of a menu, the menu will avoid obstacles. Level-2 menus do not inherit custom animations. The level-2 menu can be clicked during the display process, but not during the execution of the exit animation. For details, see [TransitionEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-transition-animation-component#transitioneffect10). When the **transition** is set, **hoverScale** and **hoverScaleInterruption** do not take effect. **Atomic service API**: This API can be used in atomic services since API version 12. |
| hoverScale12+ | [AnimationRange](#animationrange11)<number> | No | Yes | In the custom preview (**preview** is of the CustomBuilder type) and menu displayed in long-press (**responseType** is set to **LongPress**) scenarios, **hoverScale** is used to set two parameters for the screenshot floating animation of the bound component: the start and end scale ratios relative to the original preview image. After **hoverScale** is set, the floating animation and preview image are switched with a transition effect. **NOTE** If the value is less than or equal to **0**, this parameter does not take effect. This API does not take effect in [bindContextMenu12+](#bindcontextmenu12) scenarios. This API does not take effect when **transition** is set. If this API and the **scale** API are used at the same time, the start value of the **scale** API does not take effect. To ensure the optimal experience, it is not recommended that the final preview image size be smaller than the size of the original component snapshot. The width and height of the preview animation are affected by the component snapshot and the custom preview size. Verify the display effect based on the actual use case. **Atomic service API**: This API can be used in atomic services since API version 12. |
| hoverScaleInterruption20+ | boolean | No | Yes | Whether lifting the finger before triggering the drag effect allows preview menu pop-up cancellation in scenarios where **preview** is of the CustomBuilder type (custom preview image), **responseType** is set to **LongPress** (display is triggered by a long-press action), and **hoverScaleInterruption** is set to **true**. The options are **true** (yes) and **false** (no). Default value: **false** **NOTE** If the **hoverScale** API is not set or the **transition** API is set, this parameter does not take effect. If the finger is lifted before the long-press duration is sufficient to trigger the drag effect, the **hoverScale** effect of the preview menu will revert, the preview menu will not pop up, and gesture events such as click bound to the original component can still be triggered. If the finger is lifted after the long-press duration is sufficient to trigger the drag effect, the preview menu will pop up properly, and gesture events such as click bound to the original component will no longer be triggered. **Atomic service API**: This API can be used in atomic services since API version 20. |

#### AnimationRange11+

type AnimationRange<T>=[from: T, to: T]

Sets the relative scale ratio at the start and end of the animation compared to the original preview image.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Atomic service API**: This API can be used in atomic services since API version 12.

| Type | Description |
| --- | --- |
| [from: T, to: T] | **from** indicates the scale ratio at the beginning of the animation, and **to** indicates the scale ratio at the end of the animation. |

#### HapticFeedbackMode18+

Enumerates the haptic feedback modes used when the menu is displayed.

**Atomic service API**: This API can be used in atomic services since API version 18.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| DISABLED | 0 | The menu is displayed without haptic feedback. |
| ENABLED | 1 | The menu is displayed with haptic feedback. |
| AUTO | 2 | Whether to enable haptic feedback is subject to system settings. It is enabled when the menu has a mask. |

#### BorderRadiusType19+

type BorderRadiusType = [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | [BorderRadiuses](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#borderradiuses9) | [LocalizedBorderRadiuses](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#localizedborderradiuses12)

Enumerates the border corner radius types.

**Atomic service API**: This API can be used in atomic services since API version 19.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Type | Description |
| --- | --- |
| [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | Size unit. |
| [BorderRadiuses](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#borderradiuses9) | Corner radius of a component's border. |
| [LocalizedBorderRadiuses](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#localizedborderradiuses12) | Localized corner radius of a component's border. |

#### MenuMaskType20+

Sets the mask type.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| color | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Mask color. Default value: **$r('sys.color.ohos_id_color_mask_thin')** |
| backgroundBlurStyle | [BlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#blurstyle9) | No | Yes | Blur material of the mask. Default value: **BlurStyle.BACKGROUND_THIN** |

#### ModalMode20+

Enumerates modal modes of the sub-window menu.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| AUTO | 0 | Automatic mode, which is the default behavior of the menu component on the current device. In the current version, the effect on all devices is the same as that of **ModalMode.NONE**. |
| NONE | 1 | Events can be passed through areas other than the menu itself, allowing underlying controls to respond to events. |
| TARGET_WINDOW | 2 | Events cannot be passed through the application window where the menu is located and the menu area, but can be passed through other areas. |

#### PreviewScaleMode20+

Enumerates the scale modes of the preview image.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| AUTO | 0 | The preview image automatically adjusts its width, height, and scale based on [Placement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#placement8). |
| CONSTANT | 1 | The preview image retains its original size. However, the preview image may still be compressed or cropped due to the safe area constraints. |
| MAINTAIN | 2 | The preview image maintains its aspect ratio when scaled. |

#### AvailableLayoutArea20+

Enumerates the reference sizes of the available layout area when the preview image width and height are set to percentages.

**Atomic service API**: This API can be used in atomic services since API version 20.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| SAFE_AREA | 0 | The reference size of the available layout area is the window size minus the safe margins on all sides. |

#### MenuKeyboardAvoidMode23+

Enumerates the modes in which the menu avoids the soft keyboard.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Model restriction**: This API can be used only in the stage model.

| Name | Value | Description |
| --- | --- | --- |
| NONE | 0 | The menu does not avoid the soft keyboard. |
| TRANSLATE_AND_RESIZE | 1 | The menu avoids the soft keyboard. If the space is insufficient, the menu will be translated or resized to avoid the soft keyboard. |

#### MenuGridPosition

Enumerates the positions of a column menu in the menu.

**Since:** 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Model restriction**: This API can be used only in the stage model.

| Name | Value | Description |
| --- | --- | --- |
| TOP | 0 | The grid is on the top. |
| BOTTOM | 1 | The grid is at the bottom. |

#### MenuGridStyleOptions

Defines the menu grid style options.

**Since:** 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Model restriction**: This API can be used only in the stage model.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| count | number | No | Yes | Number of elements in a grid. Default value: **3** Range: When the grid style is top image and bottom text, the number of elements ranges from 0 to 6. When the grid style is icon-only, the number of elements ranges from 0 to 4. If this parameter is not set or an invalid value is passed, the default value will be used. |
| horizontalSize | number | No | Yes | Horizontal dimensions of elements in a grid, indicating the number of elements that can be displayed in each row of the grid. Default value: **3** **NOTE** When the grid style is top image and bottom text, the horizontal dimensions range from 1 to 3, that is, the number of grid rows ranges from 1 to 2. For a grid style that contains only icons, the horizontal dimensions range from 1 to 4, meaning that the number of rows in the grid is 1. If this parameter is not set or an invalid value is passed, the default value will be used. |
| position | [MenuGridPosition](#menugridposition) | No | Yes | Position of the grid in the menu. Default value: **MenuGridPosition.TOP** |

#### Examples

#### Example 1: Displaying a Basic Menu

This example demonstrates how to display a basic menu by configuring [MenuElement](#menuelement) for **bindMenu**.

```
@Entry
@Component
struct MenuExample {
  build() {
    Column() {
      Text('click for Menu')
        .bindMenu([
          {
            value: 'Menu1',
            action: () => {
              console.info('handle Menu1 select');
            }
          },
          {
            value: 'Menu2',
            action: () => {
              console.info('handle Menu2 select');
            }
          },
        ])
    }
    .width('100%')
    .margin({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/eb/v3/V6rnqSyxScCIWqhUzIaH6Q/en-us_image_0000002800270944.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=B20F8565B038E442B4A788CA08B845881F87578C2A490CC0D6F4A6200F1DD991)

#### Example 2: Displaying a Custom Menu

This example shows how to use **bindMenu** with a custom builder to create a custom menu. In addition, starting from API version 18, the **hapticFeedbackMode** property in [ContextMenuOptions](#contextmenuoptions10) can be configured to implement the haptic feedback effect when the menu is displayed.

```
@Entry
@Component
struct MenuExample {
  @State listData: number[] = [0, 0, 0];

  @Builder MenuBuilder() {
    Flex({ direction: FlexDirection.Column, justifyContent: FlexAlign.Center, alignItems: ItemAlign.Center }) {
      ForEach(this.listData, (item:number, index) => {
        Column() {
          Row() {
            // Replace $r('app.media.icon') with the image resource file you use.
            Image($r("app.media.icon")).width(20).height(20).margin({ right: 5 })
            Text(`Menu${index as number + 1}`).fontSize(20)
          }
          .width('100%')
          .height(30)
          .justifyContent(FlexAlign.Center)
          .align(Alignment.Center)
          .onClick(() => {
            console.info(`Menu${index as number + 1} Clicked!`);
          })

          if (index != this.listData.length - 1) {
            Divider().height(10).width('80%').color('#ccc')
          }
        }.padding(5).height(40)
      })
    }.width(100)
  }

  build() {
    Column() {
      Text('click for menu')
        .fontSize(20)
        .margin({ top: 20 })
        .bindMenu(this.MenuBuilder, { hapticFeedbackMode: HapticFeedbackMode.ENABLED })
    }
    .height('100%')
    .width('100%')
    .backgroundColor('#f0f0f0')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/MPuJPEc2ReCfp1cq_G5FJQ/en-us_image_0000002800111006.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=A50FF764E185A38FDDD2DFCF1F5AB216CF7E6EBBCE4B27B09D6EADFFBEDA762F)

#### Example 3: Displaying a Menu on Long Press

This example demonstrates how to display a menu by setting [responseType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#responsetype8).LongPress for **bindContextMenu**.

```
@Entry
@Component
struct ContextMenuExample {
  @Builder MenuBuilder() {
    Flex({ direction: FlexDirection.Column, justifyContent: FlexAlign.Center, alignItems: ItemAlign.Center }) {
      Text('Test menu item 1')
        .fontSize(20)
        .width(100)
        .height(50)
        .textAlign(TextAlign.Center)
      Divider().height(10)
      Text('Test menu item 2')
        .fontSize(20)
        .width(100)
        .height(50)
        .textAlign(TextAlign.Center)
    }.width(100)
  }

  build() {
    Column() {
      Text('LongPress for menu')
    }
    .width('100%')
    .margin({ top: 5 })
    .bindContextMenu(this.MenuBuilder, ResponseType.LongPress)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/5LpTURacS1y37OHOtaeJIg/en-us_image_0000002828550897.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE0B3A376440FFF32C5CF3C48138EE335BDE447DF03BB0438594B474F8A23E8A)

#### Example 4: Displaying a Menu with an Arrow on Right-Clicking

This example demonstrates how to display a menu with an arrow by setting the **enableArrow** property in [responseType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#responsetype8).RightClick and [ContextMenuOptions](#contextmenuoptions10) for **bindContextMenu**. In addition, starting from API version 18, the **hapticFeedbackMode** property in [ContextMenuOptions](#contextmenuoptions10) can be configured to implement the haptic feedback effect when the menu is displayed.

```
@Entry
@Component
struct DirectiveMenuExample {
  @Builder MenuBuilder() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Text('Options')
      Divider().strokeWidth(2).margin(5).color('#F0F0F0')
      Text('Hide')
      Divider().strokeWidth(2).margin(5).color('#F0F0F0')
      Text('Exit')
    }
    .width(200)
  }

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
      Column() {
        Text("DirectiveMenuExample")
          .fontSize(20)
          .width('100%')
          .height("25%")
          .backgroundColor('#F0F0F0')
          .textAlign(TextAlign.Center)
          .bindContextMenu(this.MenuBuilder, ResponseType.RightClick, {
            enableArrow: true,
            placement: Placement.Bottom,
            hapticFeedbackMode: HapticFeedbackMode.ENABLED
          })
      }
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/FHfrILY7SaWKu0OLr2-DqQ/en-us_image_0000002828670829.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E5DBA9A39E4FA66D38BF6E56A2BF937251A2FB2C78A9903C534E37E2CEB57E1)

#### Example 5: Displaying a Menu with a Screenshot Preview on Long Press

This example demonstrates how to display a menu with a screenshot preview by setting [MenuPreviewMode](#menupreviewmode11) of the **preview** property in [responseType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#responsetype8).LongPress and [ContextMenuOptions](#contextmenuoptions10) for **bindContextMenu**.

```
@Entry
@Component
struct Index {
  // Replace $r('app.media.icon') with the image resource file you use.
  private iconStr: ResourceStr = $r("app.media.icon");

  @Builder
  MyMenu() {
    Menu() {
      MenuItem({ startIcon: this.iconStr, content: "Menu option" })
      MenuItem({ startIcon: this.iconStr, content: "Menu option" })
      MenuItem({ startIcon: this.iconStr, content: "Menu option" })
    }
  }

  build() {
    Column({ space: 50 }) {
      Column() {
        Column() {
          Text('preview-image')
            .width(200)
            .height(100)
            .textAlign(TextAlign.Center)
            .margin(100)
            .fontSize(30)
            .bindContextMenu(this.MyMenu, ResponseType.LongPress,
              { preview: MenuPreviewMode.IMAGE,
                previewAnimationOptions: {scale: [0.8, 1.0]},
              })
            .backgroundColor("#ff3df2f5")
        }
      }.width('100%')
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/rA8QD3dvSO2UTogl-sV0XA/en-us_image_0000002800270946.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=073D47889FBD8595DD6DDB039D342BF190E13CDAFB30656799F37A7FB2733778)

#### Example 6: Displaying a Menu with a Custom Preview on Long Press

This example demonstrates how to display a menu with a custom preview by setting [CustomBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#custombuilder8) of the **preview** property in [responseType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#responsetype8).LongPress and [ContextMenuOptions](#contextmenuoptions10) for **bindContextMenu**.

```
@Entry
@Component
struct Index {
  // Replace $r('app.media.icon') with the image resource file you use.
  private iconStr: ResourceStr = $r("app.media.icon");

  @Builder
  MyMenu() {
    Menu() {
      MenuItem({ startIcon: this.iconStr, content: "Menu option" })
      MenuItem({ startIcon: this.iconStr, content: "Menu option" })
      MenuItem({ startIcon: this.iconStr, content: "Menu option" })
    }
  }

  @Builder
  MyPreview() {
    Column() {
      Image($r('app.media.icon'))
        .width(200)
        .height(200)
    }
  }

  build() {
    Column({ space: 50 }) {
      Column() {
        Column() {
          Text('preview-builder')
            .width(200)
            .height(100)
            .textAlign(TextAlign.Center)
            .margin(100)
            .fontSize(30)
            .bindContextMenu(this.MyMenu, ResponseType.LongPress,
              {
                preview: this.MyPreview
              })
        }
      }.width('100%')
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/jQuYjDl8TdC3j7T0MJ-kaQ/en-us_image_0000002800111008.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=472DE9248ECD6F2A933F87E097A300DCD948BA56A641A5FF810E37D8F984104F)

#### Example 7: Using a State Variable for Menu Visibility

This example demonstrates how to use [bindContextMenu](#bindcontextmenu12) with **isShown** to control the visibility of the menu.

```
@Entry
@Component
struct Index {
  // Replace $r('app.media.icon') with the image resource file you use.
  private iconStr: ResourceStr = $r("app.media.icon");
  @State isShown: boolean = false;

  @Builder
  MyMenu() {
    Menu() {
      MenuItem({ startIcon: this.iconStr, content: "Menu option" })
      MenuItem({ startIcon: this.iconStr, content: "Menu option" })
      MenuItem({ startIcon: this.iconStr, content: "Menu option" })
    }
  }

  @Builder
  MyPreview() {
    Column() {
      Image($r('app.media.icon'))
        .width(200)
        .height(200)
    }
  }

  build() {
    Column({ space: 50 }) {
      Column() {
        Column() {
          Text('preview-builder')
            .width(200)
            .height(100)
            .textAlign(TextAlign.Center)
            .margin(100)
            .fontSize(30)
            .bindContextMenu(this.isShown, this.MyMenu,
              {
                preview: this.MyPreview,
                aboutToDisappear: ()=>{
                  this.isShown = false;
                }
              })
          Button('click')
            .onClick(()=>{
              this.isShown = true;
            })
        }
      }.width('100%')
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/FztkMaAyTs2msTi1fFzYWg/en-us_image_0000002800111008.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=100CC3736ABDD36B7EB7016303B308957120A4E26576B6AD27B416AA38FF33C0)

#### Example 8: Using Custom Menu and Preview Animations

This example demonstrates how implement custom entrance and exit animations for the menu and preview by setting the **transition** property in [ContextMenuOptions](#contextmenuoptions10) of **bindContextMenu**.

```
@Entry
@Component
struct MenuExample {
  @Builder
  MenuBuilder() {
    Flex({ direction: FlexDirection.Column, justifyContent: FlexAlign.Center, alignItems: ItemAlign.Center }) {
      Text('Menu item 1')
        .fontSize(12)
        .width(200)
        .height(30)
        .textAlign(TextAlign.Center)
      Divider().height(10)
      Text('Menu item 2')
        .fontSize(12)
        .width(100)
        .height(30)
        .textAlign(TextAlign.Center)
    }.width(100)
  }

  @Builder
  MyPreview() {
    Column() {
      // Replace $r('app.media.startIcon') with the image resource file you use.
      Image($r('app.media.startIcon'))
        .width(50)
        .height(50)
    }
  }

  build() {
    Column() {
      Button('LongPress bindContextMenu')
        .margin({ top: 15 })
        .bindContextMenu(
          this.MenuBuilder,
          ResponseType.LongPress, {
          transition: TransitionEffect.OPACITY.animation({ duration: 4000, curve: Curve.Ease }).combine(
            TransitionEffect.rotate({ z: 1, angle: 180 })),
          preview: this.MyPreview,
          previewAnimationOptions: {
            scale: [0.8, 1.0],
            transition: TransitionEffect.OPACITY.animation({ duration: 4000, curve: Curve.Ease }).combine(
              TransitionEffect.rotate({ z: 1, angle: 180 }))
          }
        })
    }
    .width('100%')
    .margin({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/6YtFf1hbS6O_cCs7YU4XVQ/en-us_image_0000002828550899.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C1AF8B84F2EB01FBA48A3F0253AFD58ACCF2CE0B7B30A9B0A943C1A89D64C0C)

#### Example 9: Setting the Symbol Icon

This example shows how to display a menu with symbol icons by setting **symbolIcon** in [MenuElement](#menuelement) of **bindMenu**.

```
import { SymbolGlyphModifier } from '@kit.ArkUI';
@Entry
@Component
struct MenuExample {
  @State symbolIconModifier1: SymbolGlyphModifier = new SymbolGlyphModifier($r('sys.symbol.ohos_photo')).fontSize('24vp');
  @State symbolIconModifier2: SymbolGlyphModifier = new SymbolGlyphModifier($r('sys.symbol.ohos_photo')).fontSize('24vp');
  build() {
    Column() {
      Text('click for Menu')
    }
    .width('100%')
    .margin({ top: 5 })
    .bindMenu([
      {
        value: 'Menu1',
        symbolIcon:this.symbolIconModifier1,
        action: () => {
          console.info('handle Menu1 select');
        }
      },
      {
        value: 'Menu2',
        symbolIcon:this.symbolIconModifier2,
        action: () => {
          console.info('handle Menu2 select');
        }
      },
    ])
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/QVOr1wDBSmeYc_pMZMz4Gg/en-us_image_0000002828670831.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=4EC98C71B04CF1618C6469101683CE35AF1C7A8C3C49A892E396C248DC469F66)

#### Example 10: Using Shared Element Transition

This example demonstrates how to implement a shared element transition effect from the component screenshot to the custom preview by setting **hoverScale** of the **previewAnimationOptions** property in [ContextMenuOptions](#contextmenuoptions10) for **bindContextMenu**.

```
@Entry
@Component
struct Index {
  // Replace $r('app.media.xxx') with the image resource file you use.
  private iconStr: ResourceStr = $r("app.media.app_icon");

  @Builder
  MyMenu() {
    Menu() {
      MenuItem({ startIcon: this.iconStr, content: "Menu option" })
      MenuItem({ startIcon: this.iconStr, content: "Menu option" })
      MenuItem({ startIcon: this.iconStr, content: "Menu option" })
    }
  }

  @Builder
  MyPreview() {
    Column() {
      Image($r('app.media.example'))
        .width(200)
        .height(200)
    }
  }

  build() {
    Column({ space: 50 }) {
      Column() {
        Column() {
          Image($r('app.media.example'))
            .width(100)
            .height(100)
            .margin(100)
            .bindContextMenu(this.MyMenu, ResponseType.LongPress,
              {
                preview: this.MyPreview,
                previewAnimationOptions: {
                  hoverScale: [1.0, 0.95]
                }
              })
        }
      }.width('100%')
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/LDSHTLxgST2KWco0C_MKxw/en-us_image_0000002800270948.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=54AE90EEE23A7F080DEAD2682F266AACA9B2F52C9B0497B78691EB1DC5BCC84B)

#### Example 11: Customizing the Background Blur Effect

This example demonstrates how to customize the blur background effect of a menu by setting the **backgroundBlurStyleOptions** property in [ContextMenuOptions](#contextmenuoptions10) for **bindMenu**.

The **backgroundBlurStyleOptions** property is added to **ContextMenuOptions** since API version 18.

```
@Entry
@Component
struct MenuExample {
  build() {
    Stack() {
      // Replace $r('app.media.bg') with the image resource file you use.
      Image($r('app.media.bg'))
      Column() {
        Text('click for Menu')
          .bindMenu([
            {
              value: 'Menu1',
              action: () => {
                console.info('handle Menu1 select')
              }
            },
            {
              value: 'Menu2',
              action: () => {
                console.info('handle Menu2 select')
              }
            },
          ],
            {
              backgroundBlurStyle: BlurStyle.BACKGROUND_THIN,
              backgroundBlurStyleOptions: {
                colorMode: ThemeColorMode.LIGHT,
                blurOptions: { grayscale: [20, 20] },
                policy: BlurStyleActivePolicy.ALWAYS_ACTIVE,
                adaptiveColor: AdaptiveColor.AVERAGE,
                scale: 1
              },
            }
          )
      }
      .width('100%')
      .margin({ top: 5 })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/_jbDaXXYRuCBPiMWU6QLag/en-us_image_0000002800111010.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=84B0BABC78F986904D20266CEEBC05CC2C50305C8C3491467A0049192AC1ACBA)

#### Example 12: Customizing the Background Effect

This example demonstrates how to customize the background effect of a menu by setting the **backgroundEffect** property in [ContextMenuOptions](#contextmenuoptions10) for **bindMenu**.

The **backgroundEffect** property is added to **ContextMenuOptions** since API version 18.

```
@Entry
@Component
struct MenuExample {
  build() {
    Stack() {
      // Replace $r('app.media.bg') with the image resource file you use.
      Image($r('app.media.bg'))
      Column() {
        Text('click for Menu')
          .bindMenu([
            {
              value: 'Menu1',
              action: () => {
                console.info('handle Menu1 select');
              }
            },
            {
              value: 'Menu2',
              action: () => {
                console.info('handle Menu2 select');
              }
            },
          ],
            {
              backgroundBlurStyle: BlurStyle.BACKGROUND_THIN,
              backgroundEffect: {
                radius: 60,
                saturation: 10,
                brightness: 1,
                color: '#661A1A1A',
                adaptiveColor: AdaptiveColor.AVERAGE,
                blurOptions:{grayscale:[20,20]}
              }
            }
          )
      }
      .width('100%')
      .margin({ top: 5 })
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/UqQzQNPUQKudRjDZ_9sZ0w/en-us_image_0000002828550901.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D463C98616B382CA651B8D74547CECE3BA7868C824A1099F1606BCE49EF171C)

#### Example 13: Configuring Lift-Finger Interruption for a Shared Element Transition

This example demonstrates how to implement a shared element transition by setting the **previewAnimationOptions** property in [ContextMenuOptions](#contextmenuoptions10) for **bindContextMenu** and how to control whether lifting the finger after a long press can cancel the menu pop-up by setting **hoverScaleInterruption**.

From API version 20, the **hoverScaleInterruption** property is added to the [ContextMenuAnimationOptions](#contextmenuanimationoptions11) type of **previewAnimationOptions**.

```
@Entry
@Component
struct Index {
  // Replace $r('app.media.xxx') with the image resource file you use.
  private iconStr: ResourceStr = $r("app.media.app_icon");

  @Builder
  MyMenu() {
    Menu() {
      MenuItem({ startIcon: this.iconStr, content: "Menu option" })
      MenuItem({ startIcon: this.iconStr, content: "Menu option" })
      MenuItem({ startIcon: this.iconStr, content: "Menu option" })
    }
  }

  @Builder
  MyPreview() {
    Column() {
      Image($r('app.media.example'))
        .width(300)
        .height(200)
    }
  }

  build() {
    Column({ space: 50 }) {
      Column() {
        Column() {
          Image($r('app.media.example'))
            .width(100)
            .height(100)
            .margin(100)
            .bindContextMenu(this.MyMenu, ResponseType.LongPress,
              {
                preview: this.MyPreview,
                previewAnimationOptions: {
                  hoverScale: [1.0, 0.8],
                  hoverScaleInterruption: true
                }
              })
            .onClick(() => {
              console.info('trigger onClick')
            })
        }
      }.width('100%')
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/bvFDPICSSei0mhsECp9p7Q/en-us_image_0000002828670833.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=C27CBD6B8323B7B7457223C672D9724B13356DBD1B199497D25BAC49594B106F)

#### Example 14: Setting the Radius of the Rounded Corners of the Preview Image Border

This example demonstrates how to implement the function using **bindContextMenu** with [responseType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#responsetype8).LongPress set. In addition, the [MenuPreviewMode](#menupreviewmode11) type of the **preview** property in [ContextMenuOptions](#contextmenuoptions10) is set to determine the menu preview mode. **previewBorderRadius** is set to implement the radius of the rounded corners of the preview image.

In API version 19, the **previewBorderRadius** property is added to [ContextMenuOptions](#contextmenuoptions10).

```
@Entry
@Component
struct Index {
  // Replace $r('app.media.startIcon') with the image resource file you use.
  private iconStr: ResourceStr = $r("app.media.startIcon");

  @Builder
  MyMenu() {
    Menu() {
      MenuItem({ startIcon: this.iconStr, content: "Menu option" })
      MenuItem({ startIcon: this.iconStr, content: "Menu option" })
      MenuItem({ startIcon: this.iconStr, content: "Menu option" })
    }
  }

  build() {
    Column({ space: 50 }) {
      Column() {
        Column() {
          Text('preview-image')
            .width(200)
            .height(100)
            .textAlign(TextAlign.Center)
            .margin(100)
            .fontSize(30)
            .bindContextMenu(this.MyMenu, ResponseType.LongPress,
              {
                preview: MenuPreviewMode.IMAGE,
                previewBorderRadius: 50
              })
            .backgroundColor("#ff7fcdff")
        }
      }.width('100%')
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/8tcyvMKqSquKfvIbm9E2lw/en-us_image_0000002800270950.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=C5A1A28F9ED4697E5640AD35C62B865E6A7AA9FED02BCAA720729266591D44BE)

#### Example 15: Configuring Lifecycle Callbacks for bindMenu

This sample shows how to configure lifecycle callbacks for **bindMenu**11+.

From API version 20, the **onWillAppear**, **onDidAppear**, **onWillDisappear**, and **onDidDisappear** properties are added to [ContextMenuOptions](#contextmenuoptions10).

```
@Entry
@Component
struct Index {
  // Replace $r('app.media.startIcon') with the image resource file you use.
  private iconStr: ResourceStr = $r("app.media.startIcon");
  @State isShown: boolean = false;
  @State textColor: Color = Color.Black;
  @State blueColor: Color = Color.Blue;
  @State onWillAppear: boolean = false;
  @State onDidAppear: boolean = false;
  @State onWillDisappear: boolean = false;
  @State onDidDisappear: boolean = false;

  @Builder
  MyMenu() {
    Menu() {
      MenuItem({ startIcon: this.iconStr, content: "Menu option" })
      MenuItem({ startIcon: this.iconStr, content: "Menu option" })
      MenuItem({ startIcon: this.iconStr, content: "Menu option" })
    }
  }

  build() {
    Column() {
      Column({ space: 30 }) {
        Text('onWillAppear').fontColor(this.onWillAppear ? this.blueColor : this.textColor)
        Text('onDidAppear').fontColor(this.onDidAppear ? this.blueColor : this.textColor)
        Text('onWillDisappear').fontColor(this.onWillDisappear ? this.blueColor : this.textColor)
        Text('onDidDisappear').fontColor(this.onDidDisappear ? this.blueColor : this.textColor)
        Button('click')
          .onClick(() => {
            this.isShown = true;
          })
          .width(100)
          .height(50)
        Text('callback')
          .width(200)
          .height(100)
          .textAlign(TextAlign.Center)
          .fontSize(20)
          .fontColor(this.textColor)
          .bindMenu(this.isShown, this.MyMenu,
            {
              onWillAppear: () => {
                console.info("menu cycle life onWillAppear");
                this.onWillAppear = true;
              },
              onDidAppear: () => {
                console.info("menu cycle life onDidAppear");
                this.onDidAppear = true;
              },
              onWillDisappear: () => {
                this.isShown = false;
                console.info("menu cycle life onWillDisappear");
                this.onWillDisappear = true;
              },
              onDidDisappear: () => {
                console.info("menu cycle life onDidDisappear");
                this.onDidDisappear = true;
              }
            })
      }
    }.width('100%')
  }
}
```

#### Example 16: Setting the Menu Mask

This example demonstrates how to implement the menu mask using **bindMenu** with the **mask** property.

In API version 20, the **mask** property is added to [ContextMenuOptions](#contextmenuoptions10).

```
import { SymbolGlyphModifier } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  @State startIconModifier: SymbolGlyphModifier = new SymbolGlyphModifier($r('sys.symbol.ohos_star'))
  @State isShow: boolean = false;

  @Builder
  MyMenu() {
    Menu() {
      MenuItem({
        symbolStartIcon: this.startIconModifier,
        content: "New folder",
      })
      MenuItem({
        symbolStartIcon: this.startIconModifier,
        content: "Sort by",
      })
      MenuItem({
        symbolStartIcon: this.startIconModifier,
        content: "View mode",
      })
    }
  }

  build() {
    Button('bindMenu')
      .position({ top: 80, left: 80 })
      .onClick(() => {
        this.isShow = !this.isShow;
      })
      .bindMenu(this.isShow, this.MyMenu, {
        mask: { color: 'rgba(23,169,141,0.5)', backgroundBlurStyle: BlurStyle.Thin }
      })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/9wQ41e97SPaxk8n4Qzj7gw/en-us_image_0000002800111012.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=A97C81229968D09890B59B0936B53143861BDD1DFBF6D39E92FDFDB188A01226)

#### Example 17: Setting the Outline Style of a Drop-Down Menu Using bindMenu

This example demonstrates how to set the outline style of the drop-down menu by setting the **outlineWidth** and **outlineColor** properties of **bindMenu**.

In API version 20, the **outlineWidth** and **outlineColor** properties are added to [ContextMenuOptions](#contextmenuoptions10).

```
@Entry
@Component
struct Index {
  @Builder
  MyMenu() {
    Menu() {
      MenuItem({ content: "Menu option" })
      MenuItem({ content: "Menu option" })
      MenuItem({ content: "Menu option" })
    }.width(200)
  }

  build() {
    Column({ space: 50 }) {
      Column() {
        Column() {
          Text('click for Menu')
            .width(200)
            .height(100)
            .textAlign(TextAlign.Center)
            .margin(100)
            .fontSize(30)
            .bindMenu(this.MyMenu,
              {
                outlineWidth: '5vp',
                outlineColor: Color.Blue
              })
        }
      }
      .width('100%')
      .height('100%')
      .backgroundColor('#F0F2F5')
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/0E2BXlCkRBmIZxQjdJRUXg/en-us_image_0000002828550903.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=363980511C473FA18F0FC9898E5F1E1BD7CF2779481F057DC772ACFFEE8066D7)

#### Example 18: Passing a CustomBuilder with Parameters to bindMenu

This example demonstrates how to configure the properties of a menu by passing a **CustomBuilder** with parameters to **bindMenu**.

```
@Entry
@Component
struct Index {
  @State menuItemList: string[] = ['New', 'History', 'Bookmark', 'Settings']

  @Builder
  MenuBuilder(itemList: string[]) {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center }) {
      ForEach(itemList, (item: string, index) => {
        Row() {
          Text(item)
            .width('100%')
            .height(32)
            .fontWeight(400)
            .fontSize(14)
            .fontColor(Color.Black)
            .textAlign(TextAlign.Center)
        }
        .onClick(() => {
          console.info('handle' + item + 'Clicked!')
        })
        if (index != itemList.length - 1) {
          Divider().height(10).width('80%').color('#ccc')
        }
      })
    }
    .width(100)
  }

  build() {
    Column() {
      Text('click for Menu')
        .bindMenu(this.MenuBuilder(this.menuItemList))
    }
    .height('100%')
    .width('100%')
    .backgroundColor('#f0f0f0')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/Uc_VojSXRh2IlOyETbwHJQ/en-us_image_0000002828670835.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4EAC4CF8500CB055CCDA0043E003500761711F7FC7583FA2CAA1A81D40B915C)

#### Example 19: Displaying Different Menus Based on the Trigger Mode

This example demonstrates how to bind a menu to the target component by passing **CustomBuilderT<ResponseType>** to [bindContextMenuWithResponse](#bindcontextmenuwithresponse23). The component returns the mode of triggering menu display in the UI function. You can implement differentiated display based on the returned trigger mode.

The **bindContextMenuWithResponse** API is added since API version 23.

```
@Entry
@Component
struct Index {
  @State longPress: string = 'LONG_PRESS';
  @State rightClick: string = 'RIGHT_CLICK';

  @Builder
  MenuBuilderWithParam(type: ResponseType) {
    Flex({ direction: FlexDirection.Column, justifyContent: FlexAlign.Center, alignItems: ItemAlign.Center }) {
      Text('Current ResponseType = ' + (type === ResponseType.RightClick ? 'RIGHT_CLICK' : 'LONG_PRESS'))
      Divider().height(10)
      if (type === ResponseType.LongPress) {
        Text('Item: ' + this.longPress)
          .fontSize(20)
          .width(200)
          .height(20)
          .textAlign(TextAlign.Center)
      }
      if (type === ResponseType.RightClick) {
        Text('Item: ' + this.rightClick)
          .fontSize(20)
          .width(200)
          .height(20)
          .textAlign(TextAlign.Center)
      }
    }
  }

  build() {
    Stack() {
      Button ('BindContextMenu - Long Press and Right-Click to Trigger Menu')
        .bindContextMenuWithResponse(this.MenuBuilderWithParam, {
          enableArrow: true,
        })
    }
    .height('100%')
    .width('100%')
    .backgroundColor('#f0f0f0')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/SNuJDN-PSUiwxFSVh1eHjA/en-us_image_0000002800270952.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=C38685546AE37CFF59AFDA14D2DB19CEBC0C9110D98418DA696FA1FE54E2B631)

#### Example 20: Setting the Menu to Avoid the Soft Keyboard

This example demonstrates how to configure the menu to avoid the soft keyboard by setting **keyboardAvoidMode** in **bindMenu** and set the minimum distance for avoiding the soft keyboard by setting **minKeyboardAvoidDistance**.

Starting from API version 23, the** keyboardAvoidMode** and **minKeyboardAvoidDistance** properties are added to [ContextMenuOptions](#contextmenuoptions10).

```
import { inputMethod } from '@kit.IMEKit';
import { LengthMetrics } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  private inputController: inputMethod.InputMethodController = inputMethod.getController();

  @Builder
  MyMenu() {
    Menu() {
      MenuItem({ content: 'MenuItemContent' })
      MenuItem({ content: 'MenuItemContent' })
      MenuItem({ content: 'MenuItemContent' })
      MenuItem({ content: 'MenuItemContent' })
      MenuItem({ content: 'MenuItemContent' })
    }
  }

  build() {
    RelativeContainer() {
      Button('Click Show Menu')
        .alignRules({
          center: { anchor: '__container__', align: VerticalAlign.Center },
          middle: { anchor: '__container__', align: HorizontalAlign.Center },
        })
        .bindMenu(this.MyMenu, {
          keyboardAvoidMode: MenuKeyboardAvoidMode.TRANSLATE_AND_RESIZE,
          minKeyboardAvoidDistance: LengthMetrics.vp(20)
        })
        .onClick(() => {
          setTimeout(() => {
            this.attachAndListener()
          }, 2000)
        })
    }
    .height('100%')
    .width('100%')

  }

  async attachAndListener() {
    focusControl.requestFocus('Index')
    try {
      await this.inputController.attach(true, {
        inputAttribute: {
          textInputType: inputMethod.TextInputType.TEXT,
          enterKeyType: inputMethod.EnterKeyType.SEARCH
        }
      })
    } catch (err) {
      console.error('Fail to attach')
    }
  }
}
```

#### Example 21: Setting the Position of the Menu to Display Relative to the Upper Left Corner of the Bound Component

This example shows how to set the **anchorPosition** property in [ContextMenuOptions](#contextmenuoptions10) to display the menu relative to the upper left corner of the bound component.

The **anchorPosition** property is added to **ContextMenuOptions** since API version 20.

```
@Entry
@Component
struct Index {
  // Replace $r('app.media.startIcon') with the image resource file you use.
  private iconStr: ResourceStr = $r('app.media.startIcon');
  @State isShown: boolean = false;

  @Builder
  MyMenu() {
    Menu() {
      MenuItem({ startIcon: this.iconStr, content: 'Menu option' })
      MenuItem({ startIcon: this.iconStr, content: 'Menu option' })
      MenuItem({ startIcon: this.iconStr, content: 'Menu option' })
    }
  }

  @State menuAnchorPositionIndex: number = 0;
  private menuAnchorPositionArray: Array<Position> = new Array<Position>(
    { x: 0, y: 0 },
    { x: 150, y: 0 },
    { x: 0, y: 150 },
    { x: 150, y: 150 },
  );

  build() {
    Column({ space: 50 }) {
      Column() {
        Column() {
          Text('Test Menu AnchorPosition')
            .width(500)
            .height(100)
            .textAlign(TextAlign.Center)
            .margin(100)
            .fontSize(30)
            .bindContextMenu(this.isShown, this.MyMenu,
              {
                anchorPosition: this.menuAnchorPositionArray[this.menuAnchorPositionIndex],
                aboutToDisappear: () => {
                  this.isShown = false;
                }
              })
          Button('click')
            .margin(5)
            .onClick(() => {
              this.isShown = true;
            })

          Button('AnchorPosition change')
            .margin(5)
            .onClick(() => {
              this.menuAnchorPositionIndex++;
              if (this.menuAnchorPositionIndex >= this.menuAnchorPositionArray.length) {
                this.menuAnchorPositionIndex = 0;
              }
            })
          Text('Current x: ' + this.menuAnchorPositionArray[this.menuAnchorPositionIndex]?.x +
            ' , y: ' + this.menuAnchorPositionArray[this.menuAnchorPositionIndex]?.y)
        }
      }.width('100%')
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/wLh8lAp7SVCRd7R4Z8KBJQ/en-us_image_0000002800111014.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=30CF5BA9F62EAA4907EF59111BCF9CA6E59D1DAE6D6FDA5A6B1B7056AE728411)

#### Example 22: Setting the Maximum Height of a Menu

This sample shows how to use the **maxHeight** attribute in [ContextMenuOptions](#contextmenuoptions10) to set the maximum height of a menu.

If the **maxHeight** attribute is not set, the maximum height of the menu is 80% of the available height by default, and all list items can be displayed. If the maxHeight attribute is set to 50% of the available height, only eight list items can be displayed.

The maxHeight attribute is added to **ContextMenuOptions** as of API version 26.0.0.

```
import { LengthMetrics } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  // Replace $r('app.media.startIcon') with the image resource file you use.
  private iconStr: ResourceStr = $r('app.media.startIcon');

  @Builder
  MyMenu() {
    Menu() {
      MenuItem({ startIcon: this.iconStr, content: 'MenuItem1' })
      MenuItem({ startIcon: this.iconStr, content: 'MenuItem2' })
      MenuItem({ startIcon: this.iconStr, content: 'MenuItem3' })
      MenuItem({ startIcon: this.iconStr, content: 'MenuItem4' })
      MenuItem({ startIcon: this.iconStr, content: 'MenuItem5' })
      MenuItem({ startIcon: this.iconStr, content: 'MenuItem6' })
      MenuItem({ startIcon: this.iconStr, content: 'MenuItem7' })
      MenuItem({ startIcon: this.iconStr, content: 'MenuItem8' })
      MenuItem({ startIcon: this.iconStr, content: 'MenuItem9' })
    }
  }

  build() {
    Column({ space: 50 }) {
      Column() {
        Column() {
          Text('LongPress-image')
            .width(200)
            .height(100)
            .textAlign(TextAlign.Center)
            .margin(100)
            .fontSize(30)
            .bindContextMenu(this.MyMenu, ResponseType.LongPress,
              {
                maxHeight: LengthMetrics.percent(50)
              })
            .backgroundColor('#ff7fcdff')
        }
      }.width('100%')
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/vT0gXRvzRG-_B-I5Tjma2g/en-us_image_0000002828550905.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=41EE293316D3FDB65A8E35647F9ADB4BC46A4BA2554AB0B986AA566BBA43EA6E)

#### Example 23: Setting the Spacing Between the Menu and Target Component

This example describes how to increase the spacing between the menu and the target component by setting the **targetSpace** attribute in [ContextMenuOptions](#contextmenuoptions10).

The **targetSpace** attribute is added to **ContextMenuOptions** as of API version 26.0.0.

```
import { LengthMetrics } from '@kit.ArkUI';

@Entry
@Component
struct Alone {
  @Builder
  MyMenu() {
    Menu() {
      MenuItem({ startIcon: $r('app.media.startIcon'), content: 'Menu item 1' })
      MenuItem({ startIcon: $r('app.media.startIcon'), content: 'Menu item 2' })
      MenuItem({ startIcon: $r('app.media.startIcon'), content: 'menu option 3' })
    }
  }

  build() {
    Column() {
      Stack() {
        Column()
          .width(120 + 40 * 2)
          .height(120 + 40 * 2)
          .borderWidth(2)
          .borderColor(Color.Orange)
          .borderStyle(BorderStyle.Dotted)

        Image($r('app.media.startIcon'))
          .width(120)
          .height(120)
          .bindMenu(this.MyMenu,
            {
              targetSpace: LengthMetrics.vp(40)
            })
      }.height('75%')
      .width('100%')
    }
    .height('100%')
    .width('100%')
  }
}
```

#### Example 24: Setting the System Material of a Menu

This example sets the system material of a menu by setting the **systemMaterial** attribute in [ContextMenuOptions](#contextmenuoptions10).

The **systemMaterial** attribute is added to **ContextMenuOptions** as of API version 26.0.0.

```
import { uiMaterial } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  @Builder
  MyMenu() {
    Menu() {
      MenuItem({ startIcon: $r('app.media.startIcon'), content: 'Menu item' })
      MenuItem({ startIcon: $r('app.media.startIcon'), content: 'Menu item' })
      MenuItem({ startIcon: $r('app.media.startIcon'), content: 'Menu item' })
    }
  }

  build() {
    Stack() {
      Button('bindMenu with THICK material')
        .bindMenu(this.MyMenu, {
          systemMaterial: new uiMaterial.ImmersiveMaterial({
            style: uiMaterial.ImmersiveStyle.THICK
          })
        })
    }
    .height('100%')
    .width('100%')
    .backgroundColor(Color.Gray)
  }
}
```

Menu without system material

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/eD8rsIdjTqCmzcy0JPI65A/en-us_image_0000002828670837.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=6CF766E900DE4AE43CADC5F5200C05B6ED5B22CCB79AA72EEB311B02D9078BBA)

Menu with system material

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/m1RtCaVnQMa8caY-xXTKGA/en-us_image_0000002800270954.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E681CD4650EF1A34154DDC5FAF9E97766B1BC0210AA63610C06069DE5BE1327)

#### Example 25: Setting a Grid Menu Using gridStyle

This example shows how to use **gridStyle** to set the grid menu style in [bindContextMenuByIsShow](#bindcontextmenubyisshow). You can customize the grid layout of the menu by setting the **count**, **horizontalSize**, and **position** attributes.

In API version 26.0.0 and later, the [bindContextMenuByIsShow](#bindcontextmenubyisshow) API is added, and the **gridStyle** attribute is added to [ContextMenuOptions](#contextmenuoptions10).

```
@Entry
@Component
struct ContextMenuGridStyleExample {
  @State isShown: boolean = false;

  @Builder
  MyMenu() {
   Menu() {
     MenuItem({ startIcon: $r('app.media.startIcon'), content: 'Copy')
     MenuItem({ startIcon: $r('app.media.startIcon'), content: 'Paste' })
     MenuItem({ startIcon: $r('app.media.startIcon'), content: 'Cut' })
     MenuItem({ startIcon: $r('app.media.startIcon'), content: 'Delete' })
     MenuItem({ startIcon: $r('app.media.startIcon'), content: 'Share' })
     MenuItem({ startIcon: $r('app.media.startIcon'), content: 'Select All' })
     MenuItem({ startIcon: $r('app.media.startIcon'), content: 'Translate' })
     MenuItem({ startIcon: $r('app.media.startIcon'), content: 'Favorite' })
   }
   .width(150)
  }

  build() {
    Column({ space: 20 }) {
      Text('bindContextMenuByIsShow grid menu')
        .fontSize(20)
        .bindContextMenuByIsShow(this.isShown, this.MyMenu, {
          gridStyle: {
            count: 4,
            horizontalSize: 3,
            position: MenuGridPosition.BOTTOM
          },
          onWillDisappear: () => {
            this.isShown = false;
          },
        })
        .onClick(() => {
          this.isShown = true;
        })
    }
    .width('100%')
    .margin({ top: 50 })
  }
}
```
