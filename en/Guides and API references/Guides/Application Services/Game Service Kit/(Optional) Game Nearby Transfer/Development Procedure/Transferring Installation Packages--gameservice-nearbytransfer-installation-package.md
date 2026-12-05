---
title: "Transferring Installation Packages"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-nearbytransfer-installation-package
fileName: gameservice-nearbytransfer-installation-package
lang: en
section: "Guides and API references > Guides > Application Services > Game Service Kit > (Optional) Game Nearby Transfer > Development Procedure"
updated: "2026-12-02 11:49:31"
---
# Transferring Installation Packages

The nearby transfer capability enables players who have installed a game to transfer the game installation package to players who have not installed the game via Tap to Transfer or Grab & drop, improving the efficiency of game distribution.

In the current version, the nearby transfer capability supports two methods for transferring the installation package: without integrating Game Service Kit and with integrating Game Service Kit.

- The nearby transfer capability cannot be used to transfer installation packages of paid games, test games, and games for early access.
- In the current version, transferring the installation package without integrating Game Service Kit can only be done via Tap-to-Transfer on mobile phones. If the mobile phone version does not support this method, no response will be given after a Tap-to-Transfer attempt, and the transfer cannot be completed.

#### Transferring the Installation Package Without Integrating Game Service Kit

Starting from version 26.0.0, the nearby game transfer service allows players to transfer the game installation package via Tap-to-Transfer on mobile phones even when you have not integrated the installation package transfer capability.

#### User Experience

1. After the game is launched on the sender, the sender can trigger installation package transfer to the receiver from any in-game screen through [Tap to Transfer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/knock-share-between-phones-overview).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/m0gqeh-yT5e8YFStHo5RLw/en-us_image_0000002828550275.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=0933283E8E629423A7BB6A2443C5D2C821EFD677371697B31D998AE86B69D2CA)
2. If the game has already been installed on the receiver, it will be opened.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/C988Jhp7TcOiNWPemS7hWA/en-us_image_0000002828670205.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6CD841BAD10C7E9B88186612725D790FD66A8D10BAB6BB55ED71B5A780B9E5C)

#### Integrating Game Service Kit to Transfer the Installation Package

Starting from version 6.1.0(23), the nearby game transfer service supports installation package transfer via Tap to Transfer or Grab & drop after you integrate the installation package transfer capability.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/SvLLJn0OTg-putPhgNRZsQ/en-us_image_0000002800270314.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=6B93EBEAD27DCC6757268C1C7367369784B6D5B07C87B4DD8C1847B31B2F2FCB)

1. After a game is started on the sender, the sender triggers installation package transfer to the receiver through [Tap to Transfer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/knock-share-between-phones-overview) or [Grab & drop](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gestures-share-overview).
2. The sender calls [create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransfercreate) to create an installation package transfer task.
3. After the task is created, the game calls [onRemoteInstallationInfoNotify](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransferonremoteinstallationinfonotify) to register a listener for the remote installation information event.
4. The game app obtains the **linkingForInstallation** address required for installing the game.
5. The game app starts Game Service on the receiver through the **linkingForInstallation** address.
6. The receiver sends a message indicating whether the game is installed. The sender receives a listener callback for the remote installation information event through [onRemoteInstallationInfoNotify](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransferonremoteinstallationinfonotify).
7. The process varies depending on whether the game has been installed on the receiver.
  - If the game has not been installed on the receiver:
    1. The sender sends the game installation package.
    2. The receiver checks whether GameCenter has been installed. If not, the receiver installs GameCenter automatically.
    3. The receiver starts GameCenter and opens the game details page.
    4. The receiver receives the installation package, installs the game, and starts the game.
    5. GameCenter on the receiver sends the game installation result to Game Service on the receiver.
    6. Game Service on the receiver is automatically closed.
  - If the game has been installed on the receiver:
    The sender calls [destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransferdestroy) to destroy the nearby transfer service and checks whether resource package transfer is required. If resource package transfer is required, the sender creates a resource package transfer task. For details, please refer to [Transferring Resource Packages](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-nearbytransfer-resource-package). The receiver starts the game.
  - The **destroy** API will clear received data. Ensure that the received data has been processed or transferred before you call this API.
  - Each call to the [create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransfercreate) API by either the sender or receiver will automatically clear its own historical data.

#### API Description

For details about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer).

| API | Description |
| --- | --- |
| [create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransfercreate)(createParameters: CreateParameters): Promise<CreateResult> | Creates a nearby transfer service for the game. |
| [onRemoteInstallationInfoNotify](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransferonremoteinstallationinfonotify)(callback: Callback<RemoteInstallationInfo>): void | Subscribes to the remote installation information event. |
| [offRemoteInstallationInfoNotify](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransferoffremoteinstallationinfonotify)(callback?: Callback<RemoteInstallationInfo>): void | Unsubscribes from the remote installation information event. |
| [destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransferdestroy)(): Promise<void> | Destroys the nearby transfer service created for the game. |

#### Integration Procedure

1. Import Game Service Kit, Share Kit, and common modules.
  ```
  import { uniformTypeDescriptor } from '@kit.ArkData';
  import { systemShare, harmonyShare } from '@kit.ShareKit';
  import { fileUri } from '@kit.CoreFileKit';
  import { gameNearbyTransfer } from '@kit.GameServiceKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { common } from '@kit.AbilityKit';
  ```
