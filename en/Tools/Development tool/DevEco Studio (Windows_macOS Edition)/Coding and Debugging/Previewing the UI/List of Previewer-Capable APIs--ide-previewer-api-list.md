---
title: "List of Previewer-Capable APIs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-previewer-api-list
fileName: ide-previewer-api-list
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Previewing the UI"
updated: "2026-12-03 06:51:13"
---
# List of Previewer-Capable APIs

#### Components

#### ArkTS Components

| Component | API |
| --- | --- |
| Basic components | AlphabetIndexer |
| Blank |  |
| Button |  |
| Checkbox |  |
| CheckboxGroup |  |
| DataPanel |  |
| DatePicker |  |
| Divider |  |
| Gauge |  |
| Image |  |
| ImageAnimator |  |
| ImageSpan |  |
| LoadingProgress |  |
| Marquee |  |
| Menu |  |
| MenuItem |  |
| MenuItemGroup |  |
| Navigation |  |
| NavRouter |  |
| NavDestination |  |
| PatternLock |  |
| Progress |  |
| QRCode |  |
| Radio |  |
| Rating |  |
| ScrollBar |  |
| Search |  |
| Select |  |
| Slider |  |
| Span |  |
| Stepper |  |
| StepperItem |  |
| Text |  |
| TextArea |  |
| TextClock |  |
| TextInput |  |
| TextPicker |  |
| TextTimer |  |
| Toggle |  |
| Container components | Badge |
| Column |  |
| ColumnSplit |  |
| Counter |  |
| Flex |  |
| FlowItem |  |
| GridCol |  |
| GridRow |  |
| List |  |
| ListItem |  |
| ListItemGroup |  |
| Navigator |  |
| Panel |  |
| Refresh |  |
| RelativeContainer |  |
| Row |  |
| RowSplit |  |
| Scroll |  |
| SideBarContainer |  |
| Stack |  |
| Swiper |  |
| Tabs |  |
| TabContent |  |
| WaterFlow |  |
| Drawing components | Circle |
| Ellipse |  |
| Line |  |
| Polyline |  |
| Path |  |
| Rect |  |
| Shape |  |
| Canvas components | Canvas |
| CanvasGradient |  |
| CanvasPattern |  |
| CanvasRenderingContext2D |  |
| ImageBitmap |  |
| ImageData |  |
| Matrix2D |  |
| OffscreenCanvasRenderingContext2D |  |
| Path2D |  |

#### JS Components

| Component | API |
| --- | --- |
| Basic components | button |
| chart |  |
| divider |  |
| image |  |
| image-animator |  |
| input |  |
| label |  |
| marquee |  |
| menu |  |
| option |  |
| picker |  |
| picker-view |  |
| piece |  |
| progress |  |
| qrcode |  |
| rating |  |
| search |  |
| select |  |
| slider |  |
| span |  |
| switch |  |
| text |  |
| textarea |  |
| toolbar |  |
| toolbar-item |  |
| toggle |  |
| Container components | badge |
| dialog |  |
| div |  |
| form |  |
| list |  |
| list-item |  |
| list-item-group |  |
| panel |  |
| popup |  |
| refresh |  |
| stack |  |
| stepper |  |
| stepper-item |  |
| swiper |  |
| tabs |  |
| tab-bar |  |
| tab-content |  |
| Canvas components | canvas |
| CanvasRenderingContext2D |  |
| Image |  |
| CanvasGradient |  |
| ImageData |  |
| Path2D |  |
| ImageBitmap |  |
| OffscreenCanvas |  |
| OffscreenCanvasRenderingContext2D |  |
| Grid components | grid-container |
| grid-row |  |
| grid-col |  |
| SVG components | svg |
| rect |  |
| circle |  |
| ellipse |  |
| path |  |
| line |  |
| polyline |  |
| polygon |  |
| text |  |
| tspan |  |
| textPath |  |
| animate |  |
| animateMotion |  |
| animateTransform |  |

#### APIs

#### UI

| Module | API |
| --- | --- |
| @ohos.animator (Animation) | Animator |
| AnimatorResult |  |
| AnimatorOptions |  |
| @ohos.mediaquery (Media Query) | matchMediaSync |
| MediaQueryResult |  |
| MediaQueryListener |  |
| @ohos.promptAction (Dialog Box) | showToast |
| showDialog |  |
| showActionMenu |  |
| ShowToastOptions |  |
| Button |  |
| ShowDialogSuccessResponse |  |
| ShowDialogOptions |  |
| ActionMenuSuccessResponse |  |
| ActionMenuOptions |  |
| @ohos.router (Page Routing) | pushUrl |
| replaceUrl |  |
| back |  |
| clear |  |
| getLength |  |
| getState |  |
| enableAlertBeforeBackPage |  |
| disableAlertBeforeBackPage |  |
| getParams |  |
| RouterMode |  |
| RouterOptions |  |
| RouterState |  |
| EnableAlertOptions |  |

#### Network Management

| Module | API |
| --- | --- |
| @ohos.net.http (Data Request) | http.createHttp If HTTP requests require proxy configuration to access, the Previewer in API version 12 or later supports the use of the system's **http_proxy**, **https_proxy**, and **no_proxy** environment variables. |

#### Data Management

| Module | API |
| --- | --- |
| @ohos.data.preferences (User Preferences) | data_preferences.getPreferences |
| data_preferences.deletePreferences |  |
| data_preferences.removePreferencesFromCache |  |
| Preferences |  |
| ValueType |  |

#### File Management

Since DevEco Studio 6.0.0 Beta5, the file management APIs are available only during the preview or debug preview of HAPs/HSPs in the stage model. The **Enable file operation** option must be enabled first.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/TqR6nxr2RjmXr84OyhUw9w/en-us_image_0000002793023858.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=46ECD2B312B01E14C21499211B47616EF4CE03B4CD8B2B8961A5D33F0BA55CAA)

| Module | API |
| --- | --- |
| @ohos.file.fs (File Management) | fs.open |
| fs.close |  |
| fs.fdatasync |  |
| fs.fsync |  |
| fs.read |  |
| fs.write |  |
| fs.mkdir |  |
| fs.mkdtemp |  |
| fs.rename |  |
| fs.rmdir |  |
| fs.unlink |  |
| fs.stat |  |
| fs.truncate |  |
