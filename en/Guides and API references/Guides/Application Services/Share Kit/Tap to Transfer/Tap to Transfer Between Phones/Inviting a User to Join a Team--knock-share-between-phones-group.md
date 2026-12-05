---
title: "Inviting a User to Join a Team"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/knock-share-between-phones-group
fileName: knock-share-between-phones-group
lang: en
section: "Guides and API references > Guides > Application Services > Share Kit > Tap to Transfer > Tap to Transfer Between Phones"
updated: "2026-12-02 11:49:36"
---
# Inviting a User to Join a Team

#### Registering a Tap to Transfer Event Listener

Register a Tap to Transfer event listener on the page for inviting a user to join a team room.

**Figure 1** Example in landscape orientation

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/rWpHKrzbTS-_B9bOTl3dEQ/en-us_image_0000002828670487.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=59DD578903B0C1F4A1B00E54B88C857226773E3C31D0B68D9573670FAA1237CF)

**Figure 2** Example in portrait orientation

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/TMV_7Ih6TsCMgXFuV5yrdA/en-us_image_0000002800270600.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=73F6E67065EEB6AC9A1690ECE6AD8353C4366D02C074B6ABD66AE98C4FE80DF7)

#### Registering the sendOnly Attribute

If two users use Tap to Transfer to invite each other to join their team rooms at the same time, the two users cannot join each other's team room.

To address this issue, Share Kit provides the **sendOnly** attribute. For details, please refer to the **sendOnly** attribute of [SendCapabilityRegistry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#sendcapabilityregistry).

If the **sendOnly** attribute is enabled for both parties of Tap to Transfer, the sharing will be terminated and the users will be prompted to exit the current app on either device and try again. If the **sendOnly** attribute is not enabled for both parties, the sharing will be successful.

```
import { uniformTypeDescriptor as utd } from '@kit.ArkData';
import { systemShare, harmonyShare } from '@kit.ShareKit';
import { fileUri } from '@kit.CoreFileKit';

@Component
export default struct Index {
  aboutToAppear(): void {
    let capabilityRegistry: harmonyShare.SendCapabilityRegistry = {
      windowId: 999, // This is only an example. Replace it with the correct window ID.
      sendOnly: true, // Indicates that only data sending is supported. If the peer end also declares that only data sending is supported, the two-way sharing will fail.
    }
    harmonyShare.on('knockShare', capabilityRegistry, (sharableTarget: harmonyShare.SharableTarget) => {
      let uiContext: UIContext = this.getUIContext();
      let contextFaker: Context = uiContext.getHostContext() as Context;
      let filePath = contextFaker.filesDir + '/exampleKnock1.jpg'; // This is only an example. Replace it with the actual file path.
      let shareData: systemShare.SharedData = new systemShare.SharedData({
        utd: utd.UniformDataType.HYPERLINK,
        content: 'http://sharekit/example/hyperlink', // This is only an example. Replace it with the actual link to be shared.
        // Generate a widget template based on title, description, and thumbnailUri.
        thumbnailUri: fileUri.getUriFromPath(filePath),
        title: 'Title on the Tap to Transfer widget.',
        description: 'Description on the Tap to Transfer widget.'
      });
      sharableTarget.share(shareData);
    });
  }

  aboutToDisappear(): void {
    let capabilityRegistry: harmonyShare.SendCapabilityRegistry = {
      windowId: 999 // This is only an example. Replace it with the correct window ID.
    }
    // Unregister the knockShare event listener.
    harmonyShare.off('knockShare', capabilityRegistry);
  }

  build() {
  }
}
```

#### Setting a Preview Image for Inviting a User to a Team

For details about how to set a preview image, please refer to [Setting the Sharing Preview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/knock-share-between-phones-content#setting-the-sharing-preview).

#### Processing the Team Joining Link

When started by Share Kit, the target app can obtain the **want** data passed through the [onCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate) or [onNewWant](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onnewwant) callback. In the **want** data, **want.uri** is the link in the team joining invitation. The target app can process the team invitation logic based on the parameters contained in the link.

Sample code:

```
import { AbilityConstant, UIAbility, Want } from '@kit.AbilityKit';
import { window } from '@kit.ArkUI';

export default class EntryAbility extends UIAbility {
  async onWindowStageCreate(windowStage: window.WindowStage): Promise<void> {
    try {
      windowStage.loadContent('pages/Index');
    } catch (error) {
      console.error(`onWindowStageCreate error. Code: ${error?.code}, message: ${error?.message}`);
    }
  }

  onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void {
    console.info('EntryAbility onCreate invoked. uri: ', want.uri);
    // to do things.
  }

  onNewWant(want: Want, launchParam: AbilityConstant.LaunchParam): void {
    console.info('EntryAbility onNewWant invoked. uri: ', want.uri);
    // to do things.
  }
}
```

#### Stopping Sharing in Unexpected Scenarios

If sharing cannot continue due to an exception when the Tap to Transfer callback is triggered, the host app can stop the sharing.

For details, please refer to [Stopping Sharing in Unexpected Scenarios](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/knock-share-between-phones-content#stopping-sharing-in-unexpected-scenarios).
