---
title: "Common Methods for Locating the Problem That Component Refresh Is Not Triggered When State Variables Change"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/troubleshooting-state-manage
fileName: troubleshooting-state-manage
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > UI Paradigm State Management > State Management Development"
updated: "2026-12-02 11:51:47"
---
# Common Methods for Locating the Problem That Component Refresh Is Not Triggered When State Variables Change

In the declarative UI programming framework, the main responsibility of state management is to trigger the update of the associated component when the state variable changes. Therefore, the most common problem in the process of using state variables is that the component is not refreshed. This document describes how to solve the problem that state variables are not refreshed when developers use state variables.

- How to locate the fault that the state variable is not updated?
- Common cases are not updated.

#### Main Methods for Locating the Problem that State Variables Are Not Updated

The UI refresh triggered by the state variable is divided into two steps:

- Collecting dependencies: Collect the component ID associated with the state variable.
- Triggering updates: Mark the node that needs to be updated and trigger the update of the node that needs to be updated.

This document briefly describes the principles. For details, see [State Management Principles](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-introduce). Based on the preceding state variable-triggered UI refresh process, you can perform the following steps to locate the fault that the UI is not refreshed:

#### Step 1: State variable collection dependency

In the update process based on state management, the prerequisite for the state variable to trigger the UI component update is that the current state variable has collected the dependency of the UI component. Specifically, the "read" operation of the state variable is triggered in the component initialization process.

You can use the following tool to check whether the state variable collects the component ID:

- Use the ArkUI Inspector of DevEco Studio. For details, see Inspector Debugging Capability.
- Use the hidumper tool. For details, see State Management: hidumper.

#### Step 2: The state variable changes.

When a value is assigned to a state variable, the state management framework checks whether the value of the state variable is changed. If the value is not changed, the state management framework directly returns the value and does not perform any operation. The simplest troubleshooting method is to print the values before and after the state variable is modified and check whether the values change. Example:

```
import { hilog } from '@kit.PerformanceAnalysisKit';

const DOMAIN: number = 0x0000;
const TAG: string = '[Sample_TroubleshootingStateManage]';

@Entry
@Component
struct StateValueChangePage {
  @State message: string = 'Hello World';

  build() {
    Column() {
      Text(this.message)
        .onClick(() => {
          // Log print: output this.message before and after the assignment.
          hilog.info(DOMAIN, TAG, '%{public}s', `message set before ${this.message}`);
          this.message = 'Welcome';
          hilog.info(DOMAIN, TAG, '%{public}s', `message set after ${this.message}`);
        })
    }
  }
}
```

Check whether the output of **this.message** is changed. The log output is as follows:

```
message set before Hello World
message set after Welcome
```

#### Step 3: Check whether the value assignment of the state variable can be observed.

**State Management (V1)**

In state management V1, if you confirm that the value has changed before and after assignment but the UI refresh is not triggered, check whether the current assignment operation is observable (starting from API version 23, you can use the [canBeObserved](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-canbeobserved) API to determine whether an object is observable). An example is shown below.

In the following example, the value assigned to **this.inner.value** cannot trigger the refresh of the **Text(Child: inner value: ${this.inner.value})** component, check whether the current value assignment operation can be observed from the following aspects:

- Whether the listening function of @Watch is executed.
- If the state variable is of the complex type and the attribute value change needs to be observed, you can use getTarget to determine whether the current variable is observable.
- Use the Profiler tool of DevEco Studio to check whether any state variable changes are reported. For details, see State Management: Profiler.

