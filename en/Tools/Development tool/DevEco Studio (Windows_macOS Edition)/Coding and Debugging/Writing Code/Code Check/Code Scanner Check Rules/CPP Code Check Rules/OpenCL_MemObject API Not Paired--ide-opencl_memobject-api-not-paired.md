---
title: "OpenCL_MemObject API Not Paired"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-opencl_memobject-api-not-paired
fileName: ide-opencl_memobject-api-not-paired
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > CPP Code Check Rules"
updated: "2026-12-03 06:51:59"
---
# OpenCL_MemObject API Not Paired

Call **clReleaseMemObject()** in a timely manner after use release the OpenCL memory object created via **clCreateBuffer()** or **clCreateImage()**. Otherwise, the memory object cannot be reclaimed, causing memory leaks.

#### Rule Configuration

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "OpenCL_MemObject API Not Paired",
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

#include <CL/cl.h>

void SecureBuffer(cl_context context)
{
    cl_int err;
    size_t bufferSize = 1024 * 1024;
    // Create a buffer object.
    cl_mem buffer = clCreateBuffer(context, CL_MEM_READ_WRITE, bufferSize, nullptr, &err);
    // Use the buffer object.
    
    // Properly destroy the object.
    clReleaseMemObject(buffer);
}
void SecureImage(cl_context context)
{
    cl_image_format format = { CL_RGBA, CL_UNORM_INT8 };
    cl_image_desc desc = { CL_MEM_OBJECT_IMAGE2D, 1920, 1080, 0, 0, 0, 0, 0, 0, nullptr };
    cl_int err;
    // Create an Image object (reference count = 1).
    cl_mem image = clCreateImage(context, CL_MEM_READ_WRITE, &format, &desc, nullptr, &err);
    // Use the Image object.
    // Properly destroy the object.
    clReleaseMemObject(image);
}
```

#### Example of Incorrect Code

```
// Negative example

#include <CL/cl.h>

void LeakBufferExample(cl_context context)
{
    cl_int err;
    size_t bufferSize = 1024 * 1024;
    // Create a buffer object.
    cl_mem buffer = clCreateBuffer(context, CL_MEM_READ_WRITE, bufferSize, nullptr, &err);
    // Use the buffer object.
    
    // Not released - memory leak!
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).
