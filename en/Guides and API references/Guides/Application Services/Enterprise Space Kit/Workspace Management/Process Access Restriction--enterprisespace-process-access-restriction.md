---
title: "Process Access Restriction"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisespace-process-access-restriction
fileName: enterprisespace-process-access-restriction
lang: en
section: "Guides and API references > Guides > Application Services > Enterprise Space Kit > Workspace Management"
updated: "2026-12-02 11:48:58"
---
# Process Access Restriction

Since API version 6.0.1(21), apps can configure access control for system service processes on background user data.

#### Use Cases

Enterprise Space Kit allows apps to restrict system service processes from accessing background user data and obtain the status of system service processes that cannot access background user data. In addition, apps can obtain, add, and delete the list of system service processes that are restricted from accessing background user data.

#### API Description

For details about these APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisespace-spacemanager).

| API | Description |
| --- | --- |
| [setRestrictedAccessBackgroundUserdata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisespace-spacemanager#setrestrictedaccessbackgrounduserdata)(userData: [UserDataEnum](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisespace-spacemanager#userdataenum), enable: boolean): Promise<void> | Sets whether to restrict system service processes from accessing background user data. |
| [getRestrictedAccessBackgroundUserdataStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisespace-spacemanager#getrestrictedaccessbackgrounduserdatastatus)(userData: [UserDataEnum](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisespace-spacemanager#userdataenum)): Promise<boolean> | Checks whether system service processes are restricted from accessing background user data. |
| [getRestrictedAccessBackgroundUserdataProcessList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisespace-spacemanager#getrestrictedaccessbackgrounduserdataprocesslist)(userData: [UserDataEnum](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisespace-spacemanager#userdataenum)): Promise<[ProcessConfigInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisespace-spacemanager#processconfiginfo)[]> | Obtains the list of system service processes that are restricted from accessing background user data. |
| [addRestrictedAccessBackgroundUserdataProcessList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisespace-spacemanager#addrestrictedaccessbackgrounduserdataprocesslist)(userData: [UserDataEnum](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisespace-spacemanager#userdataenum), processName: string, disallowPaths?: string[]): Promise<void> | Adds a list of user data paths that a system service process is restricted from accessing. |
| [deleteRestrictedAccessBackgroundUserdataProcessList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisespace-spacemanager#deleterestrictedaccessbackgrounduserdataprocesslist)(userData: [UserDataEnum](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisespace-spacemanager#userdataenum), processName: string): Promise<void> | Deletes the list of user data paths that a system service process is restricted from accessing. |

#### Development Procedure

1. Import the dependent modules of the process access restriction API.
  ```
  import { spaceManager } from '@kit.EnterpriseSpaceKit';
  import { ErrCode } from '../../common/ErrCode';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Encapsulate the process access restriction API.
  ```
  const TAG = '[Sample_SpaceManagerSample]';
  const DOMAIN = 0xF811;
  
  export class RestrictedAccessProcessApi {
    static async setRestrictedAccessBackgroundUserdata(
      userData: spaceManager.UserDataEnum, enable: boolean): Promise<number> {
      try {
        await spaceManager.setRestrictedAccessBackgroundUserdata(userData, enable)
        hilog.info(DOMAIN, TAG,
          `Succeeded in setting restricted access background user data. userData:${userData},enable:${enable}`);
        return ErrCode.OK;
      } catch (err) {
        hilog.error(DOMAIN, TAG,
          `Failed to set restricted access background user data. Code:${err.code},message:${err.message}`);
        return ErrCode.ERR;
      }
    }
  
    static async getRestrictedAccessBackgroundUserdataStatus(
      userData: spaceManager.UserDataEnum): Promise<boolean | undefined> {
      try {
        const status: boolean = await spaceManager.getRestrictedAccessBackgroundUserdataStatus(userData);
        hilog.info(DOMAIN, TAG, `Succeeded in getting restricted access background user data status. status:${status}`);
        return status;
      } catch (err) {
        hilog.error(DOMAIN, TAG,
          `Failed to get restricted access background user data status. Code:${err.code},message:${err.message}`);
        return undefined;
      }
    }
  
    static async getRestrictedAccessBackgroundUserdataProcessList(
      userData: spaceManager.UserDataEnum): Promise<spaceManager.ProcessConfigInfo[]> {
      try {
        let processConfigInfo: spaceManager.ProcessConfigInfo[] =
          await spaceManager.getRestrictedAccessBackgroundUserdataProcessList(userData);
        hilog.info(DOMAIN, TAG, 'Succeeded in getting restricted access background user data process list.');
        return processConfigInfo;
      } catch (err) {
        hilog.error(DOMAIN, TAG, `Failed to get restricted access background user data process list.
          Code:${err.code},message:${err.message}`);
        return [];
      }
    }
  
    static async addRestrictedAccessBackgroundUserdataProcessList(
      userData: spaceManager.UserDataEnum, processName: string, disallowPaths: string[]): Promise<number> {
      try {
        await spaceManager.addRestrictedAccessBackgroundUserdataProcessList(userData, processName, disallowPaths);
        hilog.info(DOMAIN, TAG, `Succeeded in adding restricted access background user data process list`);
        return ErrCode.OK;
      } catch (err) {
        hilog.error(DOMAIN, TAG,
          `Failed to add restricted access background user data process list.Code:${err.code},message:${err.message}`);
        return ErrCode.ERR;
      }
    }
  
    static async deleteRestrictedAccessBackgroundUserdataProcessList(
      userData: spaceManager.UserDataEnum, processName: string): Promise<number> {
      try {
        await spaceManager.deleteRestrictedAccessBackgroundUserdataProcessList(userData, processName);
        hilog.info(DOMAIN, TAG, `Succeeded in deleting restricted access background user data process list`);
        return ErrCode.OK;
      } catch (err) {
        hilog.error(DOMAIN, TAG,
          `Failed to delete restricted access background user data process list.Code:${err.code},message:${err.message}`);
        return ErrCode.ERR;
      }
    }
  }
  ```
3. Import the dependencies related to implementation of the process access restriction service.
  ```
  import { router } from '@kit.ArkUI';
  import { spaceManager } from '@kit.EnterpriseSpaceKit';
  import { ErrCode } from '../../common/ErrCode';
  import { RestrictedAccessProcessApi } from '../api/RestrictedAccessprocessApi'
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
4. Implement the process access restriction service.
  ```
  const TAG = '[Sample_SpaceManagerSample]';
  const DOMAIN = 0xF811;
  
  @Entry
  @Component
  struct RestrictedAccessProcessPage {
    async setRestrictedAccessBackgroundUserdata() {
      const userData: spaceManager.UserDataEnum = spaceManager.UserDataEnum.ENTERPRISE;
      const enable: boolean = false;
      if (await RestrictedAccessProcessApi.setRestrictedAccessBackgroundUserdata(userData, enable) !== ErrCode.OK) {
        // Handle exceptions.
        hilog.error(DOMAIN, TAG, 'Failed to set restricted access background user data!');
        return;
      }
      // Process the post-logic.
    }
  
    async getRestrictedAccessBackgroundUserdataStatus() {
      const userData: spaceManager.UserDataEnum = spaceManager.UserDataEnum.ENTERPRISE;
      let enable: boolean | undefined =
        await RestrictedAccessProcessApi.getRestrictedAccessBackgroundUserdataStatus(userData);
      if (enable === undefined) {
        // Handle exceptions.
        hilog.error(DOMAIN, TAG, 'Failed to get restricted access background user data status!');
        return;
      }
      // Process the post-logic.
    }
  
    async addRestrictedAccessBackgroundUserdataProcessList() {
      const userData: spaceManager.UserDataEnum = spaceManager.UserDataEnum.ENTERPRISE;
      const processName: string = 'testSa'; // Restricted process name, which is passed by the user.
      const disallowPaths: string[] = ['path']; // Restricted access path, which is passed by the user.
      if (await RestrictedAccessProcessApi.addRestrictedAccessBackgroundUserdataProcessList(
          userData, processName, disallowPaths) !== ErrCode.OK) {
        // Process the exception logic.
        hilog.error(DOMAIN, TAG, 'Failed to add restricted access background user data process list!');
        return;
      }
      // Process the post-logic.
    }
  
    async getRestrictedAccessBackgroundUserdataProcessList() {
      const userData: spaceManager.UserDataEnum = spaceManager.UserDataEnum.ENTERPRISE;
      let processConfigInfo: spaceManager.ProcessConfigInfo[] =
        await RestrictedAccessProcessApi.getRestrictedAccessBackgroundUserdataProcessList(userData);
      // Process the post-logic.
    }
  
    async deleteRestrictedAccessBackgroundUserdataProcessList() {
      const userData: spaceManager.UserDataEnum = spaceManager.UserDataEnum.ENTERPRISE;
      const processName: string = 'testSa'; // Restricted process name, which is passed by the user.
      if (await RestrictedAccessProcessApi.deleteRestrictedAccessBackgroundUserdataProcessList(userData, processName) !==
          ErrCode.OK) {
        // Process the exception logic.
        hilog.error(DOMAIN, TAG, 'Failed to delete restricted access background user data process list!');
        return;
      }
      // Process the post-logic.
    }
  
    build() {
      Column() {
        Row() {
          Button($r('app.string.setRestrictedAccessBackgroundUserdata'))
            .buttonCommonStyle()
            .onClick(() => {
              this.setRestrictedAccessBackgroundUserdata();
            })
        }
  
        Row() {
          Button($r('app.string.getRestrictedAccessBackgroundUserdataStatus'))
            .buttonCommonStyle()
            .onClick(() => {
              this.getRestrictedAccessBackgroundUserdataStatus();
            })
        }
  
        Row() {
          Button($r('app.string.getRestrictedAccessBackgroundUserdataProcessList'))
            .buttonCommonStyle()
            .onClick(() => {
              this.getRestrictedAccessBackgroundUserdataProcessList();
            })
        }
  
        Row() {
          Button($r('app.string.addRestrictedAccessBackgroundUserdataProcessList'))
            .buttonCommonStyle()
            .onClick(() => {
              this.addRestrictedAccessBackgroundUserdataProcessList();
            })
        }
  
        Row() {
          Button($r('app.string.deleteRestrictedAccessBackgroundUserdataProcessList'))
            .buttonCommonStyle()
            .onClick(() => {
              this.deleteRestrictedAccessBackgroundUserdataProcessList();
            })
        }
  
        Row() {
          Button($r('app.string.back'))
            .buttonCommonStyle()
            .onClick(() => {
              router.back();
            })
        }
      }
    }
  }
  
  @Extend(Button)
  function buttonCommonStyle() {
    .width(400)
    .height(50)
    .backgroundColor('#6366F1')
    .fontColor('#FFFFFF')
    .fontSize(14)
    .margin({ left: 20, bottom: 5 })
  }
  ```