```
import { UIUtils } from '@kit.ArkUI';

class Outer {
  public value: string = 'outer';
  public inner: Inner = new Inner();
}

class Inner {
  public value: string = 'inner';
}

@Entry
@Component
struct Index {
  @State outer: Outer = new Outer();

  build() {
    Column() {
      Text(`Index: outer value: ${this.outer.value}`)
      Child({ inner: this.outer.inner })
    }
  }
}

@Component
struct Child {
  // Writing error: The variable initialized by @ObjectLink is not an instance of the class decorated by @Observed.
  // The state management module prints error logs to notify developers.
  // FIX THIS APPLICATION ERROR: @ObjectLink inner owned by @Component Child set/init (method setValueInternal): assigned value is not be decorated by @Observed. Value changes will not be observed and UI will not update.
  @ObjectLink @Watch('onChange') inner: Inner;

  aboutToAppear(): void {
    // Use getTarget to obtain the original object of the state variable. If the two objects are the same, that is, the original object and the current object are the same object, the data is not observable.
    // If the two values are not equal, the object is an observable object.
    // The Inner does not have the @Observed decorator. Therefore, the following log is displayed:
    // inner is not observed object
    console.info(`inner is ${UIUtils.getTarget(this.inner) === this.inner ? 'not observed object' :
      'observed object'}`);
  }

  onChange() {
    console.info(`inner property has been changed ${this.inner.value}`);
  }

  build() {
    Column() {
      Text(`Child: inner value: ${this.inner.value}`)
        .onClick(() => {
          this.inner.value += '!';
        })
    }
  }
}
```

In the preceding example, **Inner** is not decorated by [@Observed](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-observed-and-objectlink). Therefore, the value of the **value** attribute cannot be observed.

- The **@Watch ('onChange')** function is not executed.
- The log information "inner is not observed object" is displayed.
- The ArkUI State lane does not report state variable changes.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/-SflbgyzT2GWNBxlWUqEWA/en-us_image_0000002800108914.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=4CA72B8E4AA4895AC5407335EDB7E99257699647C5D97CC2420B2AF22EECC9E9)

Note that not all class objects need to be decorated by @Observed. By default, the [@State](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state) decorator wraps the first-layer proxy for complex objects. For nested objects, the @Observed decorator needs to be added to the class declaration of the inner object.

Correct:

```
import { UIUtils } from '@kit.ArkUI';
import { hilog } from '@kit.PerformanceAnalysisKit';

const DOMAIN: number = 0x0000;
const TAG: string = '[Sample_TroubleshootingStateManage]';

class Outer {
  public value: string = 'outer';
  public inner: Inner = new Inner();
}

@Observed
class Inner {
  public value: string = 'inner';
}

@Entry
@Component
struct ObservabilityPage {
  @State outer: Outer = new Outer();

  build() {
    Column() {
      Text(`Index: outer value: ${this.outer.value}`)
      InnerDisplay({ inner: this.outer.inner })
    }
  }
}

@Component
struct InnerDisplay {
  @ObjectLink @Watch('onChange') inner: Inner;

  aboutToAppear(): void {
    // Log output: inner is observed object
    hilog.info(DOMAIN, TAG, '%{public}s', `inner is ${UIUtils.getTarget(this.inner) === this.inner ? 'not observed object' :
      'observed object'}`);
  }

  onChange() {
    hilog.info(DOMAIN, TAG, '%{public}s', `inner property has been changed ${this.inner.value}`)
  }

  build() {
    Column() {
      Text(`Child: inner value: ${this.inner.value}`)
        .onClick(() => {
          this.inner.value += '!';
        })
    }
  }
}
```

In the correct example:

- @Watch The listening function is triggered normally.
- The message "inner is observed object" is displayed in the log.
- Report information about state variable changes in the ArkUI State lane.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/3bMXcHdYSoe5i_5k8eD4PA/en-us_image_0000002828548811.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC9A3C5D17E3F0B0D91C82D62469E5DD9132662E0DEDF9B2E591AD060FAACD24)

**State Management (V2)**

In the state management V2, the observation of complex objects is classified into the following two types:

- Common:
  Different from the state management V1, the framework does not create a proxy object for the instance when the state management V2 observes the common class. Therefore, the getTarget cannot be used to determine whether the instance is a proxy object. You can use the following methods:
  - Check whether the attribute to be observed is decorated with @Trace.
  - Check whether the ArkUI State lane reports state variable changes. For details, see State Management: Profiler.
