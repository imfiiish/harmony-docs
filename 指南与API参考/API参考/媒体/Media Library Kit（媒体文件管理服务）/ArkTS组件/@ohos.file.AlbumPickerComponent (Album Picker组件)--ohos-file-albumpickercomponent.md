---
title: "@ohos.file.AlbumPickerComponent (Album Picker组件)"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-file-albumpickercomponent
fileName: ohos-file-albumpickercomponent
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Media Library Kit（媒体文件管理服务） > ArkTS组件"
updated: "2026-11-30 07:15:38"
---
# @ohos.file.AlbumPickerComponent (Album Picker组件)

AlbumPickerComponent是相册选择组件，相册选择组件适用于需要在应用内展示相册列表让用户选择相册浏览图片或视频的场景，例如社交媒体应用中让用户选择相册进行照片上传。通过此组件，应用无需申请相册访问权限即可访问公共目录中的相册列表，做到了简化权限申请流程、降低开发成本，从而提升了用户体验。

相册选择组件需配合图片选择器组件一起使用。当用户选择相册后，系统触发onAlbumClick回调并将AlbumInfo（包含相册URI和名称）传递给应用。应用需通过PickerController将URI传递给图片选择器组件以刷新显示对应相册的图片和视频。详细协作机制请参见文档[@ohos.file.PhotoPickerComponent (PhotoPicker组件)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-file-photopickercomponent)。

相册选择组件不支持嵌套，且不应在该组件上覆盖设置overlay属性或更高层级组件，以免导致手势事件失效。

- 该组件从API version 12开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。
- 该组件不支持同层渲染。

#### 导入模块

```
import { AlbumPickerComponent, AlbumPickerOptions, AlbumInfo, PickerColorMode, photoAccessHelper, EmptyAreaClickCallback } from '@kit.MediaLibraryKit';
```

#### 属性

支持[通用属性](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-component-general-attributes)。

#### AlbumPickerComponent

AlbumPickerComponent({albumPickerOptions?: AlbumPickerOptions, onAlbumClick?: (albumInfo: AlbumInfo) => boolean, onEmptyAreaClick?: EmptyAreaClickCallback, albumPickerController?: AlbumPickerController })

应用可以在布局中嵌入相册选择组件，通过此组件，应用无需申请权限，即可访问公共目录中的相册列表。

**装饰器类型：** @Component

**系统能力：** SystemCapability.FileManagement.PhotoAccessHelper.Core

**参数：**

