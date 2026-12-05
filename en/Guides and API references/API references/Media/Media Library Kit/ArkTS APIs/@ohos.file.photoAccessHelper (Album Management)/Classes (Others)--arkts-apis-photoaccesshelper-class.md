---
title: "Classes (Others)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-class
fileName: arkts-apis-photoaccesshelper-class
lang: en
section: "Guides and API references > API references > Media > Media Library Kit > ArkTS APIs > @ohos.file.photoAccessHelper (Album Management)"
updated: "2026-12-02 11:54:18"
---
# Classes (Others)

The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### RecommendationOptions11+

Defines the image recommendation options. This method is used to display images on the photo picker page based on the recommendation policy. The image recommendation feature depends on the image data analysis capability, which varies with devices.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| recommendationType | [RecommendationType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#recommendationtype11) | No | Yes | Type of the recommended image. Set this parameter if you want to recommend images based on the enumerated value. If this parameter is not set, images will not be recommended based on the enumerated value. **Note:** If [textContextInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-i#textcontextinfo12) is also configured, this parameter does not take effect. **Atomic service API:** This API can be used in atomic services since API version 11. |
| textContextInfo12+ | [TextContextInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-i#textcontextinfo12) | No | Yes | Text based on which images are recommended. Set this parameter if you want to recommend images based on text information. If both **textContextInfo** and [RecommendationOptions](#recommendationoptions11).recommendationType are configured, only textContextInfo takes effect. If **textContextInfo** is not configured, images will not be recommended based on text information. **Atomic service API:** This API can be used in atomic services since API version 12. |

#### BaseSelectOptions

Defines the basic options for selecting media files from Gallery, which is used to configure parameters of the photo picker. This method is applicable to scenarios where images or videos need to be selected, such as social sharing, media management, and profile picture.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| MIMEType | [PhotoViewMIMETypes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#photoviewmimetypes) | No | Yes | Available media file types. **IMAGE_VIDEO_TYPE** is used by default. **Note:** The configuration of this parameter is ignored when [BaseSelectOptions](#baseselectoptions).mimeTypeFilter, [BaseSelectOptions](#baseselectoptions).combinedMediaTypeFilter, [BaseSelectOptions](#baseselectoptions).photoViewMimeTypeFileSizeFilters, or [BaseSelectOptions](#baseselectoptions).assetFilter is configured. **Atomic service API:** This API can be used in atomic services since API version 11. |
| maxSelectNumber | number | No | Yes | Maximum number of media files that can be selected. The value range is [1, 500]. If this parameter is not set, the default value **50** is used. This parameter specifies the length of the [BaseSelectOptions](#baseselectoptions).preselectedUris array and the values of [PhotoSelectOptions](#photoselectoptions).maxPhotoSelectNumber and [PhotoSelectOptions](#photoselectoptions).maxVideoSelectNumber. **Atomic service API:** This API can be used in atomic services since API version 11. |
| isPhotoTakingSupported11+ | boolean | No | Yes | Whether photo taking is supported. **true** if supported, **false** otherwise. The default value is **true**. **Atomic service API**: This API can be used in atomic services since API version 11. |
| isSearchSupported11+ | boolean | No | Yes | Whether the image is searchable. **true** if searchable, and **false** otherwise. The default value is **true**. **Atomic service API:** This API can be used in atomic services since API version 11. **Device behavior differences:** Since API version 26.0.1, the **select** method is supported on cars, but the **isSearchSupported** attribute is not. Therefore, this attribute does not take effect on cars. |
| recommendationOptions11+ | [RecommendationOptions](#recommendationoptions11) | No | Yes | Image recommendation parameters. Set this parameter if you want to recommend images based on the image data analysis result. If this parameter is not set, no recommended image will be displayed. **Atomic service API:** This API can be used in atomic services since API version 11. **Device behavior differences:** Since API version 26.0.1, the **select** method is supported on cars, but the **recommendationOptions** attribute is not. Therefore, this attribute does not take effect on cars. |
| preselectedUris11+ | Array<string> | No | Yes | URIs of the preselected images. The array length is specified by [BaseSelectOptions](#baseselectoptions).maxSelectNumber, [BaseSelectOptions](#photoselectoptions).maxPhotoSelectNumber, and [BaseSelectOptions](#photoselectoptions).maxVideoSelectNumber. The value range is [0, 500], and the default value is **50**. If the value is out of the range, the excess part does not take effect. If this parameter is not set, no image is preselected by default. **Atomic service API:** This API can be used in atomic services since API version 11. |
| isPreviewForSingleSelectionSupported12+ | boolean | No | Yes | Whether to enable full image preview if a single image is selected. **true** to enable, **false** otherwise. The default value is **true**. **Atomic service API**: This API can be used in atomic services since API version 12. |
| singleSelectionMode18+ | [SingleSelectionMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#singleselectionmode18) | No | Yes | Single selection mode. The default value is **SingleSelectionMode.BROWSER_MODE**. **Atomic service API**: This API can be used in atomic services since API version 18. |
| mimeTypeFilter19+ | [MimeTypeFilter](#mimetypefilter19) | No | Yes | Configuration for file type filtering. Multiple types can be specified. When this parameter is set, only media files of the configured filter type are displayed. You are advised to notify that only images or videos of the specified type can be selected on the UI. **Note:** 1. When [BaseSelectOptions](#baseselectoptions).combinedMediaTypeFilter or [BaseSelectOptions](#baseselectoptions).assetFilter is set, the configuration of this parameter is ignored. 2. When this parameter is set, the configuration of [BaseSelectOptions](#baseselectoptions).MIMEType is ignored. **Atomic service API:** This API can be used in atomic services since API version 19. |
| fileSizeFilter19+ | [FileSizeFilter](#filesizefilter19) | No | Yes | Configuration for file size filtering. When this parameter is set, only media files within the specified size range are displayed. You are advised to notify that only images or videos of the specified size can be selected on the UI. **Note:** When [BaseSelectOptions](#baseselectoptions).photoViewMimeTypeFileSizeFilters or [BaseSelectOptions](#baseselectoptions).assetFilter is set, the configuration of this parameter is ignored. **Atomic service API:** This API can be used in atomic services since API version 19. |
| videoDurationFilter19+ | [VideoDurationFilter](#videodurationfilter19) | No | Yes | Configuration for video duration filtering. When this parameter is set, only media files within the specified duration range are displayed. You are advised to notify users that only videos of the specified length can be selected. **Note:** When [BaseSelectOptions](#baseselectoptions).assetFilter is set, the configuration of this parameter is ignored. **Atomic service API:** This API can be used in atomic services since API version 19. |
| combinedMediaTypeFilter20+ | Array<string> | No | Yes | Configures the filter conditions as a string array, supporting combinations of multiple types. The string format is as follows: photoType \| photoSubType1,photoSubType2, ... \| mimeType1,mimeType2, .... - Segment 1 specifies one photoType, fixed as image or video. - Segment 2 specifies 1 to N photoSubTypes, separated by commas, with the logical union (OR) applied between them. N currently supports a maximum of 1. The optional PhotoSubType includes movingPhoto or "*" (ignored). - Segment 3 specifies 1 to N mimeTypes, separated by commas, with the logical union (OR) applied between them. N has a maximum of 10, and the format is similar to [BaseSelectOptions](#baseselectoptions).mimeTypeFilter. The combination of the three segments is processed as an intersection. The "NOT" logic is supported. For types to be excluded, they are identified by adding parentheses. A single string can use at most one pair of parentheses. When the filter condition string configured by the application does not meet the above specifications, the filter result is empty. When this parameter is configured, only the first three elements of the array are processed, and the [BaseSelectOptions](#baseselectoptions).MIMEType and [BaseSelectOptions](#baseselectoptions).mimeTypeFilter parameters automatically become invalid. **Note:** When the [BaseSelectOptions](#baseselectoptions).assetFilter parameter is configured, this parameter configuration will automatically become invalid. **Atomic service API:** Since API version 20, this API can be used in atomic services. |
| photoViewMimeTypeFileSizeFilters20+ | Array<[PhotoViewMimeTypeFileSizeFilter](#photoviewmimetypefilesizefilter20)> | No | Yes | Array used to filter media files by type and size. When this parameter is set, only the first three elements in the array are used for processing, and the rest are ignored. In this case, [BaseSelectOptions](#baseselectoptions).MIMETypes and [BaseSelectOptions](#baseselectoptions).fileSizeFilter are ignored. You are advised to notify users that only images or videos of specified types and sizes can be selected. When [BaseSelectOptions](#baseselectoptions).assetFilter is set, the configuration of this parameter is ignored. **Atomic service API**: This API can be used in atomic services since API version 20. |
| isMovingPhotoBadgeShown22+ | boolean | No | Yes | Whether the moving photo badge is displayed in the photo browser page. **true** to display the badge, **false** to hide it. The default is **false**. If this parameter is set to **true**, [PhotoSelectResult](#photoselectresult) returns the **movingPhotoBadgeStates** array. The default status of a moving photo is [MOVING_PHOTO_ENABLED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#movingphotobadgestatetype22). **Note:** When **isMovingPhotoBadgeShown** is set to **true**, you can determine whether a photo is a moving photo based on the value of **MovingPhotoBadgeStateType** in the returned **movingPhotoBadgeStates** array. **Atomic service API:** This API can be used in atomic services since API version 22. |
| assetFilter22+ | Array<[OperationItem](#operationitem22)> | No | Yes | Media asset filter, with a maximum length of 50 items. If the limit is exceeded, only the first 50 items are used. **NOTE** 1. When this filter is applied, other filters become invalid. 2. When setting multiple conditions, enclose the filter conditions in parentheses to prevent conflicts with internal filter items. **Model restriction**: This API can be used only in the stage model. **Atomic service API**: This API can be used in atomic services since API version 22. |
| autoPlayScenes23+ | Array<[AutoPlayScene](#autoplayscene23)> | No | Yes | Playback mode of the moving photo. The maximum array length is 2. If this limit is exceeded, the first two elements are used, and the extra ones are automatically ignored. If this parameter is not set, the default playback mode is used. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 23. |
| globalMovingPhotoState23+ | [MovingPhotoBadgeStateType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#movingphotobadgestatetype22) | No | Yes | Global effect of the moving photo. Currently, only [MOVING_PHOTO_ENABLED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#movingphotobadgestatetype22) and [MOVING_PHOTO_DISABLED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#movingphotobadgestatetype22) are supported. The default value is [MOVING_PHOTO_ENABLED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#movingphotobadgestatetype22). **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 23. |
| gridPinchMode23+ | [GridPinchMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-i#gridpinchmode23) | No | Yes | Pinch mode of the grid in the photo picker. If you need to customize the pinch behavior of the grid, set this parameter. If this parameter is not set, the pinch behavior of the grid is not supported. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 23. |
| showDateOnScrollbar24+ | boolean | No | Yes | Whether to display the date group information when the scroll bar is dragged. **true**: yes; **false**: no. The default value is **false**. **Model restriction**: This API can be used only in the stage model. **Atomic service API**: This API can be used in atomic services since API version 24. |
| assetCompatibleCapability24+ | [AssetCompatibleCapability](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-i#assetcompatiblecapability24) | No | Yes | Asset compatibility capability configuration. **Model restriction**: This API can be used only in the stage model. **Atomic service API**: This API can be used in atomic services since API version 24. |
| preferredCompatibleMode | [PreferredCompatibleMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#preferredcompatiblemode) | No | Yes | Asset compatibility configuration. **Model restriction**: This API can be used only in the stage model. **Atomic service API**: This API can be used in atomic services since API version 26.0.0. **Since:** 26.0.0 |

#### PhotoSelectOptions

Defines additional options for selecting media files from Gallery. It inherits from [BaseSelectOptions](#baseselectoptions).

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| isEditSupported11+ | boolean | No | Yes | Whether the image can be edited. **true** if editable, and **false** otherwise. The default value is **true**. **Atomic service API:** This API can be used in atomic services since API version 11. **Device behavior differences:** Since API version 26.0.1, the **select** method is supported on cars, but the **isEditSupported** attribute is not. Therefore, this attribute does not take effect on cars. |
| isOriginalSupported12+ | boolean | No | Yes | Whether to display the button for selecting the original image. **true** to display, **false** otherwise. The default value is **false**. **Atomic service API**: This API can be used in atomic services since API version 12. |
| subWindowName12+ | string | No | Yes | Name of the child window. **Atomic service API**: This API can be used in atomic services since API version 12. |
| completeButtonText14+ | [CompleteButtonText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#completebuttontext14) | No | Yes | Text displayed on the complete button. If this parameter is not set, the default text is displayed on the button. The complete button is located in the lower-right corner of the page. It is used by users to signify that they have finished selecting images. **Atomic service API:** This API can be used in atomic services since API version 14. |
| contextRecoveryInfo21+ | [ContextRecoveryInfo](#contextrecoveryinfo21) | No | Yes | Information for restoring the photo picker's state from the last exit. If this parameter is not set, the state from the last exit is not restored. When the selection process is complete, the photo picker returns **contextRecoveryInfo** to the application. The application can then use the information to restore the photo picker's state and the last viewed grid interface the next time it starts the photo picker. **Atomic service API:** This API can be used in atomic services since API version 21. |
| isDestroyedWithNavigation23+ | boolean | No | Yes | Whether destruction with [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#navigation-1) is supported. **true** if supported, **false** otherwise. The default value is **false**. **Model restriction**: This API can be used only in the stage model. **Atomic service API**: This API can be used in atomic services since API version 23. |
| maxPhotoSelectNumber23+ | number | No | Yes | Maximum number of photos that can be selected. The value range is [1, 500]. The default value is **500**. The value is subject to the maximum number of available items specified by [BaseSelectOptions](#baseselectoptions).maxSelectNumber. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 23. |
| maxVideoSelectNumber23+ | number | No | Yes | Maximum number of videos that can be selected. The value range is [1, 500]. The default value is **500**. The value is subject to the maximum number of available items specified by [BaseSelectOptions](#baseselectoptions).maxSelectNumber. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 23. |
| isReturnToPhotoBrowserEnabled23+ | boolean | No | Yes | Whether to automatically switch to the full image preview mode after a photo is taken in single-selection mode. **true** means to switch, and **false** means the opposite. The default value is **false**. **Note:** This parameter takes effect only when it is set to **true** and all of the following conditions are met: 1. [BaseSelectOptions](#baseselectoptions).SingleSelectionMode is set to **BROWSER_MODE** (large image preview mode) or **BROWSER_AND_SELECT_MODE** (compatibility mode). 2. [BaseSelectOptions](#baseselectoptions).isPreviewForSingleSelectionSupported is set to **true**. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 23. |
| isSelectionNumberVisible | boolean | No | Yes | Whether to support the selection of sequence numbers. The value **true** indicates that sequence numbers can be selected, and the value **false** indicates the opposite. The default value is **false**. **Model restriction**: This API can be used only in the stage model. **Atomic service API**: This API can be used in atomic services since API version 26.0.0. **Since:** 26.0.0 |
| isSelectionOrderAdjustable | boolean | No | Yes | Whether the selection sequence can be adjusted. The value **true** indicates that the selection sequence can be adjusted, and the value **false** indicates the opposite. The default value is **false**. **Model restriction**: This API can be used only in the stage model. **Atomic service API**: This API can be used in atomic services since API version 26.0.0. **Since:** 26.0.0 |
| pickerColorMode | [PickerColorMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#pickercolormode) | No | Yes | Color mode of the photo picker, indicating the light or dark display mode of all content on the page started by the photo picker. The default value is** AUTO**, indicating that the color mode follows the system setting. **Since:** 26.0.1 **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 26.0.1. |

#### PhotoSelectResult

Defines information about the images or videos selected.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| photoUris | Array<string> | No | No | URIs of the media files selected. This URI array can be used only by calling the [photoAccessHelper.getAssets](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoaccesshelper#getassets) API through temporary authorization. For details, see [Using a Media File URI](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/user-file-uri-intro#using-a-media-file-uri). **NOTE** If the resource is a burst shot, all resources in the burst shot group are returned. For details about how to determine whether an image is a burst shot, see [Identifying Burst Photo Assets by URI](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/medialibrary-asset-judgment-faq#identifying-burst-photo-assets-by-uri). **Atomic service API**: This API can be used in atomic services since API version 11. |
| isOriginalPhoto | boolean | No | No | Whether the selected media file is the original image. **true** if yes, **false** otherwise. The default value is **false**. **Atomic service API**: This API can be used in atomic services since API version 11. |
| contextRecoveryInfo21+ | [ContextRecoveryInfo](#contextrecoveryinfo21) | No | No | Information about the context of exiting the photo picker. This information is returned when the selection process is complete and is used by the application within **PhotoSelectOptions** during the subsequent launch of the photo picker to restore the state from the previous exit. **Atomic service API:** This API can be used in atomic services since API version 21. |
| movingPhotoBadgeStates22+ | Array<[MovingPhotoBadgeStateType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#movingphotobadgestatetype22)> | No | No | Array of moving photo badge states for the media files selected from Gallery. If **isMovingPhotoBadgeShown** is set to **true**, this array contains the moving photo badge states. Otherwise, it is empty. **Atomic service API**: This API can be used in atomic services since API version 22. |

#### AutoPlayScene23+

Defines the playback mode of the moving photo in different scenarios. This method is used to configure the automatic playback behavior of moving photos and applies to scenarios such as album browsing and moving photo display.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| sceneType | [SceneType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#scenetype23) | No | No | Scene of the moving photo playback. |
| playMode | [PlayMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#playmode23) | No | No | Whether to support automatic playback of the moving photo. |

#### MimeTypeFilter19+

Describes the configuration for file type filtering. This method is used to specify the types of media files that can be selected by users. It is applicable to scenarios such as upload restrictions and type filtering.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| mimeTypeArray | Array<string> | No | No | Types of media files that photo picker allows users to filter by. The maximum array length is 10, thus supporting up to 10 specified types. The filter type is defined by the MIME type, for example, image/jpeg and video/mp4. |

#### FileSizeFilter19+

Describes the configuration for file size filtering. This method is used to specify the types of media files that can be selected by users. It is applicable to scenarios such as upload restrictions and type filtering.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| filterOperator | [FilterOperator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#filteroperator19) | No | No | Filter operator. It specifies the condition relationship for filtering files by size, such as greater than, less than, or between. For example, files can be filtered based on being greater than or less than a certain file size. When this parameter is set to **BETWEEN**, you also need to set the **extraFileSize** parameter to specify the upper limit of the file size. |
| fileSize | number | No | No | File size used for filtering. The value range is (0, +∞). If the value is less than 0, the result is empty. The unit is bytes. |
| extraFileSize | number | No | Yes | Maximum file size in **FilterOperator.BETWEEN** mode. The value range is [0, +∞). If the value is less than that of **fileSize**, the result is empty. The default value is **-1**. The unit is bytes. |

#### VideoDurationFilter19+

Describes the configuration for video duration filtering. This method is used to specify the types of media files that can be selected by users. It is applicable to scenarios such as video editing and content review.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| filterOperator | [FilterOperator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#filteroperator19) | No | No | Filter operator. For example, videos can be filtered based on being greater than or less than a certain duration. When this parameter is set to **BETWEEN**, you also need to set the **extraVideoDuration** parameter to specify the upper limit of the video duration. |
| videoDuration | number | No | No | Video duration used for filtering. The value range is (0, +∞). If the value is less than or equal to 0, the result is empty. The unit is milliseconds (ms). |
| extraVideoDuration | number | No | Yes | Maximum video duration in **FilterOperator.BETWEEN** mode. The value range is [0, +∞). If the value is less than that of **videoDuration**, the result is empty. The default value is **-1**. The unit is milliseconds (ms). |

#### RecentPhotoOptions20+

Represents the configuration options of the recent images or videos.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| period | number | No | Yes | Configures the time range for displaying recent images or videos. The unit is second (s). After configuration, the system displays the most recent image or video sorted by creation time within the specified duration from the current time point. - Before API version 26.0.1, the maximum configured duration is 1 day (86400 seconds). When the value is less than or equal to 0, greater than 86400, or not configured, the most recent image or video within the longest time period (1 day) is displayed by default. - Since API version 26.0.1, the maximum configured duration (INT_MAX) is 2147483647 seconds. When the value is positive infinity (Number.POSITIVE_INFINITY), the system displays the most recent image or video within the INT_MAX time range; when the value is less than or equal to 0, greater than INT_MAX, or not configured, it is processed as 1 day by default. When there is no matching image or video within the configured time period, the component does not display. **Atomic service API**: Since API version 20, this API can be used in atomic services. |
| MIMEType | [photoAccessHelper.PhotoViewMIMETypes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#photoviewmimetypes) | No | Yes | Types of the file displayed. The default value is **PhotoViewMIMETypes.IMAGE_VIDEO_TYPE**. **Atomic service API**: This API can be used in atomic services since API version 20. |
| photoSource | [PhotoSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#photosource20) | No | Yes | Source of the recent image or video, for example, image or video taken by the camera or screenshot. By default, the source is not restricted. **Atomic service API**: This API can be used in atomic services since API version 20. |

#### RecentPhotoInfo20+

Describes the information about the recent image or video.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| dateTaken | number | No | Yes | Time when the recent image or video was shot (in milliseconds since January 1, 1970). The unit is ms. |
| identifier | string | No | Yes | Hash value of the name of the recent image or video, which is used to help the application determine whether the image or video to be displayed is the same as the one displayed before. |

#### PhotoViewMimeTypeFileSizeFilter20+

Describes the settings for filtering media files by type and size. This method is applicable to scenarios where precise control over the types and sizes of media files is required. Compared with using **mimeTypeFilter** or **fileSizeFilter** separately, this class allows you to set independent size limits for specific types.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| photoViewMimeType | [PhotoViewMIMETypes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#photoviewmimetypes) | No | No | Media file types used for filtering. |
| sizeFilter | [FileSizeFilter](#filesizefilter19) | No | No | Media file size used for filtering. |

#### ContextRecoveryInfo21+

Describes the information about the context of exiting the photo picker. It can be used during the subsequent launch of the photo picker to restore the state from the previous exit.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| albumUri | string | No | No | URI of the album in the media library when the user selects an image and exits. **albumUri** indicates the URI of the album in the media library. - If the user selects from all images, **albumUri** is a fixed **"allPhotos"** string. - If the user exits after selecting from search results, text recommendations, or avatar recommendations, the next restoration is not supported, and the returned **albumUri** is an empty string. The default value is an empty string. **Atomic service API:** This API can be used in atomic services since API version 21. |
| time | number | No | No | Time of the top-left image in the grid interface when the user last selected an image. - For albums sorted by capture time, the capture time is returned. - For albums sorted by save time, the save time is returned. The default value is **0**. The unit is milliseconds (ms). **Atomic service API:** This API can be used in atomic services since API version 21. |
| displayName | string | No | No | File name of the top-left image in the grid interface when the user last selected an image. The default value is an empty string. **Atomic service API**: This API can be used in atomic services since API version 21. |
| recommendationType | number | No | No | Enumerated value of the recommended content set by the user during the last selection. For details, see [RecommendationType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#recommendationtype11). If no recommendation was set during the last selection, the default value is **0**. **Atomic service API:** This API can be used in atomic services since API version 21. |
| selectedRecommendationType | number | No | No | Enumerated value of the recommended content selected by the user during the last selection. For details, see [RecommendationType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#recommendationtype11). If no recommendation was selected during the last selection or **All** was selected, the default value is **0**. **Atomic service API:** This API can be used in atomic services since API version 21. |
| version | number | No | No | Version number of the state data, used to verify the compatibility of the state information data with the state recovery capability. The version number must be greater than or equal to 1.0. **Atomic service API**: This API can be used in atomic services since API version 21. |
| gridLevel23+ | [GridLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#gridlevel23) | No | Yes | Level of the grid when the user exits last time. If you need to restore the grid level to that when the user exits last time, set this parameter. If this parameter is not set, the default level is used. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 23. |
| sortRule24+ | string | No | Yes | Sorting rule of the grid interface when the user last selected an image. The default value is an empty string. **Model restriction**: This API can be used only in the stage model. **Atomic service API**: This API can be used in atomic services since API version 24. |
| fileSize24+ | number | No | Yes | File size of the top-left image in the grid interface when the user last selected an image. The default value is **0**. The unit is bytes. **Model restriction:** This API can be used only in the stage model. **Atomic service API:** This API can be used in atomic services since API version 24. |

#### OperationItem22+

Describes the settings for filtering media files.

This class implements flexible media file filtering by combining **operationType**, **field**, and **value**. It supports combining multiple condition predicates (such as equal to, greater than, and contains) and field combinations for complex query. This method is applicable to scenarios where precise filtering is required based on media file attributes (such as type, size, and duration).

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 22.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| operationType | [OperationType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#operationtype22) | No | No | Predicates, including conditional predicates (for which **field** and **value** need to be configured, such as equal to, greater than, and contains) and non-conditional predicates (for which **field** and **value** do not need to be configured, such as **and**, **or**, **beginWrap**, and **endWrap**). |
| field | [PhotoKeys](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#photokeys) | No | Yes | Column name in the data table. Not configured, empty by default. Currently, only the following key fields are supported: URI, PHOTO_TYPE, DISPLAY_NAME, SIZE, DURATION, WIDTH, HEIGHT, ORIENTATION, FAVORITE, TITLE, POSITION, PHOTO_SUBTYPE, DYNAMIC_RANGE_TYPE, COVER_POSITION, BURST_KEY, LCD_SIZE, THM_SIZE, DETAIL_TIME, MEDIA_SUFFIX, OWNER_ALBUM_ID, ASPECT_RATIO, DATE_TAKEN_MS24+ When configuring this Command-line options vs. Parameters vs. Arguments through the [select](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoviewpicker#select) API, entering an invalid field throws error code [401 Parameter check failed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed); when configuring this Command-line options vs. Parameters vs. Arguments through [PhotoPickerComponent (PhotoPicker component)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-photopickercomponent), entering an invalid field results in no onPickerControllerReady callback. When using a conditional predicate, need to configure this Command-line options vs. Parameters vs. Arguments to specify the matching value; a non-conditional predicate does not need to configure this Command-line options vs. Parameters vs. Arguments. Non-conditional predicates include and, or, beginWrap, endWrap, and so on. |
| value | Array<[OperationValueType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-t#operationvaluetype22)> | No | Yes | Values needed for matching different predicates. When a conditional predicate is used, this parameter needs to be set to specify the matching value. This parameter does not need to be set for non-conditional predicates, such as **and**, **or**, **beginWrap**, and **endWrap**. The maximum length is 10; if exceeded, only the first 10 values are considered. |

#### RequestReadPermissionResult23+

Describes the authorized URIs and invalid URIs.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| authorizedUris | Array<string> | No | Yes | URIs that have been created and granted the save permission. |
| invalidUris | Array<string> | No | Yes | URIs that may be deleted, hidden, or renamed. |
