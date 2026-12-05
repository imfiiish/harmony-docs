---
title: "Migration for Widget State Variables"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-v1-v2-migration-card
fileName: arkts-v1-v2-migration-card
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > UI Paradigm State Management > State Management V1 to V2 Migration Guide > State Management V1 to V2 Migration"
updated: "2026-12-02 11:52:37"
---
# Migration for Widget State Variables

Starting from API version 23, ArkTS widgets support development with state management V2. You are advised to use [V2 decorators](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-overview#state-management-v2-decorators) instead of [V1 decorators](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-overview#state-management-v1-decorators) for state management, to achieve better component rendering performance and state synchronization capabilities.

The state management migration for widgets is largely consistent with that for common app pages. For migration of general scenarios such as intra-component and data object state variables, see [Migration for Component State Variables](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-v1-v2-migration-inner-component) and [Migration for Data Object State Variables](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-v1-v2-migration-inner-class). This document only describes the differences specific to widgets, namely the data receiving mechanism between the widget provider and the widget UI.

The following table compares the scenarios:

| Widget Scenario | V1 Decorator | V2 Decorator |
| --- | --- | --- |
| Widget entry component | [@Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#component) | [@ComponentV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#componentv2) |
| Receiving refresh data from the widget provider | [@LocalStorageProp](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localstorage#localstorageprop) | [@Local](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-local), [@Provider](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-provider-and-consumer), etc. |
| Widget internal state variable | [@State](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state) | [@Local](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-local) |
| Nested data object | [@Observed](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-observed-and-objectlink)/[@ObjectLink](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-observed-and-objectlink) | [@ObservedV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-observedv2-and-trace)/[@Trace](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-observedv2-and-trace) |

#### Differences in Widget Data Receiving Mechanism

The widget UI (widget page) runs in the system's widget rendering service process and is independent of the widget provider app (**FormExtensionAbility**). Data interaction between the two can only be achieved through the [updateForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formprovider#formproviderupdateform) API. The widget provider calls **updateForm** to push data, and the widget UI refreshes after receiving the data.

The core difference between V1 and V2 in data receiving lies in the matching rules:

- V1: The widget UI receives refresh data through @LocalStorageProp. The matching is based on the key parameter of the @LocalStorageProp decorator, meaning @LocalStorageProp('title') matches the field with the key 'title' in the updateForm data. The widget entry component must use @Entry(storage) to pass in a LocalStorage instance.
- V2: The widget UI supports directly receiving refresh data through notifiable state decorators such as @Local and @Provider. The matching is based on the variable name, meaning @Local title matches the field with the key 'title' in the updateForm data. The widget entry component only needs to use @Entry, without passing in a LocalStorage instance.

#### Constraints

- Widgets support only some components, events, animations, data management, and state management capabilities of the [ArkTS declarative development paradigm](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-page-overview). During development, pay attention to whether a related API is marked with "widget capability" (for example, starting from API version 12, this API is supported in ArkTS widgets).
- The V2 decorators supported by widgets are subject to the "widget capability" annotation of the API. If a V2 API is not marked as supported in ArkTS widgets, it is unavailable in widgets.
- After the widget entry component is migrated to [@ComponentV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#componentv2), @ComponentV2 does not support **LocalStorage**-related capabilities. In the widget scenario, **updateForm** refresh data can be directly notified to V2 state decorators such as @Local and @Provider by variable name, so the widget entry component no longer needs to use **LocalStorage**.
- For more widget development constraints, see [ArkTS Widget Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-form-overview#constraints).

#### Widget Data Reception Migration

**Migration rules:**

- The entry component is migrated from @Entry(storage) @Component to @Entry @ComponentV2, eliminating the need to create and pass in a LocalStorage instance.
- @LocalStorageProp is migrated to V2 state decorators such as @Local (for intra-component use) or @Provider (for cross-component sharing) as needed.
- During migration, ensure that the variable names of V2 decorators match the key values pushed by the widget provider's updateForm data. If the key parameter of @LocalStorageProp in the original V1 code differs from the variable name, unify them to the same name during migration.
- The updateForm call logic of the widget provider's FormExtensionAbility does not need to be modified.

Take the active widget refresh scenario as an example: The widget displays a title and details. After the user taps the refresh button, a message event is triggered through [postCardAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-postcardaction#postcardaction-1). In the [onFormEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formextensionability#formextensionabilityonformevent) callback, **FormExtensionAbility** calls **updateForm** to refresh the widget data.

**V1 implementation code**:

The widget entry component uses @Entry(storage) to pass in LocalStorage, and receives the refresh data through @LocalStorageProp('title') and @LocalStorageProp('detail'), with matching based on the decorator's input key value.

```
// Create a LocalStorage instance to pass refresh data between the widget entry component and the card provider.
let storage = new LocalStorage();

// Pass in a LocalStorage instance through @Entry for the V1 widget entry component to receive data pushed by the widget provider's updateForm.
@Entry(storage)
@Component
struct WidgetCardV1 {
  // Match the corresponding fields in the updateForm data through the input key value of @LocalStorageProp.
  // The input parameter key 'title' here matches the field with the key 'title' in the updateForm data.
  @LocalStorageProp('title') title: string = 'Default title';
  @LocalStorageProp('detail') detail: string = 'Default detail';

  build() {
    Column() {
      Column() {
        Text(this.title)
          .fontSize(14)
          .margin({ top: '8%', left: '10%' })
        Text(this.detail)
          .fontSize(12)
          .margin({ top: '5%', left: '10%' })
      }
      .width('100%')
      .height('50%')
      .alignItems(HorizontalAlign.Start)

      Button('update')
        .margin({ top: '15%' })
        .onClick(() => {
          // Tap the button to trigger a message event through postCardAction.
          // This event is received by the onFormEvent callback of the card provider FormExtensionAbility.
          postCardAction(this, {
            'action': 'message',
            'params': { 'msgTest': 'messageEvent' }
          });
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

**Migration from V1 to V2:**

The entry component is migrated to @Entry @ComponentV2, and the creation and passing of the LocalStorage instance are removed. @LocalStorageProp is migrated to @Local, with the variable names title and detail kept consistent with the keys of the data pushed by updateForm. Based on this, the system directly notifies the corresponding decorators of the refresh data.

```
// After migration to V2, the entry component uses @ComponentV2 and no longer requires passing in a LocalStorage instance.
@Entry
@ComponentV2
struct WidgetCard {
  // Migrate @LocalStorageProp to @Local. The system now matches updateForm data by variable name.
  // The variable name here is **title**, which will match the field with the key **'title'** in the updateForm data.
  @Local title: string = 'Default title';
  @Local detail: string = 'Default detail';

  build() {
    Column() {
      Column() {
        Text(this.title)
          .fontSize(14)
          .margin({ top: '8%', left: '10%' })
        Text(this.detail)
          .fontSize(12)
          .margin({ top: '5%', left: '10%' })
      }
      .width('100%')
      .height('50%')
      .alignItems(HorizontalAlign.Start)

      Button('update')
        .margin({ top: '15%' })
        .onClick(() => {
          // Tap the button to trigger the **message** event through postCardAction.
          // This event will be received by the **onFormEvent** callback of the widget provider FormExtensionAbility.
          postCardAction(this, {
            'action': 'message',
            'params': { 'msgTest': 'messageEvent' }
          });
        })
    }
    .width('100%')
    .height('100%')
  }
}
```

The implementation of the widget provider FormExtensionAbility does not need to be modified. The data keys pushed by **updateForm** only need to be consistent with the variable names in the V2 widget for the mechanism to take effect.

```
// After the form provider receives the message event triggered by the widget page's postCardAction, process the refresh logic in this callback.
onFormEvent(formId: string, message: string) {
  class FormDataClass {
    // Keep the variable name consistent with the variable name that receives data in the card page.
    // The widget UI side (V2) matches these fields by variable name, while V1 matches them by the key parameter of @LocalStorageProp.
    title: string = 'Title Update.';
    detail: string = 'Description update success.';
  }

  let formData = new FormDataClass();
  // Encapsulate the service data into the FormBindingData format recognizable by the widget.
  let formInfo: formBindingData.FormBindingData = formBindingData.createFormBindingData(formData);
  // Call updateForm to push the refresh data to the specified widget (formId). The widget UI automatically refreshes the interface upon receiving the data.
  formProvider.updateForm(formId, formInfo).then(() => {
    hilog.info(DOMAIN_NUMBER, TAG, 'FormAbility updateForm success.');
  }).catch((error: BusinessError) => {
    hilog.error(DOMAIN_NUMBER, TAG, `Operation updateForm failed. Cause: ${JSON.stringify(error)}`);
  });
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/7PMEXSzVTAumiRHZstt1mA/en-us_image_0000002800108900.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6CC4B1C0A2B360EC1F32CDC069E0CDFF1D6151C79AA031E8421D8AEF503A9B6)

#### Cross-Component Widget Data Sharing Migration

**Migration rules:**

In V1, multiple widget components can share data by reading the same LocalStorage through their respective @LocalStorageProp decorators. After migrating to V2, the widget entry component can use @Provider to receive refresh data, and child components automatically synchronize via @Consumer, eliminating the need for **LocalStorage**.

In the following example, the detail variable needs to be shared across components.

**V1 implementation code**:

Both the entry component and child components read the same data in **LocalStorage** through @LocalStorageProp to achieve sharing.

```
// Create a LocalStorage instance for transferring shared data among the widget entry component, child components, and the widget provider.
let storage = new LocalStorage();

// The V1 widget entry component must pass in a LocalStorage instance via @Entry.
@Entry(storage)
@Component
struct ShareWidgetCardV1 {
  // Use the key parameter of @LocalStorageProp to match updateForm data.
  @LocalStorageProp('title') title: string = 'Default title';
  @LocalStorageProp('detail') detail: string = 'Default detail';

  build() {
    Column() {
      Column() {
        Text(this.title)
          .fontSize(14)
          .margin({ top: '8%', left: '10%' })
        Text(this.detail)
          .fontSize(12)
          .margin({ top: '5%', left: '10%' })
        // Reference the child component, which internally reads the shared data from the same LocalStorage through @LocalStorageProp with the same key.
        ChildComp1()
      }
      .width('100%')
      .height('50%')
      .alignItems(HorizontalAlign.Start)

      Button('update')
        .margin({ top: '15%' })
        .onClick(() => {
          // Tap the button to trigger a message event via postCardAction, which is then handled by the widget provider for refresh.
          postCardAction(this, {
            'action': 'message',
            'params': { 'msgTest': 'messageEvent' }
          });
        })
    }
    .width('100%')
    .height('100%')
  }
}

@Component
struct ChildComp1 {
  // The child component also reads shared data from LocalStorage via @LocalStorageProp.
  // The input parameter key is 'detail', which must be consistent with that in the entry component to read the same data.
  @LocalStorageProp('detail') detail: string = 'Default detail';

  build() {
    Text(this.detail)
      .fontSize(12)
      .margin({ top: '3%', left: '10%' })
  }
}
```

**Migration from V1 to V2:**

Remove **LocalStorage** from the entry component. Migrate title, which is used only within the component, to @Local. Migrate detail, which needs to be shared across components, to @Provider, and have the child component synchronize data via @Consumer. The key for data pushed by **updateForm** is detail, which matches the variable name of @Provider. After data is updated, it is automatically synchronized to the child component via [@Provider](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-provider-and-consumer)/[@Consumer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-provider-and-consumer).

```
// After V2 migration, the entry component uses @ComponentV2 and no longer needs to pass in a LocalStorage instance.
@Entry
@ComponentV2
struct ShareWidgetCard {
  // Variables used only within the component are migrated to @Local.
  @Local title: string = 'Default title';
  // Variables that need to be shared across components are migrated to @Provider. The system matches updateForm data by variable name.
  // After updateForm pushes data with the key 'detail', the @Provider here is automatically updated and synchronized to @Consumer in descendant components.
  @Provider() detail: string = 'Default detail';

  build() {
    Column() {
      Column() {
        Text(this.title)
          .fontSize(14)
          .margin({ top: '8%', left: '10%' })
        Text(this.detail)
          .fontSize(12)
          .margin({ top: '5%', left: '10%' })
        // Reference the child component, which automatically synchronizes the detail data provided by the parent component's @Provider through @Consumer.
        ChildComp()
      }
      .width('100%')
      .height('50%')
      .alignItems(HorizontalAlign.Start)

      Button('update')
        .margin({ top: '15%' })
        .onClick(() => {
          // Tap the button to trigger the message event through postCardAction, which is handled by the form provider for refresh.
          postCardAction(this, {
            'action': 'message',
            'params': { 'msgTest': 'messageEvent' }
          });
        })
    }
    .width('100%')
    .height('100%')
  }
}

@ComponentV2
struct ChildComp {
  // Child components synchronize data provided by @Provider through @Consumer.
  // @Consumer automatically establishes a connection with the @Provider of the same variable name in the ancestor component, without the need for manual parameter passing.
  @Consumer() detail: string = 'Default detail for Consumer';

  build() {
    Text(this.detail)
      .fontSize(12)
      .margin({ top: '3%', left: '10%' })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/W34el_9aSUGCKUl7gJP4uQ/en-us_image_0000002828548797.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=26900A5DF2FBDC01D5C185C3D317C4BDBC3CA2B3DB920EF592924D8B16596BEC)
