---
title: "In-App State Management and Other FAQs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-faq-application-and-others
fileName: arkts-state-management-faq-application-and-others
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > UI Paradigm State Management > State Management Development"
updated: "2026-12-02 11:51:39"
---
# In-App State Management and Other FAQs

This section describes the common problems of in-app state management and other common problems.

#### Errors Caused by Using ArkUI Decorators in Concurrent Threads

#### Lazy Loading of Files Containing Decorators

State management decorators are restricted to the UI thread and must not be used in a [concurrent thread](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/multi-thread-concurrency-overview) where the ArkUI framework is not loaded. Because a concurrent thread does not load the complete ArkUI framework logic, the state management decorators defined in the framework are not loaded into the concurrent thread either. If state management decorators are used in a concurrent thread, ReferenceError: xxx is not defined is reported. In the following example, although the concurrent thread does not actually use the class decorated by [@Observed](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-observed-and-objectlink), the error message ReferenceError: Observed is not defined is still printed. This is because, when the concurrent thread resolves file dependencies layer by layer, it eventually loads the Observed.ets file that uses the @Observed decorator, thereby triggering the error.

**Incorrect Usage**

```
// src/main/ets/pages/LazyImportNeg.ets
import { ErrorEvent, worker, MessageEvents } from '@kit.ArkTS';

@Entry
@Component
struct Index {
  build() {
    Button('New Worker')
      .onClick(() => {
        // Create a Worker object.
        const newWorker = new worker.ThreadWorker('../workers/LazyImportWorkerNeg.ets');

        // Register the onmessage callback to capture the message sent by the Worker thread through the workerPort.postMessage API. This callback is executed in the host thread.
        newWorker.onmessage = (e: MessageEvents) => {
          let data: string = e.data;
          console.info('newWorker onmessage is: ', data);
        };

        // Register the onAllErrors callback to capture global exceptions generated during the onmessage callback, timer callback, and file execution of the Worker thread. This callback is executed in the host thread.
        newWorker.onAllErrors = (err: ErrorEvent) => {
          console.error('workerInstance onAllErrors message is: ' + err.message);
        };

        // Register the onmessageerror callback. When the Worker object receives a message that cannot be serialized, this callback is invoked and executed in the host thread.
        newWorker.onmessageerror = () => {
          console.error('workerInstance onmessageerror');
        };

        // Register the onexit callback. When the Worker object is destroyed, this callback is invoked and executed in the host thread.
        newWorker.onexit = (e: number) => {
          // When the Worker object exits normally, the code is 0. When the Worker object exits abnormally, the code is 1.
          console.info('workerInstance onexit code is: ', e);
        };

        // Send a message to the Worker thread.
        newWorker.postMessage('[Main] message from the main thread');
      })
  }
}
```

```
// src/main/ets/workers/LazyImportWorkerNeg.ets
import { ErrorEvent, MessageEvents, ThreadWorkerGlobalScope, worker } from '@kit.ArkTS';
import { testWithoutObserved } from '../pages/LazyImportFuncNeg';

const workerPort: ThreadWorkerGlobalScope = worker.workerPort;

// Register the onmessage callback. When the Worker thread receives a message from the host thread through the postMessage interface, this callback is invoked and executed in the Worker thread.
workerPort.onmessage = (e: MessageEvents) => {
  // Call the testWithoutObserved function.
  testWithoutObserved();
  let data: string = e.data;
  console.info('workerPort onmessage is: ', data);

  // Send a message to the host thread.
  workerPort.postMessage('[Worker] message from the workerPort');
};

// Register the onmessageerror callback. When the Worker object receives a message that cannot be serialized, this callback is invoked and executed in the Worker thread.
workerPort.onmessageerror = () => {
  console.error('workerPort onmessageerror');
};

// Register the onerror callback. When an exception occurs during the execution of the Worker thread, this callback is invoked and executed in the Worker thread.
workerPort.onerror = (err: ErrorEvent) => {
  console.error('workerPort onerror err is: ', err.message);
};
```

