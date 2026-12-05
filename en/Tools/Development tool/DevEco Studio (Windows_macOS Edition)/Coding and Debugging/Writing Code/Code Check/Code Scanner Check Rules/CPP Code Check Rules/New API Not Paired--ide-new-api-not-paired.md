---
title: "New API Not Paired"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-new-api-not-paired
fileName: ide-new-api-not-paired
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > CPP Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# New API Not Paired

Call **operator delete[]** in a timely manner after use to release the memory allocated via **operator new[]**. Otherwise, the allocated resources cannot be reclaimed, causing memory leaks.

#### Rule Configuration

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "New API Not Paired",
           "severity": "error",
           "skip": false
         }
       ]
     }
   }
}
```

#### Example of Correct Code

```
// Positive example

#include <new>
class MyClass {
public:
    MyClass() {}
    ~MyClass() {}
};
void NewWithDelete() 
{
    MyClass *obj = new MyClass();
    
    // Use the object.
    
    // Properly release the memory.
    delete obj;
    obj = nullptr;
}
void NewNoThrowWithDelete() 
{
    MyClass *obj = new (std::nothrow) MyClass();
    
    if (obj == nullptr) {
        return;
    }
    
    // Use the object.
    
    // Properly release the memory.
    delete obj;
    obj = nullptr;
}
```

#### Example of Incorrect Code

```
// Negative example

#include <new>
class MyClass {
public:
    MyClass() {}
    ~MyClass() {}
};
void NewWithoutDelete() 
{
    // Allocate memory using new.
    MyClass *obj = new MyClass();
    
    // Use the object.
    
    // Not released - memory leak!
}
void NewNoThrowWithoutDelete() 
{
    // nothrow version
    MyClass *obj = new (std::nothrow) MyClass();
    
    if (obj == nullptr) {
        return;
    }
    
    // Use the object.
    
    // Not released - memory leak!
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).
