---
title: "Optimization Suggestions for Out-of-Bounds Address Issues"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-stability-address-sanitizer-opt
fileName: bpta-stability-address-sanitizer-opt
lang: en
section: "Best practices > Application Quality > Stability  > Stability Optimization"
updated: "2026-11-23 13:53:33"
---
# Optimization Suggestions for Out-of-Bounds Address Issues

#### Suggestion 1: Adding Return Value Verification

In normal cases, the **napi_get_value_string_utf8** API adds the \0 terminator to the end of the string. However, if an exception occurs (for example, the parameter is invalid or the type is incorrect), the API returns a value in advance. As a result, no content is written to the buffer, and the terminator is not added. This may cause the size of the requested memory to be different from the size of the actually used memory, resulting in an out-of-bounds error.

```
static std::string GetStringParam1(napi_env env, napi_value arg)
{
    size_t size;
    napi_get_value_string_utf8(env, arg, nullptr, 0, &size);
    size_t str_size = size + 1;
    char *buf = new char[str_size];
    napi_get_value_string_utf8(env, arg, buf, str_size, nullptr); // No verification is performed.
    std::string str(buf);
    delete[] buf;
    return str;
}
```

Suggestion: Add return value verification.

```
static std::string GetStringParam2(napi_env env, napi_value arg)
{
    size_t size;
    // Add verification.
    if (napi_get_value_string_utf8(env, arg, nullptr, 0, &size) != napi_ok || size == 0) {
        return "";
    }
    size_t str_size = size + 1;
    char *buf = new char[str_size];
    // Add verification.
    if (napi_get_value_string_utf8(env, arg, buf, str_size, nullptr) != napi_ok) {
        delete[] buf;
        return "";
    }
    std::string str(buf);
    delete[] buf;
    return str;
}
```

#### Optimization Suggestion 2: Passing **this** Reference to an Asynchronous Task

When a lambda expression is not only used in a local scope but is passed to an external function or another thread, do not capture local variables (including **this**) by reference (&). When reference captures are used in a lambda expression, the reference of local variables is stored. If the lifecycle of the lambda expression is longer than that of local variables, memory may be insecure.

```
class Task1 {
public:
    void Start() {
        std::thread([this]() {
            std::this_thread::sleep_for(std::chrono::milliseconds(100));
            DoWork(); // If the task has been destructed, this is a dangling call.
        }).detach();
    }

    void DoWork() {
        std::cout << "Doing work\n";
    }

    ~Task1() {
        std::cout << "Task destructed\n";
    }
};

void Run() {
    Task1* task = new Task1();
    task->Start();
    delete task; // The destructor is called before the lambda is executed.
    std::this_thread::sleep_for(std::chrono::milliseconds(1));
}
```

Suggestions:

1. Do not use [&] to capture local variables or this in asynchronous or cross-thread scenarios.
2. Use smart pointers to manage the object lifecycle and use weak_from_this to obtain a weak pointer, ensuring that the object remains valid during access.

Implementation steps:

1. The object must inherit from std::enable_shared_from_this.
  ```
  class Task2 : public std::enable_shared_from_this<Task2> {
  ```
2. Use a smart pointer to initialize the object.
  ```
  auto task = std::make_shared<Task2>();
  ```
3. Call weak_from_this in the lambda expression to capture this.
  ```
  void Start(std::shared_ptr<Task2> task)
  {
     auto weak = task->weak_from_this();
     std::thread([weak]() {
         std::this_thread::sleep_for(std::chrono::milliseconds(100));
         auto strong = weak.lock();
         if (!strong) {
             return;
         }
         strong->DoWork();
     }).detach();
  }
  ```

1. weak_from_this is supported since C++17, and the object must be managed by a smart pointer. Otherwise, weak.lock() will be empty, and the callback will not to be executed.
2. If weak_from_this cannot be used, use shared_from_this supported by C++11.

#### Optimization Suggestion 3: Add Null Pointer Check Before Pointer Operations. Preferentially Use Smart Pointers Instead of Raw Pointers.

After the main thread destroys the pointer, the child thread still performs operations on the pointer variable, causing a crash.

```
int* g_ptr1 = nullptr;

void WorkerThread1()
{
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
    *g_ptr1 = 24; // The child thread accesses a released object, causing a UAF issue.
}

int Demo3()
{
    g_ptr1 = new int(42);
    std::thread t(WorkerThread1);
    delete g_ptr1; // The main thread releases the object in advance.
    t.join();
    return 0;
}
```

Suggestions:

1. Set the pointer to a null pointer when the pointer is destroyed.
2. When the child thread performs operations on the pointer of the main thread, add null pointer check to prevent the child thread from executing the follow-up procedure when the main thread is destroyed.
3. You are advised to use smart pointers instead of raw pointers.
  ```
  int* g_ptr2 = nullptr;
  
  void WorkerThread2()
  {
      std::this_thread::sleep_for(std::chrono::milliseconds(100));
      if (g_ptr2 != nullptr) { // Null pointer check
          *g_ptr2 = 24;
      }
  }
  
  int Demo4() {
      g_ptr2 = new int(42);
      std::thread t(WorkerThread2);
      delete g_ptr2; // The main thread releases the object in advance.
      g_ptr2 = nullptr; // Set the pointer to null.
      t.join();
      return 0;
  }
  ```
