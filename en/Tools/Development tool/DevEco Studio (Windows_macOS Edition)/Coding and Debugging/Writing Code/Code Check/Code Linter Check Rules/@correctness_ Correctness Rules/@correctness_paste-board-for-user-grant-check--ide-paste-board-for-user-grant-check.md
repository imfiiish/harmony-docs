---
title: "@correctness/paste-board-for-user-grant-check"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-paste-board-for-user-grant-check
fileName: ide-paste-board-for-user-grant-check
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @correctness: Correctness Rules"
updated: "2026-12-03 06:51:58"
---
# @correctness/paste-board-for-user-grant-check

Check whether the pasteboard contains data before reading data from it.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@correctness/reasons-for-user-grant-check": "suggestion"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
import { pasteboard } from '@kit.BasicServicesKit';
import { abilityAccessCtrl, bundleManager, common, Permissions } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

const READ_PASTEBOARD: Permissions = 'ohos.permission.READ_PASTEBOARD';

export class GetDataWithPermission {
  private atManager: abilityAccessCtrl.AtManager = abilityAccessCtrl.createAtManager();

  private async checkPermission(permission: Permissions): Promise<boolean> {
    let tokenId: number = 0;
    try {
      const bundleInfo = await bundleManager.getBundleInfoForSelf(
        bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_APPLICATION
      );
      tokenId = bundleInfo.appInfo.accessTokenId;
    } catch (error) {
      const err = error as BusinessError;
      console.error(`Failed to get bundle info: ${err.code}, ${err.message}`);
      return false;
    }

    try {
      const grantStatus = await this.atManager.checkAccessToken(tokenId, permission);
      return grantStatus === abilityAccessCtrl.GrantStatus.PERMISSION_GRANTED;
    } catch (error) {
      const err = error as BusinessError;
      console.error(`Failed to check access token: ${err.code}, ${err.message}`);
      return false;
    }
  }

  private async requestPermission(permission: Permissions): Promise<boolean> {
    try {
      const context = getContext(this) as common.UIAbilityContext;
      const data = await this.atManager.requestPermissionsFromUser(context, ['ohos.permission.READ_PASTEBOARD']);
      return data.authResults[0] === abilityAccessCtrl.GrantStatus.PERMISSION_GRANTED;
    } catch (error) {
      const err = error as BusinessError;
      console.error(`Failed to request permission: ${err.code}, ${err.message}`);
      return false;
    }
  }

  async read(): Promise<void> {
    const isGranted = await this.checkPermission(READ_PASTEBOARD);

    if (!isGranted) {
      const granted = await this.requestPermission(READ_PASTEBOARD);
      if (!granted) {
        console.error ('The user denied the permission to read the pasteboard.');
        return;
      }
    }

    const pb = pasteboard.getSystemPasteboard();
    const hasData = await pb.hasData();

    if (!hasData) {
      console.info ('No data in the pasteboard');
      return;
    }

    try {
      const pasteData = await pb.getData();
      const text = pasteData.getPrimaryText();
      console.info('Pasteboard data: ' + text);
    } catch (err) {
      const error = err as BusinessError;
      console.error ('Failed to read the pasteboard: ${error.code}, ${error.message}');
    }
  }
}
```

#### Example of Incorrect Code

```
import { pasteboard } from '@kit.BasicServicesKit';
import { abilityAccessCtrl, bundleManager, common, Permissions } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

const READ_PASTEBOARD: Permissions = 'ohos.permission.READ_PASTEBOARD';

export class GetDataWithPermission {
  private atManager: abilityAccessCtrl.AtManager = abilityAccessCtrl.createAtManager();

  private async checkPermission(permission: Permissions): Promise<boolean> {
    let tokenId: number = 0;
    try {
      const bundleInfo = await bundleManager.getBundleInfoForSelf(
        bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_APPLICATION
      );
      tokenId = bundleInfo.appInfo.accessTokenId;
    } catch (error) {
      const err = error as BusinessError;
      console.error(`Failed to get bundle info: ${err.code}, ${err.message}`);
      return false;
    }

    try {
      const grantStatus = await this.atManager.checkAccessToken(tokenId, permission);
      return grantStatus === abilityAccessCtrl.GrantStatus.PERMISSION_GRANTED;
    } catch (error) {
      const err = error as BusinessError;
      console.error(`Failed to check access token: ${err.code}, ${err.message}`);
      return false;
    }
  }

  private async requestPermission(permission: Permissions): Promise<boolean> {
    try {
      const context = getContext(this) as common.UIAbilityContext;
      const data = await this.atManager.requestPermissionsFromUser(context, ['ohos.permission.READ_PASTEBOARD']);
      return data.authResults[0] === abilityAccessCtrl.GrantStatus.PERMISSION_GRANTED;
    } catch (error) {
      const err = error as BusinessError;
      console.error(`Failed to request permission: ${err.code}, ${err.message}`);
      return false;
    }
  }

  async read(): Promise<void> {
    const isGranted = await this.checkPermission(READ_PASTEBOARD);

    if (!isGranted) {
      const granted = await this.requestPermission(READ_PASTEBOARD);
      if (!granted) {
        console.error ('The user denied the permission to read the pasteboard.');
        return;
      }
    }

    const pb = pasteboard.getSystemPasteboard();
    try {
      const pasteData = await pb.getData();
      const text = pasteData.getPrimaryText();
      console.info('Pasteboard data: ' + text);
    } catch (err) {
      const error = err as BusinessError;
      console.error ('Failed to read the pasteboard: ${error.code}, ${error.message}');
    }
  }
}
```

#### Rule Set

```
plugin:@correctness/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
