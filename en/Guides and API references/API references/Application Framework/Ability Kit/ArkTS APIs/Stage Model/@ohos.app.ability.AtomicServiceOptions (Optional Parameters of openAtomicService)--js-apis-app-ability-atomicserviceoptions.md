---
title: "@ohos.app.ability.AtomicServiceOptions (Optional Parameters of openAtomicService)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-atomicserviceoptions
fileName: js-apis-app-ability-atomicserviceoptions
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Stage Model"
updated: "2026-12-02 11:57:57"
---
# @ohos.app.ability.AtomicServiceOptions (Optional Parameters of openAtomicService)

**AtomicServiceOptions** is used as an input parameter of [openAtomicService()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#openatomicservice12) to carry arguments. It inherits from [StartOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-startoptions).

The initial APIs of this module are supported since API version 12. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in the stage model.

#### Modules to Import

```
import { AtomicServiceOptions } from '@kit.AbilityKit';
```

#### AtomicServiceOptions

#### Properties

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| [flags](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-wantconstant#flags) | number | No | Yes | Mode in which the system processes the startup. For example, **wantConstant.Flags.FLAG_INSTALL_ON_DEMAND** indicates that the installation-free capability is used. |
| parameters | Record<string, Object> | No | Yes | Additional parameters. For details, see the **parameters** field in [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want). |
| completionHandlerForAtomicService20+ | [CompletionHandlerForAtomicService](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-completionhandlerforatomicservice) | No | Yes | Operation class for receiving the result of opening an atomic service. **Atomic service API**: This API can be used in atomic services since API version 20. |

**Example**

```
import { UIAbility, AtomicServiceOptions, common, wantConstant, CompletionHandlerForAtomicService, FailureCode } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

export default class EntryAbility extends UIAbility {
  onForeground() {
    let completionHandler: CompletionHandlerForAtomicService = {
      onAtomicServiceRequestSuccess(appId: string) {
        hilog.info(0x0000, 'testTag', `appId:${appId}`);
      },
      onAtomicServiceRequestFailure(appId: string, failureCode: FailureCode, failureMessage: string) {
        hilog.info(0x0000, 'testTag', `appId:${appId}, failureCode:${failureCode}, failureMessage:${failureMessage}`);
      }
    };

    let options: AtomicServiceOptions = {
      flags: wantConstant.Flags.FLAG_INSTALL_ON_DEMAND,
      parameters: {
        'demo.result': 123456
      },
      completionHandlerForAtomicService: completionHandler
    };

    try {
      let appId: string = '6918661953712445909'; // Use the actual appId.
      this.context.openAtomicService(appId, options)
        .then((result: common.AbilityResult) => {
          // Carry out normal service processing.
          console.info('openAtomicService succeed');
        })
        .catch((err: BusinessError) => {
          // Process service logic errors.
          console.error(`openAtomicService failed, code is ${err.code}, message is ${err.message}`);
        });
    } catch (err) {
      // Process input parameter errors.
      let code = (err as BusinessError).code;
      let message = (err as BusinessError).message;
      console.error(`openAtomicService failed, code is ${code}, message is ${message}`);
    }
  }
}
```