- Built-in types:
  In state management V2, Array, Map, and Set wrap proxy objects. You can call getTarget to check whether the current type is proxy data.

Specific examples are as follows:

```
import { UIUtils } from '@kit.ArkUI';
import { hilog } from '@kit.PerformanceAnalysisKit';

const DOMAIN: number = 0x0000;
const TAG: string = '[Sample_TroubleshootingStateManage]';

@ObservedV2
class Info {
  @Trace public value: string = 'info';
  @Trace public numberArr: number[] = [];
  public count: number = 0;

  constructor(val: string) {
    this.value = val;
    this.numberArr = [0, 1, 2];
  }
}

@Entry
@ComponentV2
struct ObservabilityV2Page {
  info: Info = new Info('info');

  aboutToAppear(): void {
    // Log output: this.info.numberArr is observed array
    hilog.info(DOMAIN, TAG, '%{public}s', `this.info.numberArr is ${UIUtils.getTarget(this.info.numberArr) === this.info.numberArr ?
      'not observed array' :
      'observed array'}`);
  }

  build() {
    Column() {
      Text(`Index: info value: ${this.info.value}`)
      Text(`Index: info numberArr length: ${this.info.numberArr.length}`)
      Text(`Index: info count: ${this.info.count}`)

      Button('change info property')
        .onClick(() => {
        this.info.value = 'new info';
        this.info.numberArr.push(3);
        this.info.count++;
      })
    }
  }
}
```

Based on the preceding example, observe the ArkUI State lane. Two state variable changes are reported, that is, **this.info.value** and **this.info.numberArr**. The **count** is not decorated by @Trace. Therefore, the count is not observed and the change of the state variable is not reported in the profiler.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/wF6s876UQla1uctAWwvsOw/en-us_image_0000002828668735.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=4478E9D0995DF748E32D37B6DBEE62EE47A0B329B8352C861E0300167709F3A8)

#### Step 4: Check whether the data source is associated with the object to be synchronized.

In state management, the data source notifies the synchronization object through the bidirectional or unidirectional mechanism. If the data source is changed but the synchronization object is not notified, perform the following steps to locate the fault:

**State Management (V1)**

State management V1 supports the following synchronization modes:

- Synchronization object (sync peer): for example, @State, @Link, @Provide, and @Consume. You can use the ArkUI Inspector of DevEco Studio to check whether there is a synchronization relationship between data sources and synchronization objects. For details, see Inspector Debugging Capability.
- Depending on the update function of its owning component: for example, @State notifying @Prop of changes, or @State notifying @ObjectLink of changes. You can use breakpoint debugging tools or getHash to determine whether the data source and the sync object are references to the same object (the hashcode is not fixed; the value printed shall prevail).

State Management (V2)

State management V2 does not involve the concept of sync peer. The synchronization mode of [@Local](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-local) and [@Param](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-param) depends on the update function of the component to which the @Param component belongs.

In this case, the common scenario is that the data source is disconnected from the synchronization object because the data source is used together with the [ForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-foreach) and [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-lazyforeach). Example:

```
import { UIUtils } from '@kit.ArkUI';
import { util } from '@kit.ArkTS';

@Observed
class Info {
  public value: string = 'info';
}

@Entry
@Component
struct Index {
  @State infos: Info[] = [new Info()];

  build() {
    Column() {
      // Step 1: Click the button.
      // Trigger the update of ForEach. The key value does not change after ForEach comparison, and the update of Child is not triggered. Therefore, @ObjectLink info still points to the previous Info instance.
      // The @State infos and @ObjectLink info are disconnected.
      Button('change first item value').onClick(() => {
        this.infos[0] = new Info();
      })

      // Step 2: Click the button. The @Watch function of @ObjectLink info is not triggered.
      // Log information: this.infos[0] hashcode: 993656661
      // this.infos[0] and @ObjectLink info are not referenced by the same object. @State cannot instruct @ObjectLink to refresh.
      Button('change first item value').onClick(() => {
        this.infos[0].value += '1';
        console.info(`this.infos[0] hashcode: ${util.getHash(this.infos[0])}`);
      })
      ForEach(this.infos, (item: Info) => {
        Child({ info: item })
      })
    }
  }
}

@Component
struct Child {
  @ObjectLink @Watch('onChange') info: Info;

  aboutToAppear(): void {
    // Log output:
    // info is observed object, hashcode: 1806047025
    // The hashcode is not fixed. Use the hashcode printed by the developer.
    console.info(`info is ${UIUtils.getTarget(this.info) === this.info ? 'not observed object' :
      'observed object'}, hashcode: ${util.getHash(this.info)}`);
  }

  onChange() {
    console.info(`info property has been changed ${this.info.value}`);
  }

  build() {
    Column() {
      Text(`Child: info value: ${this.info.value}`)
        .onClick(() => {
          this.info.value += '2';
        })
    }
  }
}
```

