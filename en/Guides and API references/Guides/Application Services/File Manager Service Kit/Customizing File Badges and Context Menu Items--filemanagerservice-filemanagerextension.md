---
title: "Customizing File Badges and Context Menu Items"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/filemanagerservice-filemanagerextension
fileName: filemanagerservice-filemanagerextension
lang: en
section: "Guides and API references > Guides > Application Services > File Manager Service Kit"
updated: "2026-12-02 11:48:19"
---
# Customizing File Badges and Context Menu Items

Starting from API version 26.0.1, custom file badges and context menu items are supported.

#### Use Cases

When users open the system file manager app, custom dynamic file badges provided by apps can be displayed in file directories. Custom menu items can also be displayed. Users can tap these menu items to access app-specific features.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/XmKR7KOrREyE9JKZrQ0G2g/en-us_image_0000002828670185.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=B08D6DF4311406F019D6649BF965A568C2119B427A7E5CE9323FC1254CA16BDE)

#### Constraints

- FileManagerExtensionAbility runs in a separate process and is started by the system file manager service. Apps are not allowed to start it directly.
- The display order of file badges follows the app installation order. The system queries only the 15 earliest-installed apps with registered file extension capabilities on the device. If the same file directory is monitored by multiple file extensions, only the badge returned by the FileManagerExtensionAbility of the earliest-installed app is displayed.
- Context menus support up to three levels of submenus.

#### API Description

| API | Description |
| --- | --- |
| [onCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-arkts-extensionability#oncreate)(want: Want): void | Called when **FileManagerExtensionAbility** is created. |
| [onDestroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-arkts-extensionability#ondestroy)(): void | Called before **FileManagerExtensionAbility** is destroyed. |
| [onObserveDir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-arkts-extensionability#onobservedir)(params: ObserveDirectoryParams): void | Called when the file manager app enters the specified directory. |
| [onStopObservingDir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-arkts-extensionability#onstopobservingdir)(params: ObserveDirectoryParams): void | Called when the file manager app leaves the specified directory. |
| [onQueryBadges](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-arkts-extensionability#onquerybadges)(params: QueryBadgesParams): Promise<QueryBadgesResult> | Called when the file manager app queries badges for files in the specified directory. |
| [onQueryMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-arkts-extensionability#onquerymenu)(params: QueryMenuParams): Promise<MenuConfig[]> | Called when the file manager app queries extension menu configurations for a context menu. |
| [onMenuAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-arkts-extensionability#onmenuaction)(params: MenuActionParams): Promise<void> | Called when a menu item is clicked. |
| [notifyBadgeChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/filemanagerservice-arkts-extensionability#notifybadgechange)(params: BadgeChangeNotify): void | Notifies the file manager of badge changes. |

#### Development Procedure

1. Import the required modules.
  ```
  import { FileManagerExtensionAbility } from '@kit.FileManagerServiceKit';
  ```
2. Create a class that extends **FileManagerExtensionAbility** and export it using export default. Implement the relevant callbacks to provide custom file badges and context menu items.
  ```
  import { fileManagerService } from '@kit.FileManagerServiceKit';
  import Want from '@ohos.app.ability.Want';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { FileManagerExtensionAbility } from '@kit.FileManagerServiceKit';
  
  const DOMAIN = 0x0000;
  const TAG = 'MyExtensionAbility';
  
  /**
   * onCreate/onDestroy/onObserveDir/onStopObservingDir/onQueryBadges/onQueryMenu/onMenuAction API, which is called back by the file manager app as required.
   * The notifyBadgeChange API is called by developers. When a file changes, you need to call the notifyBadgeChange API to listen for the file change and notify the file manager app to update the badge.
   */
  export default class MyExtensionAbility extends FileManagerExtensionAbility {
  
    onCreate(want: Want): void {
      hilog.info(DOMAIN, TAG,"MyExtensionAbility onCreate, want = " + JSON.stringify(want));
    }
  
    onDestroy(): void {
      hilog.info(DOMAIN, TAG,"MyExtensionAbility onDestroy");
    }
  
    onObserveDir(params: fileManagerService.ObserveDirectoryParams): void {
      // Notify you that the file manager app has entered a directory.
      hilog.info(DOMAIN, TAG,"MyExtensionAbility onObserveDir, param = " + JSON.stringify(params));
    }
  
    onStopObservingDir(params: fileManagerService.ObserveDirectoryParams): void {
      hilog.info(DOMAIN, TAG,"MyExtensionAbility onStopObservingDir, param = " + JSON.stringify(params));
    }
  
    onQueryBadges(params: fileManagerService.QueryBadgesParams): Promise<fileManagerService.QueryBadgesResult> {
      hilog.info(DOMAIN, TAG,"MyExtensionAbility onQueryBadges, param = " + JSON.stringify(params));
      const badges: fileManagerService.FileBadge[] = [];
      badges.push({ uri: "file://docs/storage/Users/currentUser/Documents/example.txt", icon: String($r('app.media.add').id) });
      badges.push({ uri: "file://docs/storage/Users/currentUser/Documents/readme.txt", icon: String($r('app.media.add').id) });
      const result: fileManagerService.QueryBadgesResult = { isMemberOf: true, badges };
      return Promise.resolve(result);
    }
  
    onQueryMenu(params: fileManagerService.QueryMenuParams): Promise<fileManagerService.MenuConfig[]> {
      hilog.info(DOMAIN, TAG,"MyExtensionAbility onQueryMenu, param = " + JSON.stringify(params));
      let menu :fileManagerService.MenuConfig = {
        icon: String($r('app.media.add').id),
        description: "Create,"
        menuId: 1,
        submenu: [],
      }
      return Promise.resolve([menu]);
    }
  
    onMenuAction(params: fileManagerService.MenuActionParams): Promise<void> {
      hilog.info(DOMAIN, TAG,"MyExtensionAbility onMenuAction, param = " + JSON.stringify(params));
      return Promise.resolve();
    }
  
    // Implement a custom method to notify the file manager app that file badges need to be updated.
    sendFileStateChangeMsg() {
      this.notifyBadgeChange({
        badges: [
          { uri: 'file://docs/storage/Users/currentUser/Documents/example.txt', icon: String($r('app.media.add').id) }
        ]
      });
    }
  }
  ```
3. Register the extension class in the module's **module.json5** file and set its type to fileManager.
  ```
  "extensionAbilities": [
    {
      "name": "FileServiceExtAbility",
      "srcEntry": "./ets/MyExtensionAbility/MyExtensionAbility.ets",
      "type": "fileManager",
      "exported": true,
      "metadata": []
    }
  ]
  ```
