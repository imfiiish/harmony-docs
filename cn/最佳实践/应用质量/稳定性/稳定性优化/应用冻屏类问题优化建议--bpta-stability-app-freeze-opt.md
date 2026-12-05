---
title: "应用冻屏类问题优化建议"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-app-freeze-opt
fileName: bpta-stability-app-freeze-opt
lang: cn
section: "最佳实践 > 应用质量 > 稳定性 > 稳定性优化"
updated: "2026-11-30 08:03:29"
---
# 应用冻屏类问题优化建议

#### 优化建议1：多线程操作锁时，需要合理使用lock_guard这类自动控制持锁和释放锁的管理方式

以下代码为没有考虑到多线程操作时锁的时序问题，从而导致死锁。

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

优化建议：多线程操作锁时，需要合理使用lock_guard这类自动控制持锁和释放锁的管理方式，同时注意锁的控制范围尽量要小，或按照如下修改方式及时释放锁。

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

#### 优化建议2：不要在主线程中提交大量重复或耗时操作

应用发生冻屏，但是主线程中却没有识别到耗时函数调用。

```
function getForeachKey(item : ItemType) : string {
    // ...
    return `${item.xxx2}${item.xxx2}...${item.themeStyle}`;
} // Frequent timeFrequent time-consuming logic accumulates into app-freezing durations
```

```
function xxxFunction1(fileUris : string[]): void {
    // ...
    for (const fileuri of fileUris) {
        let file = fileIo.openSync(fileuri, fileIo.OpenMode.READ_ONLY);
        // ...
    }
    // ...
} // When using synchronous operations, consider extreme cases such as weak or no network in the container
```

优化建议：

1. 不要在主线程中提交大量重复或耗时操作，需要合理控制页面刷新的范围，考虑大量组件、频繁刷新等场景。
2. 请求云测数据需进行无网/弱网等边界场景测试，避免在生命周期函数中执行耗时操作。

```
async function xxxFunction2(fileUris : string[]) : Promise<void> {
    // ...
    AppStorage.setOrCreate<boolean>('isLoadingPic', true); // Used for page loading effect display
    for (const fileuri of fileUris) {
        let file = await fileIo.open(fileuri, fileIo.OpenMode.READ_ONLY); // Changed to asynchronous loading
        // ...
    }
    // ...
}
```