```
// src/main/ets/pages/LazyImportFuncNeg.ets
import { innerTest } from './LazyImportObservedNeg';

export function testWithObserved(): void {
  innerTest();
  console.info('ImportObserved::testWithObserved call');
}

export function testWithoutObserved(): void {
  console.info('ImportObserved::testWithoutObserved call');
}
```

```
// src/main/ets/pages/LazyImportObservedNeg.ets
export function innerTest(): void {
  console.info('Observed::innerTest call');
}

@Observed
export class Person {
  public name: string;
  public age: number;

  constructor(name: string, age: number) {
    this.name = name;
    this.age = age;
  }
}
```

Use [lazy import](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-lazy-import) for lazy loading of files with decorators. Child threads will not load the corresponding files.

**Correct Usage**

```
// src/main/ets/pages/LazyImportPos.ets
import { ErrorEvent, worker, MessageEvents } from '@kit.ArkTS';

@Entry
@Component
struct Index {
  build() {
    Button('New Worker')
      .onClick(() => {
        // Create a Worker object.
        const newWorker = new worker.ThreadWorker('../workers/LazyImportWorkerPos.ets');

        // Register the onmessage callback to capture the message sent by the Worker thread through the workerPort.postMessage API. This callback is executed in the host thread.
        newWorker.onmessage = (e: MessageEvents) => {
          let data: string = e.data;
          console.info('newWorker onmessage is: ', data);
        };

        // Register the onAllErrors callback to capture global exceptions generated during the onmessage callback, timer callback, and file execution of the Worker thread. This callback is executed in the host thread.
        newWorker.onAllErrors = (err: ErrorEvent) => {
          console.error('workerInstance onAllErrors message is: ' + err.message);
        };

        // Register the onmessageerror callback. When the Worker object receives a message that cannot be serialized, this callback is invoked and executed in the host thread.
        newWorker.onmessageerror = () => {
          console.error('workerInstance onmessageerror');
        };

        // Register the onexit callback. When the Worker object is destroyed, this callback is invoked and executed in the host thread.
        newWorker.onexit = (e: number) => {
          // When the Worker object exits normally, the code is 0. When the Worker object exits abnormally, the code is 1.
          console.info('workerInstance onexit code is: ', e);
        };

        // Send a message to the Worker thread.
        newWorker.postMessage('[Main] message from the main thread');
      })
  }
}
```

```
// src/main/ets/workers/LazyImportWorkerPos.ets
import { ErrorEvent, MessageEvents, ThreadWorkerGlobalScope, worker } from '@kit.ArkTS';
import { testWithoutObserved } from '../pages/LazyImportFuncPos';

const workerPort: ThreadWorkerGlobalScope = worker.workerPort;

// Register the onmessage callback. When the Worker thread receives a message from the host thread through the postMessage interface, this callback is invoked and executed in the Worker thread.
workerPort.onmessage = (e: MessageEvents) => {
  // Call the testWithoutObserved function.
  testWithoutObserved();
  let data: string = e.data;
  console.info('workerPort onmessage is: ', data);

  // Send a message to the host thread.
  workerPort.postMessage('[Worker] message from the workerPort');
};

// Register the onmessageerror callback. When the Worker object receives a message that cannot be serialized, this callback is invoked and executed in the Worker thread.
workerPort.onmessageerror = () => {
  console.error('workerPort onmessageerror');
};

// Register the onerror callback. When an exception occurs during the execution of the Worker thread, this callback is invoked and executed in the Worker thread.
workerPort.onerror = (err: ErrorEvent) => {
  console.error('workerPort onerror err is: ', err.message);
};
```

```
// src/main/ets/pages/LazyImportFuncPos.ets
// Use lazy import for lazy loading of files with decorators.
import lazy { innerTest } from './LazyImportObservedPos';

export function testWithObserved(): void {
  innerTest();
  console.info('ImportObserved::testWithObserved call');
}

export function testWithoutObserved(): void {
  console.info('ImportObserved::testWithoutObserved call');
}
```

