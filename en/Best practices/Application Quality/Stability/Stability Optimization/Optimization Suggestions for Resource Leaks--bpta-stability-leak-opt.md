---
title: "Optimization Suggestions for Resource Leaks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-leak-opt
fileName: bpta-stability-leak-opt
lang: en
section: "Best practices > Application Quality > Stability  > Stability Optimization"
updated: "2026-11-23 13:53:33"
---
# Optimization Suggestions for Resource Leaks

#### Optimization Suggestions for Memory Leaks

#### Optimization Suggestion 1: Call clearTimeout and clearInterval When Using the Timer for Destruction. Otherwise, the Object Cannot Be Destructed.

The timer is not cleared. As a result, the component is not destructed.

```
export default class test {
  private timer: number | null = null; // Correctly declare class properties.

  onInit() {
    this.timer = setInterval(() => {
      this.updateData(); // Call the class method using this.
    }, 1000);
  }

  private updateData() {
    // Specific logic of the scheduled task
  }
}
```

**Optimization suggestions**:

Call clearTimeout and clearInterval when using the timer for destruction. Otherwise, the object cannot be destructed.

```
export default class test {
  private timer: number | null = null; // Correctly declare class properties.

  onInit() {
    this.timer = setInterval(() => {
      this.updateData(); // Call the class method using this.
    }, 1000);
  }

  private updateData() {
    // Specific logic of the scheduled task
  }

  onDestroy() {
    if (this.timer !== null) {
      clearInterval(this.timer); // Clear the timer.
      this.timer = null;
    }
  }
}
```

#### Optimization Suggestion 2: The Allocated Memory of the Exception Branch Needs to Be Released.

The heap memory is allocated but not released in the exception branch.

```
static bool InjectNativeLeak1()
{
    char* p = (char*)malloc(g_cmdLen + 1);
    if (!p) {
        return false;
    }
    auto err = memset(p, 'a', g_cmdLen);
    if (err) {
        // The exception branch exits without releasing the memory.
        return false;
    }
    free(p);
    return true;
}
```

**Optimization suggestions**:

Pay special attention to the following scenarios during code development:

1. In the same function, the exception branch does not release resources.
2. Resources are allocated in the constructor but not released in the destructor.
3. Resources are allocated and released in pairs, but the paired functions or variables do not match.
4. The allocated memory address is lost due to pointer address offset or other reasons.

```
static bool InjectNativeLeak2()
{
    char* p = (char*)malloc(g_cmdLen + 1);
    if (!p) {
        return false;
    }
    auto err = memset(p, 'a', g_cmdLen);
    if (err) {
        free(p);
        return false;
    }
    free(p);
    return true;
}
```

#### Optimization Suggestions for ashmem/ION Leaks

#### Optimization Suggestion 1: Call the Naming API to Set the Names of ashmem and ION and Bind Them to pixmap to Improve the Efficiency of Locating Memory Leaks.

Map the shared memory that is not released.

```
void processWithLeak1(int fd, size_t size) {
    void* ptr = mmap(nullptr, size, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
    if (ptr == MAP_FAILED) {
        return;
    }
    // Use the shared memory.
    processData(ptr);
    // Forget to call munmap(ptr, size).
    // Each call leaks a piece of mapped memory.
}
```

**Optimization suggestions**:

Release the mapped memory in a timely manner.

```
void processWithLeak2(int fd, size_t size) {
    void* ptr = mmap(nullptr, size, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
    if (ptr == MAP_FAILED) {
        return;
    }
    // Use the shared memory.
    processData(ptr);
    munmap(ptr, size);
}
```

For ION and ashmem memory leaks, you can call the naming API to set the names of ashmem and ION and bind them to pixmap to improve the efficiency of locating such memory leaks.

For details about how to use the provided APIs, see the following:

JS API: [setMemoryNameSync()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap#setmemorynamesync13)

Native API: [OH_PixelmapNative_SetMemoryName()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapnative_getcolorspacenative)

It is recommended that the name be customized in the format of "window + component + image sequence number". If the memory for storing a batch of component images is not released, it can be quickly located.

Example of the modification method:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/Qot71cehR3mSJwa9sJ8MtA/en-us_image_0000002795565712.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=862E5B0FF1922BA09D46EEA836525A6776A241201EDA430C56DFF6C728A8CB2F)

Example of the ashmem log result:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/TwgfnCq4QTubKBekMqI02Q/en-us_image_0000002824005745.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=37186B71B1033C32087A61BAC6819C272F47A1D8CBA3B7BBB3A826024D005087)

Example of the ION log result:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/7VJYNhw4Qo61awqHIvV36w/en-us_image_0000002823965757.png?HW-CC-KV=V1&HW-CC-Date=20261205T130732Z&HW-CC-Expire=31536000000&HW-CC-Sign=160A8762672904811C3BACEB4BE669016192307EFA1F7233A92ACA448E972EEE)

#### Optimization Suggestions for Handle Leaks

#### Optimization Suggestion 1: Add the Operation of Closing Handles to Each Exception Branch of the Function Promptly.

The code opens a file handle but does not release it, causing handle leaks.

```
void InjectContinuingFileFdLeak1(std::string path) {
    mode_t fileMode = 0644;
    int fd = open(path.c_str(), O_CREAT | O_RDWR, fileMode);
    if (fd < 0) {
        return;
    }

    if (!CheckStatus()) {
        // The handle is not closed in the exception branch.
        return;
    }
    close(fd); // Close the handle in the normal service process.
}
```

Optimization suggestions: When creating a file handle, add the operation of closing the handle at the function exit (including each exception branch of the function) promptly to prevent leaks caused by improper closure of the handle.

```
void InjectContinuingFileFdLeak2(std::string path) {
    mode_t fileMode = 0644;
    int fd = open(path.c_str(), O_CREAT | O_RDWR, fileMode);
    if (fd < 0) {
        return;
    }

    if (!CheckStatus()) {
        close(fd);
        return;
    }
    close(fd); // Close the handle in the normal service process.
}
```

#### Optimization Suggestions for Thread Leaks

#### Optimization Suggestion 1: Strictly Control the Thread Lifecycle.

Thread objects are not correctly managed, and the end time of a thread cannot be determined. As a result, resource leaks may occur.

```
void riskyThreadFunction(int num) {
    for (int i = 0; i < num; i++) { // Create Num threads.
        pthread_t thread;
        pthread_create(&thread, NULL, LeadThreadFn, NULL);
        // ...
    }
    // ...
    return;
}
```

Optimization suggestions:

1. Strictly control the lifecycle of threads to avoid the coexistence of a large number of threads and prevent the thread lifecycle from getting out of control.
2. Ensure thread security and supplement the thread management mechanism in abnormal scenarios. You ara advised to use a thread pool for management.
3. When creating a thread, name the thread to facilitate quick locating in the event of thread leaks. By default, the thread inherits the parent process name, resulting in a large number of threads with the same name
4. After pthread_create is called, call pthread_join or pthread_detach to ensure that thread resources can be reclaimed.

```
class ThreadPool { // Implement a thread pool, which supports thread lifecycle management and reclaiming.
public:
    // ...
    static bool addTask(const Task& task) {
        // ...
        return true;
    }
};

void safeThreadFunction(int num) {
    for (int i = 0; i < num; i++) { // Create Num threads.
        Task task;
        bool ret = ThreadPool::addTask(task); // Use the thread pool to manage threads.
        if (ret) {
            break;
        }
        // ...
    }
    // ...
    return;
}
```
