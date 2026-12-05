---
title: "EGLImage API Not Paired"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-eglimage-api-not-paired
fileName: ide-eglimage-api-not-paired
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > CPP Code Check Rules"
updated: "2026-12-03 06:51:55"
---
# EGLImage API Not Paired

Call **eglDestroyImageKHR()** in a timely manner after use to destroy the EGL image created using **eglCreateImageKHR()**. Otherwise, the EGL image resources cannot be reclaimed, causing memory leaks.

#### Rule Configuration

```
// rules.json

{
  "rules": {
     "cpp": {
       "ResourceLeak": [
         {
           "ruleId": "EGLImage API Not Paired",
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

#include <GLES3/gl3.h>
#define GL_GLEXT_PROTOTYPES
#include <GLES2/gl2ext.h>
#include <EGL/egl.h>
#define EGL_EGLEXT_PROTOTYPES
#include <EGL/eglext.h>
#include <native_buffer/native_buffer.h>

#ifndef EGL_NATIVE_BUFFER_OHOS
#define EGL_NATIVE_BUFFER_OHOS 0x98CD
#endif

void SecureEGLImage(EGLDisplay dpy, OH_NativeBuffer* nativeBuffer) 
{
    EGLint attrs[] = { EGL_IMAGE_PRESERVED_KHR, EGL_TRUE, EGL_NONE };
    // Create an EGLImage.
    EGLImageKHR image = eglCreateImageKHR(dpy, EGL_NO_CONTEXT, EGL_NATIVE_BUFFER_OHOS, 
                                          (EGLClientBuffer)nativeBuffer, attrs);
    if (image == EGL_NO_IMAGE_KHR) {
        return;
    }
    // Use the image.
    glEGLImageTargetTexture2DOES(GL_TEXTURE_2D, image);
    // Properly destroy the EGLImage handle after it is used.
    EGLBoolean result = eglDestroyImageKHR(dpy, image);
}
```

#### Example of Incorrect Code

```
// Negative example

#include <GLES3/gl3.h>
#define GL_GLEXT_PROTOTYPES
#include <GLES2/gl2ext.h>
#include <EGL/egl.h>
#define EGL_EGLEXT_PROTOTYPES
#include <EGL/eglext.h>
#include <native_buffer/native_buffer.h>

#ifndef EGL_NATIVE_BUFFER_OHOS
#define EGL_NATIVE_BUFFER_OHOS 0x98CD
#endif

void LeakEGLImage(EGLDisplay dpy, OH_NativeBuffer* nativeBuffer) 
{
    EGLint attrs[] = { EGL_IMAGE_PRESERVED_KHR, EGL_TRUE, EGL_NONE };
    // Create an EGLImage.
    EGLImageKHR image = eglCreateImageKHR(dpy, EGL_NO_CONTEXT, EGL_NATIVE_BUFFER_OHOS, 
                                          (EGLClientBuffer)nativeBuffer, attrs);
    if (image == EGL_NO_IMAGE_KHR) {
        return;
    }
    
    // Use the image.
    glEGLImageTargetTexture2DOES(GL_TEXTURE_2D, image);
    // Not released - memory leak!
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).