```
// src/main/ets/pages/LazyImportObservedPos.ets
export function innerTest(): void {
  console.info('Observed::innerTest call');
}

@Observed
export class Person {
  public name: string;
  public age: number;

  constructor(name: string, age: number) {
    this.name = name;
    this.age = age;
  }
}
```

#### Isolation of the Decorator Usage

When state management decorators are defined in the file where the functions called in child threads are located, the corresponding file is also loaded during the loading process, and a "ReferenceError" is printed. Since the called functions and the definitions of state management decorators exist in the same file, the lazy loading method cannot solve this problem. In this case, the called functions can be moved out of the file and defined separately.

**Incorrect Usage**

```
// src/main/ets/pages/DecUseIsolationNeg.ets
import { ErrorEvent, worker, MessageEvents } from '@kit.ArkTS';

@Entry
@Component
struct Index {
  build() {
    Button('New Worker')
      .onClick(() => {
        // Create a Worker object.
        const newWorker = new worker.ThreadWorker('../workers/UseIsolationWorkerNeg.ets');

        // Register the onmessage callback to capture the message sent by the Worker thread through the workerPort.postMessage API. This callback is executed in the host thread.
        newWorker.onmessage = (e: MessageEvents) => {
          let data: string = e.data;
          console.info('newWorker onmessage is: ', data);
        };

        // Register the onAllErrors callback to capture global exceptions generated during the onmessage callback, timer callback, and file execution of the Worker thread. This callback is executed in the host thread.
        newWorker.onAllErrors = (err: ErrorEvent) => {
          console.error('workerInstance onAllErrors message is: ' + err.message);
        };

        // Register the onmessageerror callback. When the Worker object receives a message that cannot be serialized, this callback is invoked and executed in the host thread.
        newWorker.onmessageerror = () => {
          console.error('workerInstance onmessageerror');
        };

        // Register the onexit callback. When the Worker object is destroyed, this callback is invoked and executed in the host thread.
        newWorker.onexit = (e: number) => {
          // When the Worker object exits normally, the code is 0. When the Worker object exits abnormally, the code is 1.
          console.info('workerInstance onexit code is: ', e);
        };

        // Send a message to the Worker thread.
        newWorker.postMessage('[Main] message from the main thread');
      })
  }
}
```

```
// src/main/ets/workers/UseIsolationWorkerNeg.ets
import { ErrorEvent, MessageEvents, ThreadWorkerGlobalScope, worker } from '@kit.ArkTS';
import { testWithObserved } from '../pages/UseIsolationFuncNeg';

const workerPort: ThreadWorkerGlobalScope = worker.workerPort;

// Register the onmessage callback. When the Worker thread receives a message from the host thread through the postMessage interface, this callback is invoked and executed in the Worker thread.
workerPort.onmessage = (e: MessageEvents) => {
  // Call the testWithObserved function.
  testWithObserved();
  let data: string = e.data;
  console.info('workerPort onmessage is: ', data);

  // Send a message to the host thread.
  workerPort.postMessage('[Worker] message from the workerPort');
};

// Register the onmessageerror callback. When the Worker object receives a message that cannot be serialized, this callback is invoked and executed in the Worker thread.
workerPort.onmessageerror = () => {
  console.error('workerPort onmessageerror');
};

// Register the onerror callback. When an exception occurs during the execution of the Worker thread, this callback is invoked and executed in the Worker thread.
workerPort.onerror = (err: ErrorEvent) => {
  console.error('workerPort onerror err is: ', err.message);
};
```

```
// src/main/ets/pages/UseIsolationFuncNeg.ets
import { innerTest } from './UseIsolationObservedNeg';

export function testWithObserved(): void {
  innerTest();
  console.info('ImportObserved::testWithObserved call');
}

export function testWithoutObserved(): void {
  console.info('ImportObserved::testWithoutObserved call');
}
```

