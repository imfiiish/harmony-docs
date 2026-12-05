---
title: "Types"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-t
fileName: arkts-apis-avmusictemplate-t
lang: en
section: "Guides and API references > API references > Media > AVSession Kit > ArkTS APIs > @ohos.multimedia.avMusicTemplate (Audio Template)"
updated: "2026-12-02 11:54:14"
---
# Types

- The initial APIs of this module are supported since API version 23. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- This module applies only to cars running API version 23 or later.

#### NoParamAsyncCallback

type NoParamAsyncCallback = () => Promise<void>

Defines an asynchronous callback function type that takes no parameters. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

#### QueryMainTabsEvent

type QueryMainTabsEvent = () => Promise<MediaTab[]>

Defines the main tab query event. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Return value**

| Type | Description |
| --- | --- |
| Promise<[MediaTab](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#mediatab)[]> | Promise used to return a media tab collection. |

#### QueryMediaTabContentEvent

type QueryMediaTabContentEvent = (tabId: string) => Promise<MediaTabContent>

Defines the media tab content query event. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| tabId | string | Yes | ID of the tab. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[MediaTabContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#mediatabcontent)> | Promise used to return the media tab content. |

#### QueryMediaEntityEvent

type QueryMediaEntityEvent = (params: QueryMediaEntityParam) => Promise<PageMediaEntity>

Defines the media entity query event. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| params | [QueryMediaEntityParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#querymediaentityparam) | Yes | Parameters for querying the media entity. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[PageMediaEntity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#pagemediaentity)> | Promise used to return the media entity pagination object. |

#### QueryCompilationEvent

type QueryCompilationEvent = (compilationId: string, pageIndex: number) => Promise<PageMediaEntity>

Defines the compilation query event. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| compilationId | string | Yes | ID of the compilation. |
| pageIndex | number | Yes | Page index. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[PageMediaEntity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#pagemediaentity)> | Promise used to return the compilation media entity object. |

#### QueryPlaylistEvent

type QueryPlaylistEvent = (pageIndex: number, sort: Sort) => Promise<PageMediaEntity>

Defines the playlist query event. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| pageIndex | number | Yes | Page index. |
| sort | [Sort](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-e#sort) | Yes | Sorting type. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[PageMediaEntity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#pagemediaentity)> | Promise used to return the playlist pagination object. |

#### QueryCurrentSingleEvent

type QueryCurrentSingleEvent = () => Promise<Single>

Defines the current single track query event. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Return value**

| Type | Description |
| --- | --- |
| Promise<[Single](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#single)> | Promise used to return the **Single** object. |

#### QueryCompilationByKeywordEvent

type QueryCompilationByKeywordEvent = (keyword: string) => Promise<Compilation[]>

Defines the event of querying compilations by keyword. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| keyword | string | Yes | Keyword used to search for compilations. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[Compilation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#compilation)[]> | Promise used to return the array of compilations related to the keyword. |

#### QueryMediaEntityByKeywordEvent

type QueryMediaEntityByKeywordEvent = (keyword: string, searchType: EntityType, pageIndex: number) => Promise<PageMediaEntity>

Defines the event of querying media entities by keyword. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| keyword | string | Yes | Keyword used to search for media. |
| searchType | [EntityType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-e#entitytype) | Yes | Type of the media resource to be searched for. |
| pageIndex | number | Yes | Page index. The value starts from 0. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[PageMediaEntity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#pagemediaentity)> | Promise used to return the media entity pagination object related to the keyword. |

#### QueryRecommendMediaEntityListEvent

type QueryRecommendMediaEntityListEvent = () => Promise<MediaEntity[]>

Defines the event of querying the recommended media entity list. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Return value**

| Type | Description |
| --- | --- |
| Promise<[MediaEntity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#mediaentity)[]> | Promise used to return the array of recommended media entities. |

#### QueryHotWordsEvent

type QueryHotWordsEvent = () => Promise<string[]>

Defines the hot word query event. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Return value**

| Type | Description |
| --- | --- |
| Promise<string[]> | Promise used to return the array of hot words. |

#### QuerySearchHistoryEvent

type QuerySearchHistoryEvent = () => Promise<string[]>

Defines the search history query event. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Return value**

| Type | Description |
| --- | --- |
| Promise<string[]> | Promise used to return the array of search history. |

#### ClearSearchHistoryEvent

type ClearSearchHistoryEvent = () => Promise<OperResult>

Defines the event of clearing search history. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Return value**

| Type | Description |
| --- | --- |
| Promise<[OperResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#operresult)> | Promise used to return the result of clearing the search history. |

#### LoginEvent

type LoginEvent = (controlType: LoginType, id?: string) => Promise<QrCodeInfo[]>

Defines the login event. This API controls the login process, including querying and refreshing login information, canceling operations, and logging out. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| controlType | [LoginType](#logintype) | Yes | Login type. |
| id | string | No | QR code ID. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[QrCodeInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#qrcodeinfo)[]> | Promise used to return the array of QR code information. |

#### LoginType

type LoginType = 'queryLoginInfo' | 'refreshLoginInfo' | 'cancel' | 'logout'

Defines the login type. The value of this type can be any of the following strings.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

| Type | Description |
| --- | --- |
| 'queryLoginInfo' | Query login information. |
| 'refreshLoginInfo' | Refresh login information. |
| 'cancel' | Cancel. |
| 'logout' | Logout. |

#### RequestDialogInfoEvent

type RequestDialogInfoEvent = (actionType: DialogActionType, actionInfo?: DialogActionInfo) => Promise<DialogInfo>

Defines the dialog box information request event. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| actionType | [DialogActionType](#dialogactiontype) | Yes | Dialog box action type. |
| actionInfo | [DialogActionInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#dialogactioninfo) | No | Information about the dialog box action result. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[DialogInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#dialoginfo)> | Promise used to return the dialog box information. |

#### DialogActionType

type DialogActionType = 'open' | 'close' | 'refresh'

Defines the dialog box action type. The value of this type can be any of the following strings.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

| Type | Description |
| --- | --- |
| 'open' | Open. |
| 'close' | Close. |
| 'refresh' | Refresh. |

#### HandleMemberPurchaseEvent

type HandleMemberPurchaseEvent = (info: MemberPurchaseInfo) => Promise<DialogInfo>

Defines the membership purchase handling event. The system calls this event when a user triggers a purchase operation. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| info | [MemberPurchaseInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#memberpurchaseinfo) | Yes | Membership purchase information. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[DialogInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#dialoginfo)> | Promise used to return the dialog box information. |

#### QueryMemberPurchaseEvent

type QueryMemberPurchaseEvent = (memberPurchaseType: MemberPurchaseType) => Promise<MemberPurchaseInfo[]>

Defines the membership purchase query event. This API queries available membership purchase information based on the membership purchase type. The system calls this event when a user accesses the membership purchase page. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| memberPurchaseType | [MemberPurchaseType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-e#memberpurchasetype) | Yes | Type of the membership purchase. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[MemberPurchaseInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#memberpurchaseinfo)[]> | Promise used to return the array of membership purchase information. |

#### QueryCustomContentEvent

type QueryCustomContentEvent = (queryType: CustomType[]) => Promise<CustomElement>

Defines the content query event. Queries custom content such as basic user information, tab configuration, collection information, and settings. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| queryType | [CustomType](#customtype)[] | Yes | Custom type, which contains the user information, tab configuration, collection information, and settings. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[CustomElement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#customelement)> | Promise used to return the custom elements of the home page. |

#### CustomType

type CustomType = 'USER_INFO' | 'TAB' | 'COMPILATION' | 'SETTINGS'

Defines the custom type. The value of this type can be any of the following strings.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

| Type | Description |
| --- | --- |
| 'USER_INFO' | User information. |
| 'TAB' | Tab. |
| 'COMPILATION' | Compilation. |
| 'SETTINGS' | Settings. |

#### DownloadMediaEntityEvent

type DownloadMediaEntityEvent = (controlType: DownloadControlType, mediaEntity: MediaEntity) => Promise<OperResult>

Defines the media entity download event. This API controls the download process of a media entity, including starting, pausing, resuming, and deleting a download task. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| controlType | [DownloadControlType](#downloadcontroltype) | Yes | The options include starting, resuming, pausing, and deleting a download task. |
| mediaEntity | [MediaEntity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#mediaentity) | Yes | Media entity. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[OperResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#operresult)> | Promise used to return the result of downloading the media entity. |

#### DownloadControlType

type DownloadControlType = 'startDownload' | 'deleteDownload' | 'resumeDownload' | 'pauseDownload'

Defines the download control type. The value of this type can be any of the following strings.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

| Type | Description |
| --- | --- |
| 'startDownload' | Starts a download. |
| 'deleteDownload' | Deletes a download. |
| 'resumeDownload' | Resumes a download. |
| 'pauseDownload' | Pauses a download. |

#### SettingsChangeEvent

type SettingsChangeEvent = (settingItem: SettingItem) => Promise<SettingItem>

Defines the settings change event. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| settingItem | [SettingItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#settingitem) | Yes | Setting item. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[SettingItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#settingitem)> | Promise used to return the changed settings. |

#### ProblemAndAdviceEvent

type ProblemAndAdviceEvent = (advice: string) => Promise<OperResult>

Defines the problem and advice event. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| advice | string | Yes | Content of the problem or advice. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[OperResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#operresult)> | Promise used to return the result of the problem or advice. |

#### PlayForSearchEvent

type PlayForSearchEvent = (command: SearchPlayInfoType, args: SearchPlayInfo) => Promise<OperResult>

Defines the media search and playback event. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| command | [SearchPlayInfoType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-e#searchplayinfotype) | Yes | Type of the search and playback information. |
| args | [SearchPlayInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#searchplayinfo) | Yes | Search and playback information. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[OperResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#operresult)> | Promise used to return the result of the search and playback operation. |

#### CustomCommandEvent

type CustomCommandEvent = (command: string, args: string) => Promise<OperResult>

Defines the custom control command event. This API uses a promise to return the result.

**Since:** 26.0.1

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| command | string | Yes | Custom control command. |
| args | string | Yes | Parameter of the custom control command event. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[OperResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#operresult)> | Promise used to return the result of the custom control command action. |

#### ExecuteActionEvent

type ExecuteActionEvent = (actionType: string, params: string) => Promise<string>

Defines the action execution event. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| actionType | string | Yes | Action type. |
| params | string | Yes | Parameter information. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<string> | Promise used to return the result of action execution in the form of a string. |

#### PlayMediaEntityEvent

type PlayMediaEntityEvent = (mediaEntity: MediaEntity) => Promise<void>

Defines the media entity playback event. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| mediaEntity | [MediaEntity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#mediaentity) | Yes | Media entity to be played. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

#### FavoriteMediaEntityEvent

type FavoriteMediaEntityEvent = (actionType: MediaFavoriteType, mediaEntity: MediaEntity) => Promise<OperResult>

Defines the event of adding a media entity to favorites. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| actionType | [MediaFavoriteType](#mediafavoritetype) | Yes | Action type. |
| mediaEntity | [MediaEntity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#mediaentity) | Yes | Media entity. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<OperResult> | Promise used to return the result of adding the media entity to favorites. |

#### MediaFavoriteType

type MediaFavoriteType = 'addFavorite' | 'removeFavorite'

Defines the media favorites type. The value of this type can be any of the following strings.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

| Type | Description |
| --- | --- |
| 'addFavorite' | Adds an item to favorites. |
| 'removeFavorite' | Removes an item from favorites. |

#### DialogControlType

type DialogControlType = 'open' | 'close' | 'refresh' | 'toast'

Defines the dialog box control type. The value of this type can be any of the following strings.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

| Type | Description |
| --- | --- |
| 'open' | Open. |
| 'close' | Close. |
| 'refresh' | Refresh. |
| 'toast' | Toast. |

#### ActionType

type ActionType = 'add' | 'remove'

Defines the action type. The value of this type can be any of the following strings.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

| Type | Description |
| --- | --- |
| 'add' | Add. |
| 'remove' | Remove. |

#### ReportDialogCommandEvent

type ReportDialogCommandEvent = (type: DialogControlType, buttonInfo: DialogInfo) => void

Defines the dialog box command reporting event.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | [DialogControlType](#dialogcontroltype) | Yes | Dialog box control type. |
| buttonInfo | [DialogInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#dialoginfo) | Yes | Dialog box information. |

#### ReportTabContentEvent

type ReportTabContentEvent = (tabId: string, tabContent: MediaTabContent) => void

Defines the tab content reporting event.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| tabId | string | Yes | ID of the tab. |
| tabContent | [MediaTabContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#mediatabcontent) | Yes | Content of the tab. |

#### ReportCustomElementsChangeEvent

type ReportCustomElementsChangeEvent = (actionType: ActionType, customType: CustomType, customElement: CustomElement) => void

Defines the event of reporting custom element changes.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| actionType | [ActionType](#actiontype) | Yes | Action type. |
| customType | [CustomType](#customtype) | Yes | Custom type. |
| customElement | [CustomElement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avmusictemplate-i#customelement) | Yes | Custom element. |

#### ReportExecuteActionEvent

type ReportExecuteActionEvent = (actionType: string, params: string) => void

Defines the action execution reporting event.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| actionType | string | Yes | Action type. |
| params | string | Yes | Information about the action execution. |

#### ReportExecuteAbilityEvent

type ReportExecuteAbilityEvent = (want: WantAgent) => void

Defines the event of notifying the audio template controller to launch the specified media application UI.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.AVSession.AVMusicTemplate

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| want | [WantAgent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-wantagent#wantagent) | Yes | Launch information of the media application page. |
