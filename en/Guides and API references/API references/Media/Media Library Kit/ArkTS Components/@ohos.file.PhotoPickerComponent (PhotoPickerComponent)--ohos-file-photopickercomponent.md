---
title: "@ohos.file.PhotoPickerComponent (PhotoPickerComponent)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-photopickercomponent
fileName: ohos-file-photopickercomponent
lang: en
section: "Guides and API references > API references > Media > Media Library Kit > ArkTS Components"
updated: "2026-12-02 11:53:57"
---
# @ohos.file.PhotoPickerComponent (PhotoPickerComponent)

PhotoPickerComponent is an image picker component. Applications can embed the image picker component in the layout. Through this component, applications can implement the media file selection function without requesting permissions. The image picker component supports two view modes: grid browsing and large image preview. It provides two selection modes: single-select and multi-select. It supports a camera entry for users to take new photos, and supports preview and selection of dynamic photos. After the user selects media files, the application can access the selected image or video files. It includes only read permission.

The image picker component does not support nesting, and the overlay attribute or higher-level components should not be set on this component, to avoid invalidating gesture events.

After the application embeds the component, the user can directly select image or video files in the image picker component.

- This component is supported since API version 12. For newly added APIs in later versions, a superscript is used to separately mark the initial version of the API.
- This component does not support same-layer rendering.

#### Modules to Import

```
// In versions before API version 23, use the import method "import { api1, api2, ... } from '@ohos.file.PhotoPickerComponent'".
import {
  PhotoPickerComponent, PickerController, PickerOptions,
  DataType, BaseItemInfo, ItemInfo, PhotoBrowserInfo, ItemType, ClickType,
  MaxCountType, PhotoBrowserRange, PhotoBrowserUIElement,
  ItemsDeletedCallback, ExceedMaxSelectedCallback, CurrentAlbumDeletedCallback, SingleLineConfig,
  BadgeConfig, PreselectedInfo, SaveMode, BadgeType, VideoPlayerState, ItemDisplayRatio
} from '@kit.MediaLibraryKit';
```

#### Attributes

The [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes) are supported.

#### PhotoPickerComponent

PhotoPickerComponent({ pickerOptions?: PickerOptions, onSelect?: (uri: string) => void, onDeselect?: (uri: string) => void, onItemClicked?: (itemInfo: ItemInfo, clickType: ClickType) => boolean, onItemClickedNotify?: ItemClickedNotifyCallback, onEnterPhotoBrowser?: (photoBrowserInfo: PhotoBrowserInfo) => boolean, onExitPhotoBrowser?: (photoBrowserInfo: PhotoBrowserInfo) => boolean, onPickerControllerReady?: () => void, onPhotoBrowserChanged?: (browserItemInfo: BaseItemInfo) => boolean, onSelectedItemsDeleted?: ItemsDeletedCallback, onExceedMaxSelected?: ExceedMaxSelectedCallback, onCurrentAlbumDeleted?: CurrentAlbumDeletedCallback, onVideoPlayStateChanged?: videoPlayStateChangedCallback, pickerController: PickerController })

Applications can embed the image picker component in the layout. Through this component, applications can access image or video files in the public directory without requesting permissions.

- If the current image picker component is nested in a Tabs component, the left or right swipe of the Tabs component conflicts with the swipe left or right to switch gesture on the large image interface of the image picker.
- This can be avoided by setting whether the Tabs component supports swiping in the callback for entering and exiting the large image. This issue will be fixed in a later version.

**Decorator**: @Component

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Parameters**

