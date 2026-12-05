---
title: "How do I use SO libraries of the so.x.y type, for example, libxxx.so.3.1 and libxxx.so.3.1.0?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ndk-36
fileName: faqs-ndk-36
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > NDK > NDK Development"
updated: "2026-05-15 01:46:58"
---
# How do I use SO libraries of the so.x.y type, for example, libxxx.so.3.1 and libxxx.so.3.1.0?

**Symptom**

The OpenCV (3.1.0) library built using the system toolchain cannot be packed into the application package because the file name extension of the generated .so library file is **so.x.y.z**.

**Solution**

The application's .so files are packaged by DevEco Studio, which allows the .so files to be provided in the **libxxx.so.x** format. If you need to include two versions of the .so, the real name and the .so name must be the same, specified up to the major version **libxxx.x** without including .y.z. Therefore, only **libxxx.so** can be used, and **libxxx.3.1** and **libxxx.so.3.1.0** need to be changed to the **libxxx.x** format. Then, you need to reconfigure the **CMakeLists.txt** file and build the project.

Example:

When an .so library with the extension **libxxx.so** or **libxxx.so.0** is referenced, configure the library in the **CMakeLists.txt** file.

When an .so library with the extension **libxxx.so.1.2** or **libxxx.so.1.2.0** is referenced, instead of directly renaming it as **libxxx.so**, rename it as **libxxx.so.1** (specify the major version number **libxxx.so.x**) and configure it in the **CMakeLists.txt** file.
