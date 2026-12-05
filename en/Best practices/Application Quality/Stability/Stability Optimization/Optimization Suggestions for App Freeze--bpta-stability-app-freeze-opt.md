---
title: "Optimization Suggestions for App Freeze"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-app-freeze-opt
fileName: bpta-stability-app-freeze-opt
lang: en
section: "Best practices > Application Quality > Stability  > Stability Optimization"
updated: "2026-11-23 13:53:33"
---
# Optimization Suggestions for App Freeze

#### Optimization Suggestion 1: When Lock Operations Are Performed on Multiple Threads, Use Management Methods such as lock_guard for Automatic Locking or Unlocking.

The following code does not consider the time sequence during multi-thread lock operations, resulting in a deadlock.

```
int AppFreezeAdviseNegative() {
    // ...
    mtx.lock();
    if (ContainTarget(1)) {
        return -1;
    }
    // ...
     return 0;
}
```

Optimization suggestions: When lock operations are performed on multiple threads, use management methods such as **lock_guard** for automatic locking or unlocking. Ensure that the lock control scope is as small as possible, or release the lock in a timely manner by modifying the code as follows:

```
int AppFreezeAdvisePositive() {
    // ...
    mtx.lock();
    if (ContainTarget(1)) {
        mtx.unlock();
        return -1;
    }
    mtx.unlock();
    // ...
    return 0;
}
```

#### Optimization Suggestion 2: Do Not Submit a Large Number of Repeated or Time-consuming Operations in the Main Thread.

The app freezes, but the main thread does not identify the time-consuming function call.

```
function getForeachKey(item : ItemType) : string {
    // ...
    return `${item.xxx2}${item.xxx2}...${item.themeStyle}`;
} // If this logic is time-consuming and executed for multiple times, the total duration is that of the time-consuming operation that causes the screen freeze.
```

```
function xxxFunction1(fileUris : string[]): void {
    // ...
    for (const fileuri of fileUris) {
        let file = fileIo.openSync(fileuri, fileIo.OpenMode.READ_ONLY);
        // ...
    }
    // ...
} // If synchronous operations are used, consider extreme cases such as weak network or no network for the container.
```

Optimization suggestions:

1. Do not submit a large number of repeated or time-consuming operations in the main thread. Minimize the scope of page refresh. Avoid scenarios where a large number of components need to be refreshed or a page needs to be refreshed frequently.
2. When requesting cloud data, perform tests in boundary scenarios such as no network or poor network conditions. Avoid performing time-consuming operations in the lifecycle function.

```
async function xxxFunction2(fileUris : string[]) : Promise<void> {
    // ...
    AppStorage.setOrCreate<boolean>('isLoadingPic', true); // This function is used to display the page load effect.
    for (const fileuri of fileUris) {
        let file = await fileIo.open(fileuri, fileIo.OpenMode.READ_ONLY); // Change it to asynchronous loading.
        // ...
    }
    // ...
}
```