Correct:

```
import { UIUtils } from '@kit.ArkUI';
import { util } from '@kit.ArkTS';
import { hilog } from '@kit.PerformanceAnalysisKit';

const DOMAIN: number = 0x0000;
const TAG: string = '[Sample_TroubleshootingStateManage]';

@Observed
class Info {
  public value: string = 'info';
}

@Entry
@Component
struct ForEachSyncPage {
  @State infos: Info[] = [new Info()];

  build() {
    Column() {
      // Step 1: Click the button.
      // Trigger the update of ForEach. ForEach compares the key values before and after the update and triggers the rebuilding of Child. @ObjectLink info points to the new Info instance.
      Button('change first item value')
        .onClick(() => {
        this.infos[0] = new Info();
      })

      // Step 2: Click the button. The @Watch function of @ObjectLink info is triggered.
      // Log information: this.infos[0] hashcode: 358024053
      Button('change first item value')
        .onClick(() => {
        this.infos[0].value += '1';
        hilog.info(DOMAIN, TAG, '%{public}s', `this.infos[0] hashcode: ${util.getHash(this.infos[0])}`);
      })

      ForEach(this.infos, (item: Info) => {
        InfoItemDisplay({ info: item })
      }, (item: Info) => {
        // Random number key value
        return item.value + Math.random().toString();
      })
    }
  }
}

@Component
struct InfoItemDisplay {
  @ObjectLink @Watch('onChange') info: Info;

  aboutToAppear(): void {
    // Log output:
    // Initial creation: info is observed object, hashcode: 2026693567
    // Click Button('change first item value') to trigger Child rebuilding: info is observed object, hashcode: 358024053
    hilog.info(DOMAIN, TAG, '%{public}s', `info is ${UIUtils.getTarget(this.info) === this.info ? 'not observed object' :
      'observed object'}, hashcode: ${util.getHash(this.info)}`);
  }

  onChange() {
    hilog.info(DOMAIN, TAG, '%{public}s', `info property has been changed ${this.info.value}`);
  }

  build() {
    Column() {
      Text(`Child: info value: ${this.info.value}`)
        .onClick(() => {
          this.info.value += '2';
        })
    }
  }
}
```

#### Step 5: Determine whether to execute the component update function.

If the UI is still not refreshed after the first four steps are performed, check whether the update function is executed for the components that are not refreshed in the last step.