| 名称 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| albumPickerOptions | [AlbumPickerOptions](#albumpickeroptions) | 否 | AlbumPicker的配置信息。若不传入此参数，则使用默认配置。 **元服务API：** 从API version 12开始，该接口支持在元服务中使用。 |
| onAlbumClick | (albumInfo: [AlbumInfo](#albuminfo)) => boolean | 否 | 用户选择某个相册时产生的回调事件，将相册信息（AlbumInfo，包含URI和albumName）作为参数传递给应用，应用可通过此回调通知图片选择器组件刷新。若不传入此参数，则不监听相册选择事件。返回值无实际作用，可返回true或false。 **元服务API：** 从API version 12开始，该接口支持在元服务中使用。 |
| onEmptyAreaClick13+ | [EmptyAreaClickCallback](#emptyareaclickcallback13) | 否 | 点击相册组件空白区域时产生的回调事件，并将该次点击通知给应用。若不传入此参数，则不监听空白区域点击事件。 **元服务API：** 从API version 13开始，该接口支持在元服务中使用。 |
| albumPickerController20+ | [AlbumPickerController](#albumpickercontroller20) | 否 | 应用可通过AlbumPickerController向组件发送数据。需在相册选择组件创建时传入AlbumPickerController实例，若不传入此参数，则无法通过控制器控制组件。 **元服务API：** 从API version 20开始，该接口支持在元服务中使用。 |

#### AlbumPickerOptions

Album Picker配置选项。

**系统能力：** SystemCapability.FileManagement.PhotoAccessHelper.Core

| 名称 | 类型 | 只读 | 可选 | 说明 |
| --- | --- | --- | --- | --- |
| themeColorMode | [PickerColorMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ohos-file-photopickercomponent#pickercolormode) | 否 | 是 | 相册列表主题颜色，包括跟随系统、浅色模式以及深色模式，默认为跟随系统。 **元服务API：** 从API version 12开始，该接口支持在元服务中使用。 |
| filterType13+ | [photoAccessHelper.PhotoViewMIMETypes](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#photoviewmimetypes) | 否 | 是 | 相册组件过滤参数，可筛选只显示图片、视频或者图片和视频。若未配置此参数，则相册组件显示图片和视频类型的所有资源。 **元服务API：** 从API version 13开始，该接口支持在元服务中使用。 |
| fontSize20+ | number \| string | 否 | 是 | 字体大小，取值范围参考[fontSize](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-text#fontsize)。若未设置此参数，则使用系统默认字体大小。也可通过[AlbumPickerController](#albumpickercontroller20).setFontSize动态设置字体大小。 **元服务API：** 从API version 20开始，该接口支持在元服务中使用。 |

#### EmptyAreaClickCallback13+

type EmptyAreaClickCallback = () => void

点击相册组件空白区域时产生的回调事件。

**元服务API：** 从API version 13开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.FileManagement.PhotoAccessHelper.Core

#### AlbumInfo

相册相关信息。

**元服务API：** 从API version 12开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.FileManagement.PhotoAccessHelper.Core

| 名称 | 类型 | 只读 | 可选 | 说明 |
| --- | --- | --- | --- | --- |
| uri | string | 否 | 是 | 相册的uri。 |
| albumName | string | 否 | 是 | 相册的名称。 |

#### AlbumPickerController20+

应用可通过AlbumPickerController向组件发送数据。

**装饰器类型：** @Observed

**系统能力：** SystemCapability.FileManagement.PhotoAccessHelper.Core

#### setFontSize20+

setFontSize(fontSize: number | string): void

应用可通过该接口设置相册列表的字体大小。需要在创建相册选择组件时传入albumPickerController参数。

**元服务API：** 从API version 20开始，该接口支持在元服务中使用。

**系统能力：** SystemCapability.FileManagement.PhotoAccessHelper.Core

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| fontSize | number \| string | 是 | 字体大小，取值范围参考[fontSize](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-text#fontsize)。 |

#### 示例

```
// xxx.ets
import { AlbumPickerComponent, AlbumPickerOptions, AlbumInfo, PickerColorMode, photoAccessHelper, EmptyAreaClickCallback } from '@kit.MediaLibraryKit';

@Entry
@Component
struct PickerDemo {
  albumPickerOptions: AlbumPickerOptions = new AlbumPickerOptions();
  private emptyAreaClickCallback: EmptyAreaClickCallback = (): void => this.onEmptyAreaClick();

  aboutToAppear() {
    this.albumPickerOptions.themeColorMode = PickerColorMode.AUTO;
    this.albumPickerOptions.filterType = photoAccessHelper.PhotoViewMIMETypes.IMAGE_VIDEO_TYPE;
  }
  
  private onAlbumClick(albumInfo: AlbumInfo): boolean {
    if (albumInfo?.uri) {
      // 通过pickerController向PhotoPickerComponent发送消息，通知其刷新。
    }
    if (albumInfo?.albumName) {
      // 基于获取到的albumName后续逻辑处理。
    }
    return true;
  }
  
  private onEmptyAreaClick(): void {
    // 点击组件空白区域回调。
  }

  build() {
    Stack() {
      AlbumPickerComponent({
        albumPickerOptions: this.albumPickerOptions,
        onAlbumClick: (albumInfo: AlbumInfo): boolean => this.onAlbumClick(albumInfo),
        onEmptyAreaClick: this.emptyAreaClickCallback,
      }).height('100%').width('100%')
    }
  }
}
```
