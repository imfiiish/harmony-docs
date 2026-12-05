---
title: "How do I fix the 'Resource id invalid' error reported when calling resourceManager.getStringResource?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-package-structure-18
fileName: faqs-package-structure-18
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Package Structure"
updated: "2026-05-15 01:46:29"
---
# How do I fix the "Resource id invalid" error reported when calling resourceManager.getStringResource?

**Symptom**

Calling **this.resourceManager.getStringResource($r('app.string.PlayCount').id)** returns an error.

Error message: Resource id invalid

Error code: 9001001

SourceCode: returnResource = this.context.resourceManager.getStringSync(id)

**Possible Causes**

The provided ID does not exist; the corresponding context is not created.

**Solution**

Create a context for the target module using its module name, and then use **getStringByNameSync** to obtain the resource by name. This ensures the correct resource is accessed with the appropriate context. The sample code is as follows:

```
import { common, application } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { JSON } from '@kit.ArkTS';

@Entry
@Component
struct Index {
  private context = this.getUIContext().getHostContext() as common.UIAbilityContext;

  build() {
    Column() {
      Button()
        .onClick(() => {
          // Create a context based on the module name
          let moduleName: string = 'library';
          application.createModuleContext(this.context, moduleName)
            .then((data: common.Context) => {
              console.info(`CreateModuleContext success, data: ${JSON.stringify(data)}`);
              if (data !== null) {
                this.getUIContext().getPromptAction().showToast({
                  message: ('get Context success')
                });
              }

              // Then run getStringByNameSync to obtain the string corresponding to the specified resource name
              try {
                let str = data.resourceManager.getStringByNameSync('shared_desc');
                console.info(`getStringByNameSync, data: ${JSON.stringify(str)}`);
              } catch (error) {
                let code = (error as BusinessError).code;
                let message = (error as BusinessError).message;
                console.error(`getStringByNameSync failed, error code: ${code}, message: ${message}.`);
              }
            })
            .catch((err: BusinessError) => {
              console.error(`CreateModuleContext failed, err code:${err.code}, err msg: ${err.message}`);
            });
        })
    }
  }
}
```

**Reference**

[Context (Stage Model)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/application-context-stage), [Obtaining the Context of Other Modules in the Current Application](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/application-context-stage#obtaining-context-of-another-module-in-the-current-application-module-level-context), [getStringByNameSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resource-manager#getstringbynamesync9)
