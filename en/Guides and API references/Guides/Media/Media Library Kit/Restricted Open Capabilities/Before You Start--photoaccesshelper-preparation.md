---
title: "Before You Start"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-preparation
fileName: photoaccesshelper-preparation
lang: en
section: "Guides and API references > Guides > Media > Media Library Kit > Restricted Open Capabilities"
updated: "2026-12-02 11:47:31"
---
# Before You Start

An application needs to obtain a PhotoAccessHelper instance before accessing or modifying the media data in an album. User personal data is involved in the PhotoAccessHelper module. Therefore, the application must also apply for the read and write permissions from the user. Unless otherwise specified, the APIs of the PhotoAccessHelper module are used in **pages/index.ets** of the project or other customized .ets files.

#### Obtaining a PhotoAccessHelper Instance

The application must use the [Context](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/application-context-stage) and the [getPhotoAccessHelper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-f#photoaccesshelpergetphotoaccesshelper) API to obtain a PhotoAccessHelper instance for accessing and modifying media data in albums, such as images and videos.

**How to Develop**

1. Import the photoAccessHelper module.
2. Call getUIContext().getHostContext() to obtain the application context.
3. Obtain a PhotoAccessHelper instance.

```
import { photoAccessHelper } from '@kit.MediaLibraryKit';
import { common } from '@kit.AbilityKit';

// The photoAccessHelper instance obtained here is a global object. Unless otherwise specified, the object obtained here is used in subsequent operations in this document. If an undefined error is reported, add the code snippet here.
// Obtain the context from the component and ensure that the return value of this.getUIContext().getHostContext() is UIAbilityContext.
@Entry
@Component
struct Index {
  @State outputText: string = 'Supported formats:\n';

  build() {
    Row() {
      Button('example').onClick(async () => {
        let context: Context = this.getUIContext().getHostContext() as common.UIAbilityContext;
        let phAccessHelper = photoAccessHelper.getPhotoAccessHelper(context);
      }).width('100%')
    }
    .height('90%')
  }
}
```

#### Requesting Permissions

Before requesting the permissions for the PhotoAccessHelper module, ensure that the [basic principles for using permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-permission-mgmt-overview#basic-principles-for-using-permissions) are met. The following permissions are required.

| Permission | Description | Authorization Mode |
| --- | --- | --- |
| ohos.permission.READ_IMAGEVIDEO | Allows an application to read images and videos in the media library. | user_grant |
| ohos.permission.WRITE_IMAGEVIDEO | Allows an application to read and write images and videos in the media library. | user_grant |
| ohos.permission.MEDIA_LOCATION | Allows an application to access geographical locations in the user's media file. | user_grant |

All of the preceding permissions use the user_grant authorization mode, which means that after the corresponding permissions are configured in the [module.json5 configuration file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file), the application must use the [abilityAccessCtrl.requestPermissionsFromUser](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#requestpermissionsfromuser9) API to check whether the current user has granted the permissions. If yes, the application can access and manipulate the data. Otherwise, display a dialog box to request user authorization.

**How to Develop**

1. The permissions mentioned earlier are restricted permissions, typically not granted to third-party applications. However, if you require these permissions in specific scenarios, submit relevant application materials and apply for permission certificates through AppGallery Connect (AGC). Before the application, refer to the Restricted Development Permissions to confirm the appropriate permission scenarios. Then, follow the steps outlined in Requesting Restricted Permissions to apply for the permissions.

Even if the user has granted the permission, the permission will still be checked before an API protected by the permission is called. The permission granted status should not be persisted, because the user can revoke the permission through the system application **Settings**.