This problem often occurs when the developer changes the state variable in the synchronization callback of the component. As a result, the component that is being refreshed is added to the list of components to be refreshed again, and the state management framework ignores the refresh of the component. The [onComplete](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image#oncomplete) API of [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image) is used as an example.

You can encapsulate the method for obtaining component attributes to check whether the current component is re-rendered. Example:

```
@Entry
@Component
struct Page {
  @State widthValue: number = 100;
  @State flag: boolean = true;

  // Encapsulate the getHeightValue method to check whether the image is re-rendered.
  getHeightValue(): number {
    console.info('Image render');
    return 500;
  }

  build() {
    Column() {
      Image(this.flag ? $r('app.media.startIcon') : $r('app.media.background'))
        .width(this.widthValue)
        .height(this.getHeightValue())
        .backgroundColor(Color.Pink)
        .onComplete((event) => {
          this.widthValue = 200;
          console.info(`Image onComplete ${this.widthValue} load status: ${event?.loadingStatus}`);
        })

      Button('change resource').onClick(() => {
        // Step 1: Change the flag so that the two Resource variables enter the cache of the Image component.
        // Step 3: Change the resource of the image again. In this case, onComplete is a synchronous callback.
        // Change the value of widthValue to 200 in the callback of onComplete.
        // Print error logs of state management: FIX THIS APPLICATION ERROR: @Component 'Page: State variable 'widthValue' has changed during render! It's illegal to change @Component state while build (initial render or re-render) is on-going. Application error!
        // No image render log is printed, and the image width does not change.
        this.flag = !this.flag;
      })

      Button('change widthValue').onClick(() => {
        // Step 2: Change the image width to 100.
        this.widthValue = 100;
      })
    }
    .height('100%')
    .width('100%')
  }
}
```

Step 3: Click **Button('change resource')**. The following log is displayed:

```
Image render
FIX THIS APPLICATION ERROR: @Component 'Page: State variable 'widthValue' has changed during render! It's illegal to change @Component state while build (initial render or re-render) is on-going. Application error!
Image onComplete 200 load status: 0
Image onComplete 200 load status: 1
```

After the onComplete changes the state variable **widthValue**, the **Image render** log is not triggered. The change of the state variable does not trigger the update of the Image component.

Correct:

You can use **setTimeout** to convert the value assignment of the state variable in the synchronous callback of the component to asynchronous execution. The following is an example:

```
import { hilog } from '@kit.PerformanceAnalysisKit';

const DOMAIN: number = 0x0000;
const TAG: string = '[Sample_TroubleshootingStateManage]';
const INIT_WIDTH: number = 100; // Initial width of the image.
const CHANGED_WIDTH: number = 200; // Width of the image after the change.
const IMAGE_HEIGHT: number = 500; // Fixed height of the image.

@Entry
@Component
struct RenderUpdatePage {
  @State widthValue: number = INIT_WIDTH;
  @State resourceFlag: boolean = true;

  getHeightValue(): number {
    hilog.info(DOMAIN, TAG, '%{public}s', 'Image render');
    return IMAGE_HEIGHT;
  }

  build() {
    Column() {
      Image(this.resourceFlag ? $r('app.media.startIcon') : $r('app.media.background'))
        .width(this.widthValue)
        .height(this.getHeightValue())
        .backgroundColor(Color.Pink)
        .onComplete((event) => {
          setTimeout(() =>{
            this.widthValue = CHANGED_WIDTH;
            hilog.info(DOMAIN, TAG, '%{public}s', `Image onComplete ${this.widthValue} load status: ${event?.loadingStatus}`);
          });
        })

      Button('change resource')
        .onClick(() => {
        // Step 1: Change resourceFlag so that both Resource variables enter the Image component cache.
        // Step 3: Change the resource of the image again. In this case, onComplete is a synchronous callback.
        // Asynchronously change the value of widthValue to 200 in the callback of onComplete.
        // Update the image width to 200.
        this.resourceFlag = !this.resourceFlag;
      })

      Button('change widthValue')
        .onClick(() => {
        // Step 2: Change the image width to 100.
        this.widthValue = INIT_WIDTH;
      })
    }
    .height('100%')
    .width('100%')
  }
}
```

Step 3: Click **Button('change resource')**. The following log is displayed:

```
Image render
Image onComplete 200 load status: 0
Image onComplete 200 load status: 1
Image render
```

After **setTimeout** in **onComplete** changes the state variable **widthValue**, the **Image render** log is triggered and the image width is updated to 200.

#### Summary

Based on the preceding process and example, the core roadmap for locating the update failure is as follows:

- Whether the state variable collects the ID of the component that needs to be refreshed.
- Whether the value of a state variable is an observable change.
- Whether the update function is executed for the component to be updated.

When encountering a problem that the code is not updated, developers can check the code based on the preceding locating process or with the preceding three questions to improve the fault locating efficiency.