| Name | Type | Mandatory | Decorator Type | Description |
| --- | --- | --- | --- | --- |
| pickerOptions | [PickerOptions](#pickeroptions) | No | - | Configuration parameter information of the image picker component. If this parameter is not passed in, the default configuration of PickerOptions is used. **Atomic service API:** This API can be used in atomic services since API version 12. |
| onSelect | (uri: string) => void | No | - | Callback event generated when the user checks an image in the Picker component, passing the image URI to the application. **Atomic service API:** This API can be used in atomic services since API version 12. |
| onDeselect | (uri: string) => void | No | - | Callback event generated when the user unchecks an image in the Picker component, also passing the image URI to the application. **Atomic service API:** This API can be used in atomic services since API version 12. |
| onItemClicked | (itemInfo: [ItemInfo](#iteminfo), clickType: [ClickType](#clicktype)) => boolean | No | - | Callback event generated when the user clicks a grid in the image picker component. - When an image (thumbnail grid) is clicked, if the return value is true, the image is checked; otherwise, the check is not responded to and the URI is not authorized. - When the camera grid is clicked, if the return value is true, the system camera is launched; otherwise, the camera is not launched and the application handles it. **Note:** Both this callback and onItemClickedNotify can handle click events. If both are set, onItemClickedNotify is triggered first. **NOTE** Avoid performing time-consuming operations in the callback. **Atomic service API:** This API can be used in atomic services since API version 12. |
| onItemClickedNotify23+ | [ItemClickedNotifyCallback](#itemclickednotifycallback23) | No | - | Callback event generated when the user clicks a grid in the image picker component. The application can execute its own selection logic. This callback must be used together with the addData method to select or deselect through SET_ITEM_CLICK_RESULT. If no selection result is set, the authorization is canceled after 2 seconds or when the image picker component is closed. **Relationship between onItemClicked and onItemClickedNotify:** - onItemClicked returns a boolean to directly determine whether to check, suitable for simple check control. - onItemClickedNotify returns void and needs to be used with the addData method to set the selection result, suitable for scenarios requiring custom selection logic. It is not recommended to set both at the same time. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 23. |
| onPinchGridSwitched23+ | [PinchGridSwitchedCallback](#pinchgridswitchedcallback23) | No | - | Callback event generated when the grid is pinched. It is triggered only when [GridPinchModeType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#gridpinchmodetype23) is configured as FULL_FUNCTION_GRID. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 23. |
| onEnterPhotoBrowser | (photoBrowserInfo: [PhotoBrowserInfo](#photobrowserinfo)) => boolean | No | - | Callback event generated when a large image is clicked to enter, reporting the related information of the large image to the application. The return value has no actual effect and can be true or false. **Note:** When [PickerOptions](#pickeroptions).isSlidingSupported is set to false, the grid thumbnail does not respond to click operations and this callback is not triggered. **Atomic service API:** This API can be used in atomic services since API version 12. |
| onExitPhotoBrowser | (photoBrowserInfo: [PhotoBrowserInfo](#photobrowserinfo)) => boolean | No | - | Callback event generated when exiting the large image, reporting the related information of the large image to the application. The return value has no actual effect and can be true or false. **Atomic service API:** This API can be used in atomic services since API version 12. |
| onPickerControllerReady | () => void | No | - | Callback event generated when pickerController is available. Calling PickerController-related APIs takes effect only after this callback is triggered. **Atomic service API:** This API can be used in atomic services since API version 12. |
| onPhotoBrowserChanged | (browserItemInfo: [BaseItemInfo](#baseiteminfo)) => boolean | No | - | Callback event generated when the large image is swiped left or right, reporting the related information of the large image to the application. It takes effect only in multi-select mode. The return value has no actual effect and can be true or false. **NOTE** The returned information contains only uri, photoSubType, and mimeType in [BaseItemInfo](#baseiteminfo). **Atomic service API:** This API can be used in atomic services since API version 12. |
| onSelectedItemsDeleted13+ | [ItemsDeletedCallback](#itemsdeletedcallback13) | No | - | Callback generated when a checked image is deleted, reporting the related information of the deleted image to the application. **Atomic service API:** This API can be used in atomic services since API version 13. |
| onExceedMaxSelected13+ | [ExceedMaxSelectedCallback](#exceedmaxselectedcallback13) | No | - | Callback generated when the selection reaches the maximum selection count (maximum image selection count, maximum video selection count, and total maximum selection count) and the user clicks to check again. - If the selected count reaches the maximum image selection count but not the total maximum selection count, the callback parameter exceedMaxCountType is [MaxCountType](#maxcounttype).PHOTO_MAX_COUNT. - If the selected count reaches the maximum video selection count but not the total maximum selection count, the callback parameter exceedMaxCountType is [MaxCountType](#maxcounttype).VIDEO_MAX_COUNT. - When the selected count reaches the total maximum selection count, the callback parameter exceedMaxCountType is [MaxCountType](#maxcounttype).TOTAL_MAX_COUNT. **Atomic service API:** This API can be used in atomic services since API version 13. |
| onCurrentAlbumDeleted13+ | [CurrentAlbumDeletedCallback](#currentalbumdeletedcallback13) | No | - | Callback generated when the current album is deleted. The current album refers to the album set to the grid component through the [setData](#setdata) API of pickerController with the [DataType](#datatype).SET_ALBUM_URI type, that is, "currentAlbumUri". After the current album is deleted, if the user refreshes their own album title bar, they can set their title bar name to the default album name, such as "images and videos", "image", or "video", and then pass an empty string through the [setData](#setdata) API of pickerController with the [DataType](#datatype).SET_ALBUM_URI type to refresh the grid page to the default album. **Atomic service API:** This API can be used in atomic services since API version 13. |
| onVideoPlayStateChanged14+ | [videoPlayStateChangedCallback](#videoplaystatechangedcallback14) | No | - | Callback generated when the video playback status changes on the large image page. **Atomic service API:** This API can be used in atomic services since API version 14. |
| pickerController | [PickerController](#pickercontroller) | Yes | @ObjectLink | The application can send data to the Picker component through PickerController. Calling PickerController-related APIs takes effect only after the onPickerControllerReady callback. **Atomic service API:** This API can be used in atomic services since API version 12. |
| onMovingPhotoBadgeStateChanged22+ | [MovingPhotoBadgeStateChangedCallback](#movingphotobadgestatechangedcallback22) | No | - | Callback generated when the user turns on/off the dynamic effect in the Picker component, reporting the image URI and live photo status to the application. **Atomic service API:** This API can be used in atomic services since API version 22. |
| onScrollStopAtStart23+ | [ScrollStopAtStartCallback](#scrollstopatstartcallback23) | No | - | Callback when the user stops swiping in the Picker component and is at the start position of the grid content. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 23. |
| onScrollStopAtEnd23+ | [ScrollStopAtEndCallback](#scrollstopatendcallback23) | No | - | Callback when the user stops swiping in the Picker component and is at the end position of the grid content. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 23. |
| onPhotoBrowserChangeStart23+ | [PhotoBrowserChangeStartCallback](#photobrowserchangestartcallback23) | No | - | Callback generated when the grid view enters the large image view and when switching large image browsing. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 23. |
| onError23+ | [ErrorCallback](#errorcallback23) | No | - | Callback generated when an error occurs using the image picker component. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 23. |
| onPhotoBrowserZoom | [PhotoBrowserZoomCallback](#photobrowserzoomcallback) | No | - | Callback when the image picker component enters the large image and is zoomed in or out with two fingers. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 26.0.0. **Since:** 26.0.0 |
| onUnselectableItemClicked | [UnselectableItemClickedCallback](#unselectableitemclickedcallback) | No | - | Callback generated when an unselectable image is clicked in the picker grid or the large image preview interface. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 26.0.1. **Since:** 26.0.1 |

#### PickerOptions

Describes the configuration of a Picker. It inherits from [photoAccessHelper.BaseSelectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-class#baseselectoptions).

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| checkBoxColor | string | No | Yes | Background color of the checkbox. The format is an 8-digit hexadecimal color code (#AARRGGBB). The first two digits indicate the alpha, and the last six digits indicate the RGB color value. **Note:** This format is different from the #RRGGBBAA format in the CSS standard, where alpha is in the last two digits. Example: '#FFFFFFFF' indicates a white opaque background; '#80FF0000' indicates a semi-transparent red background. **Atomic service API:** This API can be used in atomic services since API version 12. |
| backgroundColor | string | No | Yes | Background color of the picker grid page. The format is an 8-digit hexadecimal color code (#AARRGGBB). The first two digits indicate the alpha, and the last six digits indicate the RGB color value. **Note:** This format is different from the #RRGGBBAA format in the CSS standard, where alpha is in the last two digits. Example: '#FFFFFFFF' indicates a white opaque background; '#80FF0000' indicates a semi-transparent red background. **Atomic service API:** This API can be used in atomic services since API version 12. |
| isRepeatSelectSupported | boolean | No | Yes | Whether a single image can be repeatedly selected. **true** if supported, **false** otherwise. The default value is **false**. **Atomic service API**: This API can be used in atomic services since API version 12. |
| checkboxTextColor | string | No | Yes | Text color inside the checkbox. The format is an 8-digit hexadecimal color code (#AARRGGBB). The first two digits indicate the alpha, and the last six digits indicate the RGB color value. **Note:** This format is different from the #RRGGBBAA format in the CSS standard, where alpha is in the last two digits. Example: '#FFFFFFFF' indicates a white opaque background; '#80FF0000' indicates a semi-transparent red background. (This capability is supported since API version 19. Before API version 19, the system default is white.) **Atomic service API:** This API can be used in atomic services since API version 12. |
| photoBrowserBackgroundColorMode | [PickerColorMode](#pickercolormode) | No | Yes | Background color of the large image. The options are follow system, light mode, and dark mode. If this parameter is not set, the default value is follow system. **Atomic service API:** This API can be used in atomic services since API version 12. |
| maxSelectedReminderMode | [ReminderMode](#remindermode) | No | Yes | Reminder method when the selection count reaches the maximum. The options are toast reminder, no reminder, and mask reminder. If this parameter is not set, the default value is toast reminder. **Atomic service API:** This API can be used in atomic services since API version 12. |
| orientation | [PickerOrientation](#pickerorientation) | No | Yes | Swipe preview direction of the grid page, including horizontal and vertical directions. If this parameter is not set, the default value is vertical. When horizontal swiping is required to browse media files, set this parameter to HORIZONTAL. When vertical swiping is required, use VERTICAL or leave this parameter unset. This capability is supported since API version 20. Before API version 20, the system default is vertical. **Atomic service API:** This API can be used in atomic services since API version 12. |
| selectMode | [SelectMode](#selectmode) | No | Yes | Selection mode of the image picker component, including multi-select and single-select. If this parameter is not set, the default value is multi-select. When only a single file needs to be selected by the user, set this parameter to SINGLE_SELECT. When multiple files need to be selected, use MULTI_SELECT or leave this parameter unset. **Atomic service API:** This API can be used in atomic services since API version 12. |
| maxPhotoSelectNumber | number | No | Yes | Maximum number of images that can be selected. The value range is [1, 500]. The default value is **500**. Unit: count. The value is subject to the maximum number of available items specified by [BaseSelectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-class#baseselectoptions).maxSelectNumber. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 12. |
| maxVideoSelectNumber | number | No | Yes | Maximum number of videos that can be selected. The value range is [1, 500]. The default value is **500**. Unit: count. The value is subject to the maximum number of available items specified by [BaseSelectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-class#baseselectoptions).maxSelectNumber. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 12. |
| isSlidingSelectionSupported13+ | boolean | No | Yes | Whether swipe multi-select is supported. The value **true** indicates supported, and **false** indicates not supported. If this parameter is not set, the default value is **false**. Swipe multi-select is not supported in the repeated selection scenario. **Atomic service API:** This API can be used in atomic services since API version 13. **Device behavior difference:** Since API version 26.0.1, the select method supports Car devices, but the isSlidingSelectionSupported attribute does not support Car devices. Therefore, configuring this attribute on Car devices does not take effect. |
| photoBrowserCheckboxPosition13+ | [number, number] | No | Yes | Sets the position of the checkbox on the large image page. The first parameter is the X-direction offset, and the second parameter is the Y-direction offset. The value range is [0, 1], representing an offset of 0% to 100% from the top-left corner of the component. If this parameter is not set, the default value is [0, 0]. **Atomic service API:** This API can be used in atomic services since API version 13. |
| gridMargin14+ | [Margin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#margin) | No | Yes | Margin of the component on a grid page. **Atomic service API**: This API can be used in atomic services since API version 14. |
| photoBrowserMargin14+ | [Margin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#margin) | No | Yes | Margin of the component on a photo browser page. **Atomic service API**: This API can be used in atomic services since API version 14. |
| singleLineConfig20+ | [SingleLineConfig](#singlelineconfig20) | No | Yes | Sets the single-line display mode of the component grid page. In single-line mode, the component does not provide large image browsing functionality. The component does not support large image browsing callbacks such as onEnterPhotoBrowser and onExitPhotoBrowser, and PickerController does not support large image browsing APIs such as setPhotoBrowserItem and exitPhotoBrowser. API calls will be invalid. **Atomic service API:** This API can be used in atomic services since API version 20. |
| uiComponentColorMode20+ | [PickerColorMode](#pickercolormode) | No | Yes | Color mode of the Picker. The light/dark color style of components other than the background color in the grid interface, including the search box, camera entry, safe gallery usage prompt component, recommendation bubble, and other components. It is generally used together with backgroundColor. If this parameter is not set, the default value is PickerColorMode.AUTO, which follows the system light/dark switch. Generally, when this attribute is set to PickerColorMode.LIGHT, it should not be used with a dark backgroundColor; when set to PickerColorMode.DARK, it should not be used with a light backgroundColor. Otherwise, the component background or text may be difficult to see. **Atomic service API:** This API can be used in atomic services since API version 20. |
| gridStartOffset20+ | number | No | Yes | Reserved space between the first row of the component grid thumbnails and the top of the component. If this parameter is not set, the default value is 0, in vp. **Atomic service API:** This API can be used in atomic services since API version 20. |
| gridEndOffset20+ | number | No | Yes | Space between the bottom of the component and the last row of the grid thumbnail. The default value is **0**, in vp. **Atomic service API**: This API can be used in atomic services since API version 20. |
| pickerIndex21+ | number | No | Yes | Distinguishes different pickerComponents by setting a unique index. The value range is [-1, +∞). The default value is -1, which means no distinction. When multiple image picker components are used simultaneously in an application and need to be distinguished, set different unique indices. When used together with preselectedInfos for data echo, set pickerIndex and match it with preselectablePickerIndex in [PreselectedInfo](#preselectedinfo21) to echo data to the specified component. **Atomic service API:** This API can be used in atomic services since API version 21. |
| preselectedInfos21+ | Array<[PreselectedInfo](#preselectedinfo21)> | No | Yes | Supports echoing the user's preselected data in the image picker component with the specified pickerIndex. **Atomic service API:** This API can be used in atomic services since API version 21. |
| badgeConfig21+ | [BadgeConfig](#badgeconfig21) | No | Yes | Badge configuration. Currently, the **PhotoPickerComponent** supports only one type of badge. For details, see [BadgeType](#badgetype21). **Atomic service API**: This API can be used in atomic services since API version 21. |
| isSlidingSupported23+ | boolean | No | Yes | Whether to block scrolling of the image picker component. The value **true** indicates that scroll events are not blocked and the component responds to user scrolling. The value **false** indicates that scroll events are blocked and the component does not respond to user scrolling. The default value is **true**. **NOTE** When isSlidingSupported is set to **false**, grid thumbnails will not respond to user clicks to view the large image, and large image browsing related callbacks such as onEnterPhotoBrowser will not be triggered. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 23. |
| edgeEffect23+ | [EdgeEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#edgeeffect) | No | Yes | Sliding effect when the Picker grid page slides to the edge. The default value is [EdgeEffect.Spring](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#edgeeffect). **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 23. |
| appAlbumFilters23+ | Array<string> | No | Yes | Displays only the album content corresponding to the specified bundle name. Pass in a complete bundle name string array, which must exactly match the application package name. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 23. |
| backgroundOpacity24+ | number | No | Yes | Supports configuring the background opacity of the image picker component. The value range is [0, 1], where 0 indicates fully transparent and 1 indicates fully opaque. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 24. |
| contextRecoveryInfo | [photoAccessHelper.ContextRecoveryInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-class#contextrecoveryinfo21) | No | Yes | Used to restore the scene information of the image picker component when it was last exited. The default value is empty, which means the last scene is not restored. **Note:** This parameter must be used together with the [completed](#completed) method of PickerController. The contextRecoveryInfo in the [CompletedResult](#completedresult) returned by that method can be passed in to this parameter to restore the scene. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 26.0.0. **Since:** 26.0.0 |

#### ItemsDeletedCallback13+

type ItemsDeletedCallback = (baseItemInfos: Array<BaseItemInfo>) => void

Called when the selected items are deleted.

**Atomic service API**: This API can be used in atomic services since API version 13.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| baseItemInfos | Array<[BaseItemInfo](#baseiteminfo)> | Yes | Basic information about the selected items. |

#### ExceedMaxSelectedCallback13+

type ExceedMaxSelectedCallback = (exceedMaxCountType: MaxCountType) => void

Called when items are selected after the maximum count has been reached.

**Atomic service API**: This API can be used in atomic services since API version 13.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| exceedMaxCountType | [MaxCountType](#maxcounttype) | Yes | Type of the maximum count that has been reached. It can be the maximum count of selected images, maximum count of selected videos, or maximum count of selected images and videos. |

#### CurrentAlbumDeletedCallback13+

type CurrentAlbumDeletedCallback = () => void

Called when the current album is deleted.

**Atomic service API**: This API can be used in atomic services since API version 13.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

#### videoPlayStateChangedCallback14+

type videoPlayStateChangedCallback = (state: VideoPlayerState) => void

Callback to be invoked when the video playback state on a photo browser page changes.

**Atomic service API**: This API can be used in atomic services since API version 14.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| state | [VideoPlayerState](#videoplayerstate14) | Yes | Enumerates the video playback states. |

#### MovingPhotoBadgeStateChangedCallback22+

type MovingPhotoBadgeStateChangedCallback = (uri: string, state: photoAccessHelper.MovingPhotoBadgeStateType) => void

Callback to be invoked when the moving photo effect of the **PhotoPickerComponent** is enabled or disabled.

**Atomic service API**: This API can be used in atomic services since API version 22.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| uri | string | Yes | URI of the dynamic photo. |
| state | [photoAccessHelper.MovingPhotoBadgeStateType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#movingphotobadgestatetype22) | Yes | State of the moving photo badge. |

#### ScrollStopAtStartCallback23+

type ScrollStopAtStartCallback = () => void

Callback to be invoked when the user stops scrolling and is positioned at the beginning of the grid content in the **PhotoPickerComponent**.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

#### ItemClickedNotifyCallback23+

type ItemClickedNotifyCallback = (itemInfo: ItemInfo, clickType: ClickType) => void

The callback event generated when the user clicks the grid in the image picker component.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| itemInfo | [ItemInfo](#iteminfo) | Yes | Type of the clicked item, which can be a thumbnail item or a camera item. |
| clickType | [ClickType](#clicktype) | Yes | Enumerates the click operation types. |

**Example**:

```
import {
  ClickType,
  DataType,
  ItemInfo,
  PhotoPickerComponent,
  PickerController,
  PickerOptions,
} from '@kit.MediaLibraryKit';
import { ClickResult, ItemClickedNotifyCallback } from '@ohos.file.PhotoPickerComponent';

interface Checks {
  isOnClicked: boolean;
  isOnClickedNotify: boolean;
}

export interface ClickResultEx {
  uri: string,
  isSelected: boolean,
}

@Entry
@Component
struct PickerPage {
  @State pickerController: PickerController = new PickerController();
  private pickerOptions: PickerOptions = new PickerOptions();
  @State currentUri: string = '';
  @State currentState: number = 0;
  @State clickedUris: Map<string, ClickResultEx> = new Map();
  private isOnClicked: boolean = false;
  private isOnClickedNotify: boolean = false;
  onClicked: (itemInfo: ItemInfo, clickType: ClickType) => boolean = (itemInfo: ItemInfo, clickType: ClickType) => {
    return true;
  };
  // When a grid is clicked, the code verifies whether the URI corresponding to the grid is valid. If it is invalid, the click is ignored.
  // Then, check whether a record of the URI already exists in clickedUris. If not, create a record and set the isSelected attribute to true.
  // If the record exists, update the isSelected attribute of the record to true.
  // After the data is saved, click the "setClickResult" button to call addData(SET_ITEM_CLICK_RESULT) to set the corresponding grid to the selected state.
  onClickedNotify: ItemClickedNotifyCallback = (itemInfo: ItemInfo, clickType: ClickType) => {
    if (!itemInfo.uri) {
      return;
    }

    let clickResult = this.clickedUris.get(itemInfo.uri);
    if (!clickResult) {
      clickResult = {
        uri: itemInfo.uri,
        isSelected: true,
      };
    } else {
      clickResult.isSelected = true;
    }
    this.clickedUris.set(itemInfo.uri, clickResult);
  };

  aboutToAppear(): void {
    let params = this.getUIContext().getRouter().getParams() as Checks;

    this.pickerOptions.isSlidingSelectionSupported = true;
    this.pickerOptions.isSearchSupported = false;
    this.isOnClicked = params.isOnClicked;
    // Obtain the parameters from the index.ets page.
    this.isOnClickedNotify = params.isOnClickedNotify;
    this.pickerOptions.maxPhotoSelectNumber = 500;
  }

  // Obtain these URIs from this.clickedUris for later use when calling pickerController.addData() to set the grid item to the selected state.
  getClickedUris(): ClickResultEx[] {
    let clickResultEx: ClickResultEx[] = [];
    this.clickedUris.forEach((clickResult: ClickResultEx, uri: string) => {
      clickResultEx.push(clickResult)
    })
    return clickResultEx;
  }

  build() {
    Column() {
      Row() {
        // Call the photo picker component.
        PhotoPickerComponent({
          pickerOptions: this.pickerOptions,
          pickerController: this.pickerController,
          onItemClicked: this.isOnClicked ? this.onClicked : undefined,
          onItemClickedNotify: this.isOnClickedNotify ? this.onClickedNotify : undefined,
          onSelect: (uri: string) => {
          },
          onDeselect: (uri: string) => {
          }
        })
      }.height('50%')

      Row() {
        Column() {
          Text('Selected assets')
          ForEach(this.getClickedUris(), (res: ClickResultEx) => {
            Row() {
              // Remove or add a selection.
              Checkbox({ name: 'OnClick' })
                .select(res.isSelected)
                .onChange((checked: boolean) => {
                  let clickResult = this.clickedUris.get(res.uri);
                  if (!clickResult) {
                    clickResult = {
                      uri: res.uri,
                      isSelected: checked
                    };
                  } else {
                    clickResult.isSelected = checked;
                  }
                  if (res.uri !== 'abnormal') {
                    this.clickedUris.set(res.uri, clickResult);
                  }
                }).margin({ right: 5 })
              Text(res.uri.slice(-30)).margin({ right: 5 }).width(150)
              // Remove the selected item from this.clickeduris.
              Button('Delete').onClick(() => {
                this.clickedUris.delete(res.uri);
              })
              // The code here is a sample of an exception scenario. When an invalid URI is passed in, the selection of the picker grid does not take effect.
              Button('Abnormal').onClick(() => {
                let clickResult = this.clickedUris.get(res.uri);
                if (clickResult) {
                  let oldClickUri = clickResult.uri;
                  clickResult.uri = 'abnormal'
                  this.clickedUris.set(oldClickUri, clickResult)
                }
              })
            }.width('100%')
          })
        }
      }.height('20%')

      Row() {
        // Send the URI (SET_ITEM_CLICK_RESULT).
        Button('Set ClickResult')
          .onClick(() => {
            this.pickerController.addData(DataType.SET_ITEM_CLICK_RESULT, this.getClickedUris())
          })
      }.height('10%')
    }
    .height('100%')
    .width('100%')
  }
}
```

#### ScrollStopAtEndCallback23+

type ScrollStopAtEndCallback = () => void

Callback to be invoked when the user stops scrolling and is positioned at the end of the grid content in the **PhotoPickerComponent**.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

#### PhotoBrowserChangeStartCallback23+

type PhotoBrowserChangeStartCallback = (targetPhotoInfo: BaseItemInfo) => void

Callback to be invoked when a grid view switches to the photo browser page or the photo browser page is switched.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| targetPhotoInfo | [BaseItemInfo](#baseiteminfo) | Yes | Basic information about the selected items. **NOTE** The returned information contains only the **uri**, **photoSubType**, **mimeType**, and **movingPhotoBadgeState** fields in [BaseItemInfo](#baseiteminfo). |

#### PinchGridSwitchedCallback23+

type PinchGridSwitchedCallback = (gridLevel: photoAccessHelper.GridLevel) => void

Callback to be invoked when a user pinches a grid component.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| gridLevel | [photoAccessHelper.GridLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#gridlevel23) | Yes | Number of columns in the grid. |

#### ErrorCallback23+

type ErrorCallback = (pickerError: PickerError) => void

The callback when an error occurs in the image picker component.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| pickerError | [PickerError](#pickererror23) | Yes | Basic information about the error. |

#### PhotoBrowserZoomCallback

type PhotoBrowserZoomCallback = (scale: number) => void

The callback when the large image is zoomed in or out after the image picker component enters the large image.

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| scale | number | Yes | Scale of the image compared with the original image. |

#### UnselectableItemClickedCallback

type UnselectableItemClickedCallback = (unselectableItemInfo: UnselectableItemInfo) => void

Callback generated when an unselectable image is clicked in the picker grid or the large image preview interface.

**Since:** 26.0.1

**Atomic service API**: This API can be used in atomic services since API version 26.0.1.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| unselectableItemInfo | [UnselectableItemInfo](#unselectableiteminfo) | Yes | Details of the clicked unselectable image. |

#### PickerController

Defines an instance used to send data to the **PhotoPickerComponent**.

Before calling this API, ensure that the **onPickerControllerReady** callback has been triggered; otherwise, the API call does not take effect.

**Decorator Type**: @Observed

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

#### setData

setData(dataType: DataType, data: Object): void

Applications can use this API to send data to the picker component, and use DataType to distinguish the specific type of data sent.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| dataType | [DataType](#datatype) | Yes | Type of the data to send. |
| data | Object | Yes | Data to send. |

#### addData21+

addData(dataType: DataType, data: Object): void

Applications can use this API to send added configuration data to the picker component. DataType is used to distinguish the specific type of data sent. Before API version 23, this method only supports the **SET_BADGE_CONFIGS** type.

**Atomic service API**: This API can be used in atomic services since API version 21.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| dataType | [DataType](#datatype) | Yes | Type of additional configuration data to send. |
| data | Object | Yes | Additional configuration data to send. |

#### deleteData21+

deleteData(dataType: DataType, data: Object): void

Applications can use this API to send removed configuration data to the picker component. DataType is used to distinguish the specific type of data sent. This method only supports the **SET_BADGE_CONFIGS** type.

**Atomic service API**: This API can be used in atomic services since API version 21.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| dataType | [DataType](#datatype) | Yes | Type of removal configuration data to send. |
| data | Object | Yes | Removal configuration data to send. |

#### setMaxSelected

setMaxSelected(maxSelected: MaxSelected): void

Sets the maximum number of images, videos, or images and videos that can be selected in real time.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| maxSelected | [MaxSelected](#maxselected) | Yes | Maximum number of media assets that can be selected at a time. |

#### setPhotoBrowserItem

setPhotoBrowserItem(uri: string, photoBrowserRange?: PhotoBrowserRange): void

Applications can use this API to switch the PhotoPickerComponent to the large image browsing mode to browse images; when already at the large image browsing mode, it switches the image being browsed.

When **PickerOptions.singleLineConfig** is configured as single-line mode, this API call will be invalid.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| uri | string | Yes | URI of the image for large image browsing. The application can specify only the images selected by the user. Specifying unselected images does not take effect. |
| photoBrowserRange | [PhotoBrowserRange](#photobrowserrange) | No | View range on the photo browser page. The value can be **ALL** or **SELECTED_ONLY**. The default value is **ALL**, which means to view all images and videos. |

#### exitPhotoBrowser13+

exitPhotoBrowser(): void

Exits the photo browser page.

When PickerOptions.singleLineConfig is configured as single-line mode, this API call will be invalid.

**Atomic service API**: This API can be used in atomic services since API version 13.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

#### setPhotoBrowserUIElementVisibility13+

setPhotoBrowserUIElementVisibility(elements: Array<PhotoBrowserUIElement>, isVisible: boolean): void

Applications can use this API to set whether other UI elements on the large image page, except the preview component, are visible. If not set, they are visible by default.

When PickerOptions.singleLineConfig is configured as single-line mode, this API call will be invalid.

**Atomic service API**: This API can be used in atomic services since API version 13.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| elements | Array<[PhotoBrowserUIElement](#photobrowseruielement13)> | Yes | Other UI elements on the photo browser page. |
| isVisible | boolean | Yes | Whether the specified elements are visible. **true**: visible; **false**: not visible. The default value is **false**. |

#### replacePhotoPickerPreview15+

replacePhotoPickerPreview(originalUri: string, newUri: string, callback: AsyncCallback<void>): void

Applications can use this API to replace the images selected by the user in the PhotoPickerComponent with the images edited and modified by the application later.

**Atomic service API**: This API can be used in atomic services since API version 15.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| originalUri | string | Yes | Original URI, that is, the URI to be replaced. |
| newUri | string | Yes | New URI, that is, the URI after replacement. The URI of the image or video that is expected to replace the one displayed by originalUri on the PhotoPickerComponent and is temporarily stored in the application sandbox. |
| callback | AsyncCallback<void> | Yes | Callback invoked when image replacement is complete. |

#### saveTrustedPhotoAssets15+

saveTrustedPhotoAssets(trustedUris: Array<string>, callback: AsyncCallback<Array<string>>, configs?: Array<photoAccessHelper.PhotoCreationConfig>, saveMode?: SaveMode): void

Applications can use this API to save the files corresponding to the URI list. When used, it is generally combined with the [replacePhotoPickerPreview](#replacephotopickerpreview15) API to save the application sandbox images/videos newUris after successful replacement display to the gallery.

**Atomic service API**: This API can be used in atomic services since API version 15.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| trustedUris | Array<string> | Yes | URI of the application sandbox image/video to be saved to the gallery. Generally, trustedUris comes from the newUri returned after [replacePhotoPickerPreview](#replacephotopickerpreview15) replacement display successful. |
| callback | AsyncCallback<Array<string>> | Yes | Callback invoked to return the URI corresponding to the newly generated media library file after saving. |
| configs | Array<[photoAccessHelper.PhotoCreationConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-i#photocreationconfig12)> | No | Configuration parameters corresponding to the original files. **NOTE** 1. If a **subtype** option is passed, the configuration does not take effect. Only **DEFAULT** images can be saved. By default, the values of **title**, **fileNameExtension**, and **photoType** of **mediaItem** corresponding to **trustedUris** are used, and the value of **subtype** is fixed to **DEFAULT**. 2. This parameter does not take effect when [SaveMode](#savemode15) is set to **OVERWRITE**. |
| saveMode | [SaveMode](#savemode15) | No | Mode for saving the files. By default, the **SAVE_AS** mode is used to save the files as new files. |

#### updatePickerOptions22+

updatePickerOptions(updateConfig: UpdatablePickerConfigs): Promise<void>

Applications use this API to update the attributes of the PhotoPickerComponent. This API uses a Promise to return the result asynchronously.

**Atomic service API**: This API can be used in atomic services since API version 22.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| updateConfig | [UpdatablePickerConfigs](#updatablepickerconfigs22) | Yes | Attribute of the image picker component supporting updates, which is a subset of [PickerOptions](#pickeroptions). |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

#### saveTrustedPhotoAssetsEx23+

saveTrustedPhotoAssetsEx(trustedUris: Array<string>,settings?: Array<photoAccessHelper.CreationSetting>, saveMode?: SaveMode): Promise<Array<string>>

Saves files in a URI list. This API uses a promise to return the result.

This API is usually used together with [replacePhotoPickerPreview](#replacephotopickerpreview15) to save the new images or videos in the application sandbox path to Gallery.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| trustedUris | Array<string> | Yes | URIs of the images or videos in the application sandbox path. **trustedUris** is usually the **newUri** of the images or videos in the application sandbox path that are successfully replaced by [replacePhotoPickerPreview](#replacephotopickerpreview15). |
| settings | Array<[photoAccessHelper.CreationSetting](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-i#creationsetting23)> | No | Configuration parameters corresponding to the original files. By default, the **title**, **fileNameExtension**, and **photoType** values of **mediaItem** corresponding to **trustedUris** are used. |
| saveMode | [SaveMode](#savemode15) | No | Mode for saving images or videos. By default, the **SAVE_AS** mode is used to save the files as new files. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<Array<string>> | Promise object that returns the URI array corresponding to the newly generated media library file after saving. |

#### setMovingPhotoState23+

setMovingPhotoState(movingPhotoState: photoAccessHelper.MovingPhotoBadgeStateType): Promise<void>

Sets the state of the moving photo on the photo browser page. This API uses a promise to return the result.

This parameter takes effect only on the photo browser page. **NOT_MOVING_PHOTO** cannot be set.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| movingPhotoState | [photoAccessHelper.MovingPhotoBadgeStateType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#movingphotobadgestatetype22) | Yes | Sets the state of the dynamic photo of the current large image. Only MOVING_PHOTO_ENABLED and MOVING_PHOTO_DISABLED can be set; NOT_MOVING_PHOTO is not supported. |

**Error codes**

For details about the error codes, see [Media Library Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-medialibrary).

| ID | Error Message |
| --- | --- |
| 23800151 | Scene parameters validate failed, possible causes: 1. An invalid enumeration value was passed. Only MOVING_PHOTO_ENABLED and MOVING_PHOTO_DISABLED are supported for configuration |
| 23800202 | Invalid call context. Possible causes: 1. The API is called outside the photo browsing scenario. 2. The API is called when isMovingPhotoBadgeShown is already set to true. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

#### completed

completed(): Promise<CompletedResult>

This API is used by an application to obtain the complete data after a selection operation is completed on the Picker page. The data can be used to restore the scene when the Picker is started next time.

**Since:** 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Return value**

| Type | Description |
| --- | --- |
| Promise<[CompletedResult](#completedresult)> | Promise used to return the information about the restored scene. |

#### BaseItemInfo

Represents basic image and video information.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| uri | string | No | Yes | URI of the image and video. Supported when [ItemType](#itemtype) is THUMBNAIL; otherwise, empty. **Note:** When the resource is of the burst photo type, only the cover resource of the burst group is returned. **Atomic service API**: This API can be used in atomic services since API version 12. |
| mimeType | string | No | Yes | mimeType of the image and video. Supported when [ItemType](#itemtype) is THUMBNAIL; otherwise, empty. Developers can determine the media type by the string prefix of mimeType: a prefix starting with 'image/' indicates an image, and a prefix starting with 'video/' indicates a video. For the specific determination method, see [Using the mimeType field to determine the resource type](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/medialibrary-asset-judgment-faq#identifying-asset-types-using-the-mimetype-field). **Atomic service API**: This API can be used in atomic services since API version 12. |
| width | number | No | Yes | Width of the image and video, in pixels (px). Supported when [ItemType](#itemtype) is THUMBNAIL; otherwise, empty. **Atomic service API**: This API can be used in atomic services since API version 12. |
| height | number | No | Yes | Height of the image and video, in pixels (px). Supported when [ItemType](#itemtype) is THUMBNAIL; otherwise, empty. **Atomic service API**: This API can be used in atomic services since API version 12. |
| size | number | No | Yes | Size of the image and video, in bytes. Supported when [ItemType](#itemtype) is THUMBNAIL; otherwise, empty. **Model restriction:** This API can only be used in the stage model. **Atomic service API**: This API can be used in atomic services since API version 12. |
| duration | number | No | Yes | Duration of the video, in milliseconds (ms). Before API version 23, the duration of a dynamic photo returns 0; since API version 23, it returns the duration of the video clip attached to the dynamic photo, and returns -1 in abnormal scenarios. Supported when [ItemType](#itemtype) is THUMBNAIL; otherwise, empty. **Atomic service API**: This API can be used in atomic services since API version 12. |
| photoSubType21+ | [photoAccessHelper.PhotoSubtype](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#photosubtype12) | No | Yes | Image type, including DEFAULT, MOVING_PHOTO, and BURST. Non-special image types default to DEFAULT (0). **Atomic service API**: This API can be used in atomic services since API version 21. |
| dynamicRangeType21+ | [photoAccessHelper.DynamicRangeType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#dynamicrangetype12) | No | Yes | Dynamic range model of the media file, including HDR and SDR. For a movingPhoto, it specifically refers to the dynamic range type of the cover image. **Atomic service API**: This API can be used in atomic services since API version 21. |
| orientation21+ | number | No | Yes | Orientation information of the image/video. 1. "TOP-left": the image is not rotated. 2. "TOP-right": mirrored and flipped horizontally. 3. "Bottom-right": the image is rotated by 180°. 4. "Bottom-left": mirrored and flipped vertically. 5. "Left-top": mirrored and flipped horizontally first, and then rotated clockwise by 270°. 6. "Right-top": rotated clockwise by 90°. 7. "Right-bottom": mirrored and flipped horizontally first, and then rotated clockwise by 90°. 8. "Left-bottom": rotated clockwise by 270°. For an image carrying mirror information, its width and height attributes remain consistent with the original image regardless of whether it is rotated; for an image without mirror information, its width and height attributes are updated to the result after rotation. **Atomic service API**: This API can be used in atomic services since API version 21. |
| movingPhotoBadgeState22+ | [photoAccessHelper.MovingPhotoBadgeStateType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#movingphotobadgestatetype22) | No | Yes | State of the dynamic photo. Supported when [ItemType](#itemtype) is THUMBNAIL; otherwise, empty. **Atomic service API**: This API can be used in atomic services since API version 22. |
| videoMode22+ | [photoAccessHelper.VideoMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#videomode22) | No | Yes | Log mode of the video file. **Atomic service API**: This API can be used in atomic services since API version 22. |

#### ItemInfo

It inherits from [BaseItemInfo](#baseiteminfo), adding the parameter **itemType**.

Represents basic image and video information.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| itemType | [ItemType](#itemtype) | No | Yes | Type of the item, which can be **THUMBNAIL** or **CAMERA**. |

#### PhotoBrowserInfo

Represents information about the photo browser page.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| animatorParams | [AnimatorParams](#animatorparams) | No | Yes | Animation for entering or exiting the photo browser page. |

#### AnimatorParams

Defines animation parameters for entering or exiting the photo browser page.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| duration | number | No | Yes | Animation effect duration, in milliseconds (ms), with a value range of [0, +∞). |
| curve | [Curve](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-curve#curve) \| [ICurve](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-curve#icurve9) \| string | No | Yes | Animation curve. |

#### MaxSelected

Represents the maximum number of media assets that can be selected at a time.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| data | Map<[MaxCountType](#maxcounttype), number> | No | Yes | Maximum number of media assets (images, videos, or both) that can be selected at a time. |

#### SingleLineConfig20+

Represents the single-line display mode. In single-line mode, the component does not provide functions for viewing a larger image. The component does not support callbacks related to large images, and the PickerController does not support APIs related to large images, making API calls ineffective.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| itemDisplayRatio | [ItemDisplayRatio](#itemdisplayratio20) | No | Yes | Aspect ratio for grid display. Both 1:1 and the original image aspect ratio are supported. The default value is 1:1. |
| itemBorderRadius | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) \| [BorderRadiuses](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#borderradiuses9) \| [LocalizedBorderRadiuses](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#localizedborderradiuses12) | No | Yes | Rounded corner radius for grid items. |
| itemGap | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | Yes | Spacing between grid items. |

#### BadgeConfig21+

Describes the badge configuration.

**Atomic service API**: This API can be used in atomic services since API version 21.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| badgeType | [BadgeType](#badgetype21) | No | Yes | Badge type. |
| uris | Array<string> | No | Yes | URI data for displaying the badge. |

#### ClickResult23+

Sets whether the asset with the specified URI is selected.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| uri | string | No | No | URI of the media asset. |
| isSelected | boolean | No | No | Sets whether the specified media asset is selected. The value **true** indicates that the asset is selected, and **false** indicates the opposite. |

#### PreselectedInfo21+

The preselected files and the sequence numbers of the PhotoPickerComponent corresponding to the files.

**Atomic service API**: This API can be used in atomic services since API version 21.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| uri | string | No | No | URI of the selected media file. |
| preselectablePickerIndex | number | No | Yes | Restricts automatic selection to the PhotoPickerComponent with the specified index. The value defaults to -1, which supports automatic selection in a PhotoPickerComponent with any index. |

#### UpdatablePickerConfigs22+

The attributes of the image picker component supporting updates, which are a subset of [PickerOptions](#pickeroptions).

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| mimeType | [photoAccessHelper.PhotoViewMIMETypes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#photoviewmimetypes) | No | Yes | Selectable media file type. If this parameter is not set, the default value is the image and video types. **Note:** When the mimeTypeFilter parameter is configured, the mimeType configuration automatically becomes invalid. **Atomic service API:** This API can be used in atomic services since API version 22. |
| mimeTypeFilter | [photoAccessHelper.MimeTypeFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-class#mimetypefilter19) | No | Yes | Filtering configuration of the file type. Multiple types can be specified for filtering. - When the mimeTypeFilter parameter is configured, the mimeType configuration automatically becomes invalid. - When this parameter is configured, only the media files corresponding to the configured filter types are displayed. It is recommended to prompt the user that only images/videos of the specified types can be selected. **Atomic service API:** This API can be used in atomic services since API version 22. |
| maxSelectNumber | number | No | Yes | Maximum number of media files that can be selected (unit: count). The value range is [0, 500]. If this parameter is not set, the default value is 50. **Atomic service API:** This API can be used in atomic services since API version 22. |
| maxPhotoSelectNumber | number | No | Yes | Maximum number of images that can be selected (unit: count). The value range is [0, 500], and it is limited by the maximum total selection count. The default value is 500. **Atomic service API:** This API can be used in atomic services since API version 22. |
| maxVideoSelectNumber | number | No | Yes | Maximum number of videos that can be selected (unit: count). The value range is [0, 500], and it is limited by the maximum total selection count of all media files in the system. The default value is 500. **Atomic service API:** This API can be used in atomic services since API version 22. |
| selectMode | [SelectMode](#selectmode) | No | Yes | Selection mode of the image picker component. It includes multi-select and single-select. The default value is multi-select. **Atomic service API:** This API can be used in atomic services since API version 22. |
| singleSelectionMode | [photoAccessHelper.SingleSelectionMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#singleselectionmode18) | No | Yes | Single selection mode. The default value is **SingleSelectionMode.BROWSER_MODE**. **Atomic service API:** This API can be used in atomic services since API version 22. |
| isRepeatSelectSupported | boolean | No | Yes | Whether repeated selection of a single image is supported. true indicates supported, and false indicates not supported. If this parameter is not set, the default value is false. **Atomic service API:** This API can be used in atomic services since API version 22. |
| preselectedUris | Array<string> | No | Yes | URI list of preselected images. The array length is jointly limited by [BaseSelectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-class#baseselectoptions).maxSelectNumber, [BaseSelectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-class#photoselectoptions).maxPhotoSelectNumber, and [BaseSelectOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-class#photoselectoptions).maxVideoSelectNumber. The value range is [0, 500], and the default value is 50. Otherwise, the excess part does not take effect. If this parameter is not configured, no image is preselected by default. **Atomic service API:** This API can be used in atomic services since API version 22. |
| checkBoxColor | string | No | Yes | Background color of the checkbox. The format is an 8-digit hexadecimal color code. **Atomic service API:** This API can be used in atomic services since API version 22. |
| backgroundColor | string | No | Yes | Background color of the grid page of the image picker component. The format is an 8-digit hexadecimal color code. The first 2 digits indicate the alpha, and the last 6 digits indicate the RGB color value. Example: '#FFFFFFFF' indicates a white opaque background. **Atomic service API:** This API can be used in atomic services since API version 22. |
| checkboxTextColor | string | No | Yes | Text color in the checkbox. The format is an 8-digit hexadecimal color code. **Atomic service API:** This API can be used in atomic services since API version 22. |
| photoBrowserBackgroundColorMode | [PickerColorMode](#pickercolormode) | No | Yes | Background color of the large image. It includes following the system, light mode, and dark mode. The default value is following the system. **Atomic service API:** This API can be used in atomic services since API version 22. |
| uiComponentColorMode | [PickerColorMode](#pickercolormode) | No | Yes | Color mode of the Picker UI component. The light/dark color style of components other than the background color in the grid interface of the image picker component, including the search box, camera entry, safe gallery usage prompt component, recommendation bubble, and other components. It is generally used together with backgroundColor. The default value is PickerColorMode.AUTO, which follows the system light/dark switch. When this attribute is set to PickerColorMode.LIGHT, it is generally not used with a dark backgroundColor. When it is set to PickerColorMode.DARK, it is not used with a light backgroundColor, to avoid the problem that the component background or text cannot be seen clearly. **Atomic service API:** This API can be used in atomic services since API version 22. |
| isSlidingSupported23+ | boolean | No | Yes | Whether to block the scrolling of the image picker component. true indicates that the scrolling event is not blocked and the component responds to user scrolling. false indicates that the scrolling event is blocked and the component does not respond to user scrolling. The default value is true. **Note:** When isSlidingSupported is set to false, grid thumbnails will not respond to user clicks to view the large image, and large image browsing related callbacks such as onEnterPhotoBrowser will not be triggered. **Model restriction:** This API can only be used in the Stage model. **Atomic service API:** This API can be used in atomic services since API version 23. |
| edgeEffect23+ | [EdgeEffect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#edgeeffect) | No | Yes | Sliding effect when the grid page of the image picker component slides to the edge. The default value is [EdgeEffect.Spring](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#edgeeffect). **Model restriction:** This API can only be used in the Stage model. **Atomic service API:** This API can be used in atomic services since API version 23. |
| appAlbumFilters23+ | Array<string> | No | Yes | Displays only the album content corresponding to the specified bundle name. **Model restriction:** This API can only be used in the Stage model. **Atomic service API:** This API can be used in atomic services since API version 23. |
| autoPlayScenes23+ | Array<[photoAccessHelper.AutoPlayScene](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-class#autoplayscene23)> | No | Yes | Sets the scenarios for automatic playback of dynamic photos. A maximum of 2 automatic playback scenarios can be configured. If more are configured, only the first 2 take effect and the excess ones are automatically ignored. **Model restriction:** This API can only be used in the Stage model. **Atomic service API:** This API can be used in atomic services since API version 23. |
| backgroundOpacity24+ | number | No | Yes | Supports configuring the background opacity of the image picker component. The value range is [0, 1], where 0 indicates fully transparent and 1 indicates fully opaque. **Model restriction:** This API can only be used in the Stage model. **Atomic service API:** This API can be used in atomic services since API version 24. |
| gridMargin | [Margin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#margin) | No | Yes | Margin of the component grid. **Since:** 26.0.0 **Model restriction**: This API can be used only in the stage model. **Atomic service API**: This API can be used in atomic services since API version 26.0.0. |
| photoBrowserMargin | [Margin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#margin) | No | Yes | Margin of the component large image. **Since:** 26.0.0 **Model restriction**: This API can be used only in the stage model. **Atomic service API**: This API can be used in atomic services since API version 26.0.0. |

#### PickerError23+

The API name, error code, and error description returned when an error occurs using the image picker component.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| functionName | string | No | No | Function name of the error. |
| errorCode | number | No | No | Error code. |
| message | string | No | No | Error message. |

#### CompletedResult

Defines the information about the Picker's state from the last exit.

**Since:** 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| photoUris | Array<string> | No | No | URI of the selected image or video. The URI array can be used only by calling **photoAccessHelper.getAssets** in temporary authorization mode. |
| contextRecoveryInfo | [photoAccessHelper.ContextRecoveryInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-class#contextrecoveryinfo21) | No | No | Context information about the exit state of the PhotoPickerComponent. |
| movingPhotoBadgeStates | Array<[photoAccessHelper.MovingPhotoBadgeStateType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#movingphotobadgestatetype22)> | No | No | Moving photo badge states of the selected media files. When **isMovingPhotoBadgeShown** is set to **true**, **movingPhotoBadgeStates** contains the moving photo status. Otherwise, the value is empty. |

#### UnselectableItemInfo

Details of the clicked image that cannot be selected.

**Since:** 26.0.1

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| mimeType | string | No | Yes | Type of the file. |
| photoSubType | [photoAccessHelper.PhotoSubtype](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#photosubtype12) | No | Yes | Subtype of the image resource. |

#### UnselectableItemInfo

Details of the clicked unselectable image.

**Since:** 26.0.1

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.1.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| mimeType | string | No | Yes | Type of the file. |
| photoSubType | [photoAccessHelper.PhotoSubtype](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#photosubtype12) | No | Yes | Subtype of the image resource. |

#### DataType

Enumerates the types of data sent from **PickerController** to the **PhotoPickerComponent**.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Value | Description |
| --- | --- | --- |
| SET_SELECTED_URIS | 1 | Sends the selected data list to notify the PhotoPickerComponent to refresh the check state. A string array type needs to be passed in. For example, after an application deletes an image on its own page, it needs to send the remaining selected data list to the PhotoPickerComponent through the setData API, thereby triggering the PhotoPickerComponent to refresh the checkbox state correctly. **Atomic service API:** Since API version 12, this API can be used in atomic services. |
| SET_ALBUM_URI | 2 | Sends the selected album to notify the PhotoPickerComponent to refresh the album. A string type needs to be passed in. For example, after an application selects an album on its own page, it needs to send the selected album URI to the PhotoPickerComponent through the setData API, thereby triggering the PhotoPickerComponent to refresh the album data. **Atomic service API:** Since API version 12, this API can be used in atomic services. |
| SET_SELECTED_INFO21+ | 3 | Sends the selected file URI and the selected PhotoPickerComponent index. When the PhotoPickerComponent index matches the PhotoPickerComponent index in the parameter, the selected file can be automatically selected in the current PhotoPickerComponent. **Atomic service API:** Since API version 21, this API can be used in atomic services. |
| SET_BADGE_CONFIGS21+ | 4 | Sends the configuration for displaying badges. The type is [BadgeConfig](#badgeconfig21), which includes the badge type and the data list of the corresponding file URIs. After configuration, the corresponding files display badges of the configured type. **Atomic service API:** Since API version 21, this API can be used in atomic services. |
| SET_ITEM_CLICK_RESULT23+ | 5 | Sends the result after clicking. The type is [ClickResult](#clickresult23). **Model restriction:** This API can only be used in the Stage model. **Atomic service API:** Since API version 23, this API can be used in atomic services. |

#### ItemType

Enumerates the types of the item clicked.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Value | Description |
| --- | --- | --- |
| THUMBNAIL | 0 | Image or video (thumbnail). |
| CAMERA | 1 | Camera item. |

#### ClickType

Enumerates the click operation types.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Value | Description |
| --- | --- | --- |
| SELECTED | 0 | Select (select an image or click a camera item). |
| DESELECTED | 1 | Deselect (deselect an image). |

#### PickerOrientation

Enumerates the sliding preview directions of the Picker grid page.

Since API version 20, this capability supports configuration. In API versions 12 to 19, the setting does not take effect and defaults to the vertical direction.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Value | Description |
| --- | --- | --- |
| VERTICAL | 0 | Vertical direction. |
| HORIZONTAL | 1 | Horizontal direction. |

#### SelectMode

Enumerates the selection modes.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Value | Description |
| --- | --- | --- |
| SINGLE_SELECT | 0 | Single-select mode. The user can select only one image or video. |
| MULTI_SELECT | 1 | Multi-select mode. The user can select multiple images and videos at the same time. |

#### PickerColorMode

Enumerates the Picker color modes.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability:** SystemCapability.FileManagement.PhotoAccessHelper.Core.

| Name | Value | Description |
| --- | --- | --- |
| AUTO | 0 | Same with the system. |
| LIGHT | 1 | Light mode. |
| DARK | 2 | Dark mode. |

#### ReminderMode

Enumerates the types of the reminder when the number of selected items reaches the maximum.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Value | Description |
| --- | --- | --- |
| NONE | 0 | No reminder. |
| TOAST | 1 | Displays a toast message. After the selection reaches the maximum count, a toast message is displayed to inform the user that the maximum number of selections has been reached. |
| MASK | 2 | Mask prompt. |

#### MaxCountType

Enumerates the types of the maximum count.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Value | Description |
| --- | --- | --- |
| TOTAL_MAX_COUNT | 0 | Total number of media assets (images and videos) that can be selected. |
| PHOTO_MAX_COUNT | 1 | Total number of images that can be selected. The value cannot be greater than **Total_MAX_Count**. |
| VIDEO_MAX_COUNT | 2 | Total number of videos that can be selected. The value cannot be greater than **Total_MAX_Count**. |

#### PhotoBrowserRange

Enumerates the view range on the photo browser page.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Value | Description |
| --- | --- | --- |
| ALL | 0 | View all images and videos. |
| SELECTED_ONLY | 1 | Only browse the images and videos selected by the user, and cannot switch to unselected content. |

#### PhotoBrowserUIElement13+

Represents other UI elements except the image preview component on the photo browser page.

**Atomic service API**: This API can be used in atomic services since API version 13.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Value | Description |
| --- | --- | --- |
| CHECKBOX | 0 | Check box on the photo browser page. |
| BACK_BUTTON | 1 | **Back** button on the photo browser page. |

#### SaveMode15+

Enumerates the modes for saving images or videos.

**Atomic service API**: This API can be used in atomic services since API version 15.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Value | Description |
| --- | --- | --- |
| SAVE_AS | 0 | Saves the image or video as a new one. |
| OVERWRITE | 1 | Replaces the original image or video. After the replacements, you can roll back the saved content in Gallery to restore the original image or video. |

#### BadgeType21+

Enumerates the badge types.

**Atomic service API**: This API can be used in atomic services since API version 21.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Value | Description |
| --- | --- | --- |
| BADGE_UPLOADED | 0 | Uploaded. |

#### VideoPlayerState14+

Enumerates the video playback states.

**Atomic service API**: This API can be used in atomic services since API version 14.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Value | Description |
| --- | --- | --- |
| PLAYING | 0 | The video is being played. |
| PAUSED | 1 | Video playback is paused. |
| STOPPED | 2 | Video playback is stopped. |
| SEEK_START | 3 | Started dragging the progress bar. |
| SEEK_FINISH | 4 | Finished dragging the progress bar. |

#### ItemDisplayRatio20+

Enumerates the aspect ratios for grid display in single-line display mode.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Value | Description |
| --- | --- | --- |
| SQUARE_RATIO | 0 | 1:1 ratio. |
| ORIGINAL_SIZE_RATIO | 1 | Original image aspect ratio. |

#### Example 1: Using the PhotoPickerComponent Component

```
// xxx.ets
// Since API version 23, you are advised to import required modules from '@kit.MediaLibraryKit'.
// In versions earlier than API version 23, you need to import the required modules separately.
// import { PhotoPickerComponent, PickerController, PickerOptions, DataType, BaseItemInfo, ItemInfo, PhotoBrowserInfo, ItemType, ClickType, MaxCountType, PhotoBrowserRange, PhotoBrowserUIElement, ItemsDeletedCallback, ExceedMaxSelectedCallback, CurrentAlbumDeletedCallback, videoPlayStateChangedCallback, VideoPlayerState } from '@ohos.file.PhotoPickerComponent';
// import { photoAccessHelper } from '@ohos.file.photoAccessHelper';
import {
  PhotoPickerComponent,
  PickerController,
  PickerOptions,
  DataType,
  BaseItemInfo,
  ItemInfo,
  PhotoBrowserInfo,
  ItemType,
  ClickType,
  MaxCountType,
  PhotoBrowserRange,
  PhotoBrowserUIElement,
  ItemsDeletedCallback,
  ExceedMaxSelectedCallback,
  CurrentAlbumDeletedCallback,
  videoPlayStateChangedCallback,
  VideoPlayerState,
  photoAccessHelper
} from '@kit.MediaLibraryKit';
import { dataSharePredicates } from '@kit.ArkData';
import { common } from '@kit.AbilityKit';

@Entry
@Component
struct PickerDemo {
  pickerOptions: PickerOptions = new PickerOptions();
  @State pickerController: PickerController = new PickerController();
  @State selectUris: string[] = [];
  @State currentUri: string = '';
  @State isBrowserShow: boolean = false;
  private selectedItemsDeletedCallback: ItemsDeletedCallback =
    (baseItemInfos: Array<BaseItemInfo>) => this.onSelectedItemsDeleted(baseItemInfos);
  private exceedMaxSelectedCallback: ExceedMaxSelectedCallback =
    (exceedMaxCountType: MaxCountType) => this.onExceedMaxSelected(exceedMaxCountType);
  private currentAlbumDeletedCallback: CurrentAlbumDeletedCallback = () => this.onCurrentAlbumDeleted();
  private videoPlayStateChangedCallback: videoPlayStateChangedCallback =
    (state: VideoPlayerState) => this.videoPlayStateChanged(state);
  private thumbnail: PixelMap[] = [];
  private assets: photoAccessHelper.PhotoAsset[] = [];

  aboutToAppear() {
    this.pickerOptions.MIMEType = photoAccessHelper.PhotoViewMIMETypes.IMAGE_VIDEO_TYPE;
    this.pickerOptions.maxSelectNumber = 5;
    this.pickerOptions.isSearchSupported = false;
    this.pickerOptions.isPhotoTakingSupported = false;
    this.pickerOptions.photoBrowserCheckboxPosition = [0.5, 0.5];
    // Other attributes
  }

  private onSelect(uri: string): void {
    // Add
    if (uri) {
      this.selectUris.push(uri);
    }
  }

  private onDeselect(uri: string): void {
    // Remove
    if (uri) {
      this.selectUris = this.selectUris.filter((item: string) => {
        return item != uri;
      })
    }
  }

  private onItemClicked(itemInfo: ItemInfo, clickType: ClickType): boolean {
    if (!itemInfo) {
      return false;
    }
    let type: ItemType | undefined = itemInfo.itemType;
    let uri: string | undefined = itemInfo.uri;
    if (type === ItemType.CAMERA) {
      // Click a camera item.
      return true; // If true is returned, the system camera is started. If false is returned, the app processes its services.
    } else {
      if (clickType === ClickType.SELECTED) {
        // The application performs its own service logic (not time-consuming operations, such as opening a large file using openSync).
        if (uri) {
          this.selectUris.push(uri);
          this.pickerOptions.preselectedUris = [...this.selectUris];
        }
        return true; // If true is returned, the check box is selected. Otherwise, the check box is not selected.
      } else {
        if (uri) {
          this.selectUris = this.selectUris.filter((item: string) => {
            return item != uri;
          });
          this.pickerOptions.preselectedUris = [...this.selectUris];
        }
      }
      return true;
    }
  }

  private onEnterPhotoBrowser(photoBrowserInfo: PhotoBrowserInfo): boolean {
    // Callback to be invoked when the photo browser page is displayed.
    this.isBrowserShow = true;
    return true;
  }

  private onExitPhotoBrowser(photoBrowserInfo: PhotoBrowserInfo): boolean {
    // Callback to be invoked when the photo browser page is closed.
    this.isBrowserShow = false;
    return true;
  }

  private onPickerControllerReady(): void {
    // After the callback is called, pickerController APIs can be called to send data to Picker. Before the callback is called, pickerController APIs do not take effect.
    let elements: number[] = [PhotoBrowserUIElement.BACK_BUTTON];
    this.pickerController.setPhotoBrowserUIElementVisibility(elements, false); // Hide the Back button on the photo browser page.
  }

  private onPhotoBrowserChanged(browserItemInfo: BaseItemInfo): boolean {
    // Callback to be invoked when the photo browser is swiped left or right.
    this.currentUri = browserItemInfo.uri ?? '';
    return true;
  }

  private onSelectedItemsDeleted(baseItemInfos: Array<BaseItemInfo>): void {
    // Callback to be invoked when the selected image is deleted.
  }

  private onExceedMaxSelected(exceedMaxCountType: MaxCountType): void {
    // Callback to be invoked when the number of selected items exceeds the maximum.
  }

  private onCurrentAlbumDeleted(): void {
    // Callback to be invoked when the current album is deleted.
  }

  private videoPlayStateChanged(state: VideoPlayerState): void {
    // Called when the video playback state changes.
  }

  build() {
    Flex({
      direction: FlexDirection.Column,
      justifyContent: FlexAlign.Center,
      alignItems: ItemAlign.Center
    }) {
      Column() {
        if (this.isBrowserShow) {
          // Back button of the application on the photo browser page.
          Row() {
            Button('exit large image').width('33%').height('8%').onClick(() => {
              this.pickerController.exitPhotoBrowser();
            })
          }.margin({ bottom: 20 })
        }

        PhotoPickerComponent({
          pickerOptions: this.pickerOptions,
          onSelect: (uri: string): void => this.onSelect(uri),
          onDeselect: (uri: string): void => this.onDeselect(uri),
          onItemClicked: (itemInfo: ItemInfo, clickType: ClickType): boolean => this.onItemClicked(itemInfo,
            clickType), // This API can replace the preceding two APIs.
          onEnterPhotoBrowser: (photoBrowserInfo: PhotoBrowserInfo): boolean => this.onEnterPhotoBrowser(photoBrowserInfo),
          onExitPhotoBrowser: (photoBrowserInfo: PhotoBrowserInfo): boolean => this.onExitPhotoBrowser(photoBrowserInfo),
          onPickerControllerReady: (): void => this.onPickerControllerReady(),
          onPhotoBrowserChanged: (browserItemInfo: BaseItemInfo): boolean => this.onPhotoBrowserChanged(browserItemInfo),
          onSelectedItemsDeleted: this.selectedItemsDeletedCallback,
          onExceedMaxSelected: this.exceedMaxSelectedCallback,
          onCurrentAlbumDeleted: this.currentAlbumDeletedCallback,
          onVideoPlayStateChanged: this.videoPlayStateChangedCallback,
          pickerController: this.pickerController,
        }).height('60%').width('100%')

        // Simulate the selection bar at the bottom of the application.
        if (this.isBrowserShow) {
          Row() {
            ForEach(this.assets, (asset: photoAccessHelper.PhotoAsset, index) => {
              if (asset.uri === this.currentUri) {
                Image(this.thumbnail[index])
                  .height('10%')
                  .width('10%')
                  .onClick(() => {
                  })
                  .borderWidth(1)
                  .borderColor('red')
              } else {
                Image(this.thumbnail[index]).height('10%').width('10%').onClick(() => {
                  this.pickerController.setData(DataType.SET_SELECTED_URIS, this.selectUris);
                  this.pickerController.setPhotoBrowserItem(asset.uri, PhotoBrowserRange.ALL);
                })
              }
            }, (asset: photoAccessHelper.PhotoAsset) => JSON.stringify(asset.uri))
          }
        } else {
          Button('Preview').width('33%').height('5%').onClick(async () => {
            if (this.selectUris.length > 0) {
              this.thumbnail = [];
              this.assets = [];
              for (let selectUri of this.selectUris) {
                let predicates: dataSharePredicates.DataSharePredicates = new dataSharePredicates.DataSharePredicates();
                predicates.equalTo(photoAccessHelper.PhotoKeys.URI, selectUri);
                let fetchOptions: photoAccessHelper.FetchOptions = {
                  fetchColumns: [],
                  predicates: predicates
                };
                let context: Context = this.getUIContext().getHostContext() as common.UIAbilityContext;
                let photoHelper = photoAccessHelper.getPhotoAccessHelper(context);
                let fetchResult: photoAccessHelper.FetchResult<photoAccessHelper.PhotoAsset> =
                  await photoHelper.getAssets(fetchOptions);
                let asset = await fetchResult.getFirstObject()
                this.assets.push(asset);
                this.thumbnail.push(await asset.getThumbnail())
              }
              this.pickerController.setPhotoBrowserItem(this.selectUris[0], PhotoBrowserRange.SELECTED_ONLY);
            }
          })
        }
      }
    }
  }
}
```

#### Example 2: Using PhotoPickerComponent to Implement the Drawer Component Effect

Since API version 23, you can use the **isSlidingSupported** callback of [PickerOptions](#pickeroptions) and the **onScrollStopAtStart** and **onScrollStopAtEnd** callbacks of [PhotoPickerComponent](#photopickercomponent) to implement the drawer effect.

```
// xxx.ets
import { display } from '@kit.ArkUI';
import { PhotoPickerComponent, PickerController, PickerOptions } from '@kit.MediaLibraryKit';

const enum DrawerState {
  // Expanded state.
  EXPANDING,
  // Collapsed state.
  COLLAPSING,
  // Sliding state.
  SLIDING
}

@Entry
@Component
struct Drawer {
  @State pickerController: PickerController = new PickerController();
  private pickerOptions: PickerOptions = new PickerOptions();
  // Screen height, in vp.
  @State screenHeight: number = 0;
  // Drawer height, in vp.
  @State drawerHeight: number = 0;
  // Drawer offset, in vp.
  @State offsetY: number = 0;
  // Whether the drawer is expanded.
  @State isExpanded: boolean = false;
  // Start position of dragging, in vp.
  private startY: number = 0;
  // Current dragging offset, in vp.
  private currentOffset: number = 0;
  // Percentage of the custom drawer height to the entire screen.
  private drawerRatio: number = 0.8;
  // Percentage of the custom drawer to be hidden during initialization.
  private hideRatio: number = 0.8;
  // Initialize the drawer to the collapsed state.
  private drawerState: DrawerState = DrawerState.COLLAPSING;
  // Gesture response threshold, which is used to determine whether the gesture is downward.
  private pullingDownThreshold: number = -5;

  aboutToAppear(): void {
    // Obtain the display height.
    let displayInfo = display.getDefaultDisplaySync();
    this.screenHeight = displayInfo.height / displayInfo.densityPixels;
    // Obtain the drawer height. In this example, the height is 0.8 times the display height, which can be customized.
    this.drawerHeight = this.screenHeight * this.drawerRatio;
    // Initially, the drawer is at the bottom and fully hidden. In this example, 80% of the drawer height is hidden.
    this.offsetY = this.drawerHeight * this.hideRatio;
    // The Picker does not support sliding during initialization.
    this.pickerOptions.isSlidingSupported = false;
    // No edge effect.
    this.pickerOptions.edgeEffect = EdgeEffect.None;
    // The search box is not displayed.
    this.pickerOptions.isSearchSupported = false;
  }

  private async scrollStopAtStart() {
    // Change the state to expanded and disable the grid sliding.
    this.drawerState = DrawerState.EXPANDING;
    await this.pickerController.updatePickerOptions({
      isSlidingSupported: false
    })
  }

  private toggleDrawer() {
    if (this.isExpanded) {
      this.hideDrawer();
    } else {
      this.showDrawer();
    }
  }

  private hideDrawer() {
    this.getUIContext()?.animateTo({
      duration: 300,
      curve: Curve.EaseOut,
      onFinish: () => {
        this.isExpanded = false;
      }
    }, () => {
      this.drawerState = DrawerState.COLLAPSING;
      this.offsetY = this.drawerHeight * 0.8;
    })
  }

  private showDrawer() {
    this.getUIContext()?.animateTo({
      duration: 300,
      curve: Curve.EaseOut,
      onFinish: () => {
        this.isExpanded = true;
      }
    }, () => {
      this.drawerState = DrawerState.EXPANDING;
      this.offsetY = 0;
    })
  }

  build() {
    RelativeContainer() {
      // Main content area.
      Column() {
        Text('Main page content')
          .fontSize(24)
          .fontWeight(FontWeight.Bold)
          .margin({ bottom: 20 })

        Text('This is a bottom drawer effect implemented using RelativeContainer.')
          .fontSize(16)
          .fontColor('#666')
          .margin({ bottom: 30 })
          .textAlign(TextAlign.Center)
          .width('80%')

        Button(this.isExpanded? 'Collapse drawer' : 'Expand drawer')
          .onClick(() => {
            this.toggleDrawer();
          })
      }
      .width('100%')
      .padding(20)
      .alignItems(HorizontalAlign.Center)
      .backgroundColor('#f5f5f5')
      .borderRadius(10)
      .alignRules({
        top: { anchor: '__container__', align: VerticalAlign.Top },
        left: { anchor: '__container__', align: HorizontalAlign.Start },
        right: { anchor: '__container__', align: HorizontalAlign.End },
      })
      .height('100%')

      if (this.isExpanded) {
        Column()
          .width('100%')
          .height('100%')
          .backgroundColor('#80000000')
          .alignRules({
            top: { anchor: '__container__', align: VerticalAlign.Top },
            left: { anchor: '__container__', align: HorizontalAlign.Start },
            right: { anchor: '__container__', align: HorizontalAlign.End },
            bottom: { anchor: '__container__', align: VerticalAlign.Bottom },
          })
          .onClick(() => {
            this.hideDrawer();
          })
      }

      Column() {
        Row()
          .width(50)
          .height(5)
          .backgroundColor('#CCC')
          .borderRadius(3)
          .margin({ top: 12, bottom: 8 })

        Text ('Drawer menu')
          .fontSize(18)
          .fontWeight(FontWeight.Medium)
          .margin({ bottom: 10 })

        Divider()
          .width('90%')
          .margin({ bottom: 10 })

        PhotoPickerComponent({
          pickerOptions: this.pickerOptions,
          pickerController: this.pickerController,
          onScrollStopAtStart: this.scrollStopAtStart
        })
          .layoutWeight(1)
          .width('100%')
      }
      .width('100%')
      .height(this.drawerHeight)
      .backgroundColor(Color.White)
      .borderRadius({ topLeft: 20, topRight: 20 })
      .shadow({ radius: 10, color: '#33000000' })
      .alignRules({
        left: { anchor: '__container__', align: HorizontalAlign.Start },
        right: { anchor: '__container__', align: HorizontalAlign.End },
        bottom: { anchor: '__container__', align: VerticalAlign.Bottom },
      })
      .translate({ y: this.offsetY })
      .gesture(
        PanGesture({ direction: PanDirection.Vertical })
        // Record the position where the drawer starts to be dragged.
          .onActionStart((event: GestureEvent) => {
            this.startY = event.fingerList[0].globalY || 0;
            this.currentOffset = this.offsetY;
          })
          .onActionUpdate(async (event: GestureEvent) => {
            // If the drawer is in the Picker sliding state, do not change the drawer height and return directly.
            if (this.drawerState === DrawerState.SLIDING) {
              return;
            }
            // If the drawer is expanded or collapsed, use gestures to further change the drawer state.
            // Calculate the moving distance.
            const deltaY = event.fingerList[0].globalY - this.startY || 0;
            // When the drawer is expanded and the user swipes down, enable the grid sliding function and switch the drawer state to the sliding state.
            if (this.drawerState === DrawerState.EXPANDING && deltaY < this.pullingDownThreshold) {
              await this.pickerController.updatePickerOptions({
                isSlidingSupported: true
              })
              this.drawerState = DrawerState.SLIDING;
            }
            let newOffset = this.currentOffset + deltaY;
            if (newOffset < 0) {
              newOffset = 0;
            }
            this.offsetY = newOffset;
          })
          .onActionEnd(() => {
            // When the gesture ends, the drawer is automatically expanded or collapsed based on the position.
            if (this.offsetY > this.drawerHeight / 2) {
              // If the sliding distance exceeds half of the drawer height, the drawer is collapsed.
              this.hideDrawer();
            } else {
              // If the sliding distance is less than half of the drawer height, the drawer is expanded.
              this.showDrawer();
            }
          })
      )
    }
    .width('100%')
    .height('100%')
    .backgroundColor('#E0E0E0')
  }
}
```