```
// src/main/ets/pages/UseIsolationObservedNeg.ets
export function innerTest(): void {
  console.info('Observed::innerTest call');
}

@Observed
export class Person {
  public name: string;
  public age: number;

  constructor(name: string, age: number) {
    this.name = name;
    this.age = age;
  }
}
```

**Correct Usage**

```
// src/main/ets/pages/DecUseIsolationPos.ets
import { ErrorEvent, worker, MessageEvents } from '@kit.ArkTS';

@Entry
@Component
struct Index {
  build() {
    Button('New Worker')
      .onClick(() => {
        // Create a Worker object.
        const newWorker = new worker.ThreadWorker('../workers/UseIsolationWorkerPos.ets');

        // Register the onmessage callback to capture the message sent by the Worker thread through the workerPort.postMessage API. This callback is executed in the host thread.
        newWorker.onmessage = (e: MessageEvents) => {
          let data: string = e.data;
          console.info('newWorker onmessage is: ', data);
        };

        // Register the onAllErrors callback to capture global exceptions generated during the onmessage callback, timer callback, and file execution of the Worker thread. This callback is executed in the host thread.
        newWorker.onAllErrors = (err: ErrorEvent) => {
          console.error('workerInstance onAllErrors message is: ' + err.message);
        };

        // Register the onmessageerror callback. When the Worker object receives a message that cannot be serialized, this callback is invoked and executed in the host thread.
        newWorker.onmessageerror = () => {
          console.error('workerInstance onmessageerror');
        };

        // Register the onexit callback. When the Worker object is destroyed, this callback is invoked and executed in the host thread.
        newWorker.onexit = (e: number) => {
          // When the Worker object exits normally, the code is 0. When the Worker object exits abnormally, the code is 1.
          console.info('workerInstance onexit code is: ', e);
        };

        // Send a message to the Worker thread.
        newWorker.postMessage('[Main] message from the main thread');
      })
  }
}
```

```
// src/main/ets/workers/UseIsolationWorkerPos.ets
import { ErrorEvent, MessageEvents, ThreadWorkerGlobalScope, worker } from '@kit.ArkTS';
import { testWithObserved } from '../pages/UseIsolationFuncPos';

const workerPort: ThreadWorkerGlobalScope = worker.workerPort;

// Register the onmessage callback. When the Worker thread receives a message from the host thread through the postMessage interface, this callback is invoked and executed in the Worker thread.
workerPort.onmessage = (e: MessageEvents) => {
  // Call the testWithObserved function.
  testWithObserved();
  let data: string = e.data;
  console.info('workerPort onmessage is: ', data);

  // Send a message to the host thread.
  workerPort.postMessage('[Worker] message from the workerPort');
};

// Register the onmessageerror callback. When the Worker object receives a message that cannot be serialized, this callback is invoked and executed in the Worker thread.
workerPort.onmessageerror = () => {
  console.error('workerPort onmessageerror');
};

// Register the onerror callback. When an exception occurs during the execution of the Worker thread, this callback is invoked and executed in the Worker thread.
workerPort.onerror = (err: ErrorEvent) => {
  console.error('workerPort onerror err is: ', err.message);
};
```

```
// src/main/ets/pages/UseIsolationFuncPos.ets
import { innerTest } from './UseIsolationAdditionPos';

export function testWithObserved(): void {
  innerTest();
  console.info('ImportObserved::testWithObserved call');
}

export function testWithoutObserved(): void {
  console.info('ImportObserved::testWithoutObserved call');
}
```

```
// src/main/ets/pages/UseIsolationAdditionPos.ets
// Split the function and use the decorator for isolation.
export function innerTest(): void {
  console.info('Addition::innerTest call');
}
```

```
// src/main/ets/pages/UseIsolationObservedPos.ets
@Observed
export class Person {
  public name: string;
  public age: number;

  constructor(name: string, age: number) {
    this.name = name;
    this.age = age;
  }
}
```