2. Define the methods for registering and unregistering Tap to Transfer and Grab & drop event listeners. (When receiving a Grab & drop event callback, you are advised to call the [sharableTarget.share()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#share) method to initiate sharing within 3 seconds. Otherwise, the sharing may time out and fail.)
  ```
  private immersiveListening() {
    harmonyShare.on('knockShare', this.immersiveCallback);
    harmonyShare.on('gesturesShare', this.immersiveCallback);
  }
  
  private immersiveDisablingListening() {
    harmonyShare.off('knockShare', this.immersiveCallback);
    harmonyShare.off('gesturesShare', this.immersiveCallback);
  }
  
  private immersiveCallback = async (sharableTarget: harmonyShare.SharableTarget) => {
    try {
      let result = await this.create();
      if (!result) {
        sharableTarget?.reject(harmonyShare.SharableErrorCode.NO_CONTENT_ERROR);
        return;
      }
      let uiContext: UIContext = this.getUIContext();
      let contextFaker: Context = uiContext.getHostContext() as Context;
      let filePath = contextFaker.filesDir + '/exampleKnock1.jpg'; // This is only an example. Replace it with the correct file path.
      // Construct the data to be shared.
      let shareData: systemShare.SharedData = new systemShare.SharedData({
        utd: uniformTypeDescriptor.UniformDataType.HYPERLINK,
        content: result,
        thumbnailUri: fileUri.getUriFromPath(filePath),
        title: 'Nearby Transfer',
        description: 'For installation package transfer.'
      });
      // Initiate sharing.
      sharableTarget?.share(shareData);
    } catch (err) {
      sharableTarget?.reject(harmonyShare.SharableErrorCode.NO_CONTENT_ERROR);
      hilog.error(0x0000, '[nearby]', `Failed to share the installation package ${err}`);
    }
  };
  ```
3. After receiving a Tap to Transfer or Grab & drop event callback, call the [create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransfercreate) API to create an installation package transfer task, and then register an [onRemoteInstallationInfoNotify](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransferonremoteinstallationinfonotify) callback.
  The [create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransfercreate) API is the prerequisite for calling other APIs. Not creating a nearby transfer service or failing to do so will result in the failure of other API calls.
  ```
  public async create(): Promise<string | undefined> {
    let uiAbilityContext = this.getUIContext()?.getHostContext() as common.UIAbilityContext;
    let initParam: gameNearbyTransfer.CreateParameters = {
      abilityName: uiAbilityContext.abilityInfo.name,
      moduleName: uiAbilityContext.abilityInfo.moduleName,
      contentType: gameNearbyTransfer.ContentType.INSTALLATION_PACKAGE, // Specify the transfer content type as installation package.
      gameLinking: 'nearbytransfer://com.huawei.nearbytransferdemo?type=nearbyTransfer' // Specify the game's deep link for installation package transfer.
    };
    try {
      let createResult = await gameNearbyTransfer.create(initParam);
      try {
        gameNearbyTransfer.onRemoteInstallationInfoNotify(remoteCallBack);
      } catch (error) {
        let err = error as BusinessError;
        hilog.error(0x0000, 'nearby',
          `Failed to subscribe offRemoteInstallationInfoNotify error. Code: ${err.code}, message: ${err.message}`);
      }
      hilog.info(0x0000, '[nearby]', `create success linking: ${createResult.linkingForInstallation}`);
      return createResult.linkingForInstallation;
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(0x0000, 'nearby', `create failed. Code: ${err.code}, message: ${err.message}`);
      return undefined;
    }
  }
  
  function remoteCallBack(callback: gameNearbyTransfer.RemoteInstallationInfo) {
    // Whether the game has been installed on the receiver.
    hilog.info(0x0000, 'nearby', `remoteInstallationInfoNotify ${callback.installed}`);
  }
  ```
4. When a user enters a page that contains shareable content, register the Tap to Transfer or Grab & drop event listener. When the user leaves the page (including when the app moves to the background), deregister the Tap to Transfer or Grab & drop event listener.
  ```
  onPageShow(): void {
    this.immersiveListening();
  }
  
  onPageHide(): void {
    this.immersiveDisablingListening();
  }
  ```
5. After the receiver receives the installation package, the sender calls the [destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-nearbytransfer#gamenearbytransferdestroy) API to destroy the service. To use the nearby transfer service after it is destroyed, you need to [register sender-side callbacks](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-nearbytransfer-resource-package#registering-callbacks-performed-by-the-sender) again.
  ```
  public destroy(): void {
    try {
      gameNearbyTransfer.offRemoteInstallationInfoNotify(remoteCallBack);
      gameNearbyTransfer.destroy().then(() => {
        hilog.info(0x0000, 'nearby', `destroy success`);
      }).catch((err: BusinessError) => {
        hilog.error(0x0000, 'nearby', `destroy failed. Code: ${err.code}, message: ${err.message}`);
      });
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(0x0000, 'nearby', `destroy exception. Code: ${err.code}, message: ${err.message}`);
    }
  }
  
  function remoteCallBack(callback: gameNearbyTransfer.RemoteInstallationInfo) {
    // Whether the game has been installed on the receiver.
    hilog.info(0x0000, 'nearby', `remoteInstallationInfoNotify ${callback.installed}`);
  }
  ```
