---
title: "Using the Configure Tool to Configure the HarmonyOS Build Toolchain"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/toolchain-configure-build-project
fileName: toolchain-configure-build-project
lang: en
section: "Guides and API references > Guides > NDK Development > Compilation Toolchain"
updated: "2026-12-02 11:46:54"
---
# Using the Configure Tool to Configure the HarmonyOS Build Toolchain

#### Overview

Configure is a tool that automatically compiles and installs source code to generate executable files and library files. During software build and installation, you need to set build options, check dependency libraries, and generate configuration files. Configure can read the source code of the software to automate these steps, simplifying the software compilation and installation process. Makefile is generated based on the system environment and user settings. It is a script that contains build options and dependencies and can be used to automatically compile and install software.

The Configure tool provides the following functions:

- Checks configuration: The Configure script checks whether the system has all dependencies required for software compilation, such as compilers and library files.
- Generates Makefile: Configure generates the corresponding Makefile based on system configuration to ensure that the build can be performed smoothly.
- Provides command-line options: The Configure script supports a lot of command-line options. These options allow users to customize build options, such as the installation path and optimization level. You can run the ./configure --help command to view all available options.
- Provides caches: To improve subsequent configuration efficiency, the Configure tool can cache test results to a file to avoid repeated tests.

#### Adaptation Process of Using Configure to Build Third-Party Libraries

This section describes how to use the Configure tool to compile source code of JPEG third-party libraries based on the HarmonyOS SDK in the Linux environment, and generate the .so and binary files of the third-party libraries for the HarmonyOS platform.

#### Environment Setup

1. For details about how to download the Linux build environment and HarmonyOS SDK, see [Environment Setup](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/toolchain-cmake-build-project#environment-setup).
2. Obtain the source code of the third-party library. (In **/mnt/e/configure**, **configure** indicates the name of the created folder, which is used to store the source code files of the third-party library. You can choose whether to create the folder).
  ```
  owner@ubuntu:/mnt/e/configure$ wget http://www.ijg.org/files/jpegsrc.v9e.tar.gz       # Download the source package of the third-party library.
  ```
3. Decompress the source package.
  ```
  owner@ubuntu:/mnt/e/configure$ tar -zxvf jpegsrc.v9e.tar.gz                           # Decompress the source package.
  ```

#### Compiling the Third-Party Library

1. Check the configuration.
  Run the **cd** command to go to the **jpeg-9e** directory and perform configuration. If you are not familiar with configuration items, run the **./configure --help** command:
  ```
  owner@ubuntu:/mnt/e/configure/$ cd jpeg-9e
  owner@ubuntu:/mnt/e/configure/jpeg-9e$ ./configure --help                             # View configuration items.
  `configure` configures libjpeg 9.5.0 to adapt to many kinds of systems.
  Usage: ./configure [OPTION]... [VAR=VALUE]...
  ...
  # Configure installation options.
  Installation directories:
    --prefix=PREFIX         install architecture-independent files in PREFIX
  [/usr/local]
  ...
  # Configure the build host option (--host). The default value is linux.
  System types:
    --build=BUILD     configure for building on BUILD [guessed]
    --host=HOST       cross-compile to build programs to run on HOST [BUILD]
    --target=TARGET   configure for building compilers for TARGET [HOST]
  # Configure optional features for the cJSON library.
  Optional Features:
    --disable-option-checking  ignore unrecognized --enable/--with options
  --disable-FEATURE       do not include FEATURE (same as --enable-FEATURE=no)
  --enable-FEATURE[=ARG]  include FEATURE [ARG=yes]
  --enable-silent-rules   less verbose build output (undo: "make V=1")
  --disable-silent-rules  verbose build output (undo: "make V=0")
  --enable-maintainer-mode
  enable make rules and dependencies not useful (and
  sometimes confusing) to the casual installer
  --enable-dependency-tracking
  do not reject slow dependency extractors
  --disable-dependency-tracking
  speeds up one-time build
  --enable-ld-version-script
  enable linker version script (default is enabled
  when possible)
  --enable-shared[=PKGS]  build shared libraries [default=yes]
  --enable-static[=PKGS]  build static libraries [default=yes]
  --enable-fast-install[=PKGS]
  optimize for fast installation [default=yes]
  --disable-libtool-lock  avoid locking (might break parallel builds)
  --enable-maxmem=N     enable use of temp files, set max mem usage to N MB
  ...
  # Configure the build command. (The Linux GCC configuration is used by default.)
  Some influential environment variables:
    CC          C compiler command
  CFLAGS      C compiler flags
  LDFLAGS     linker flags, e.g. -L<lib dir> if you have libraries in a
  nonstandard directory <lib dir>
    LIBS        libraries to pass to the linker, e.g. -l<library>
  CPPFLAGS    (Objective) C/C++ preprocessor flags, e.g. -I<include dir> if
  you have headers in a nonstandard directory <include dir>
    CPP         C preprocessor
  LT_SYS_LIBRARY_PATH
  User-defined run-time library search path.
  
  Use these variables to override the choices made by `configure` or to help
  it to find libraries and programs with nonstandard names/locations.
  Report bugs to the package provider.
  ```
  According to the configuration help, the JPEG cross build requires the configuration of the host (the system machine used for running after the build), cross build command, and installation path.
2. Configure the cross build command.
  ```
  owner@ubuntu:/mnt/e/configure/jpeg-9e$ export OHOS_SDK=/xxx/ohos-sdk/linux/                                          # Set the SDK path to the SDK decompression directory.
  owner@ubuntu:/mnt/e/configure/jpeg-9e$ export AS=${OHOS_SDK}/native/llvm/bin/llvm-as
  owner@ubuntu:/mnt/e/configure/jpeg-9e$ export CC="${OHOS_SDK}/native/llvm/bin/clang --target=aarch64-linux-ohos"     # Set the 32-bit target to  --target=arm-linux-ohos.
  owner@ubuntu:/mnt/e/configure/jpeg-9e$ export CXX="${OHOS_SDK}/native/llvm/bin/clang++ --target=aarch64-linux-ohos"  # Set the 32-bit target to  --target=arm-linux-ohos.
  owner@ubuntu:/mnt/e/configure/jpeg-9e$ export LD=${OHOS_SDK}/native/llvm/bin/ld.lld
  owner@ubuntu:/mnt/e/configure/jpeg-9e$ export STRIP=${OHOS_SDK}/native/llvm/bin/llvm-strip
  owner@ubuntu:/mnt/e/configure/jpeg-9e$ export RANLIB=${OHOS_SDK}/native/llvm/bin/llvm-ranlib
  owner@ubuntu:/mnt/e/configure/jpeg-9e$ export OBJDUMP=${OHOS_SDK}/native/llvm/bin/llvm-objdump
  owner@ubuntu:/mnt/e/configure/jpeg-9e$ export OBJCOPY=${OHOS_SDK}/native/llvm/bin/llvm-objcopy
  owner@ubuntu:/mnt/e/configure/jpeg-9e$ export NM=${OHOS_SDK}/native/llvm/bin/llvm-nm
  owner@ubuntu:/mnt/e/configure/jpeg-9e$ export AR=${OHOS_SDK}/native/llvm/bin/llvm-ar
  owner@ubuntu:/mnt/e/configure/jpeg-9e$ export CFLAGS="-fPIC -D__MUSL__=1"                                             # Add  -march=armv7a to the 32-bit target.
  owner@ubuntu:/mnt/e/configure/jpeg-9e$ export CXXFLAGS="-fPIC -D__MUSL__=1"                                           # Add  -march=armv7a to the 32-bit target.
  ```
3. Run the **./configure** command.
  Run the **./configure** command to configure the installation path and host (xxx indicates the user-defined installation path). The following uses the Arm64-bit host as an example.
  ```
  owner@ubuntu:/mnt/e/configure/jpeg-9e$ ./configure --prefix=xxx/jpeg --host=aarch64-linux       # Run the configuration command to configure cross build information.
  checking build system type... x86_64-pc-linux-gnu
  checking host system type... aarch64-unknown-linux-gnu
  checking target system type... aarch64-unknown-linux-gnu
  ...
  # Some of command execution details are omitted here.
  ...
  configure: creating ./config.status
  config.status: creating Makefile
  config.status: creating libjpeg.pc
  config.status: creating jconfig.h
  config.status: executing depfiles commands
  config.status: executing libtool commands
  ```
  If no error message is displayed after the **./configure** command is executed, the configuration is successful. The Makefile will be generated in the current directory.
4. Run the **make** command to perform cross build.
  ```
  owner@ubuntu:/mnt/e/configure/jpeg-9e$ make                       # Run the make command.
  make  all-am
  make[1]: Entering directory '/home/owner/workspace/jpeg-9e'
  CC       cjpeg.o
  CC       rdppm.o
  ...
  # Some of command execution details are omitted here.
  ...
  CC       rdcolmap.o
  CCLD     djpeg
  CC       jpegtran.o
  CC       transupp.o
  CCLD     jpegtran
  CC       rdjpgcom.o
  CCLD     rdjpgcom
  CC       wrjpgcom.o
  CCLD     wrjpgcom
  make[1]: Leaving directory '/home/owner/workspace/jpeg-9e'
  ```
5. Run the installation command.
  ```
  owner@ubuntu:/mnt/e/configure/jpeg-9e$ make install
  make[1]: Entering directory '/mnt/e/configure/jpeg-9e'
    /usr/bin/mkdir -p '/mnt/e/configure/jpeg-9e/jpeg/lib'
    /bin/bash ./libtool   --mode=install /usr/bin/install -c   libjpeg.la '/mnt/e/configure/jpeg-9e/jpeg/lib'
  libtool: install: /usr/bin/install -c .libs/libjpeg.so.9.5.0 /mnt/e/configure/jpeg-9e/jpeg/lib/libjpeg.so.9.5.0
  ...
  # Some of command execution details are omitted here.
  ...
  libtool: install: /usr/bin/install -c wrjpgcom /mnt/e/configure/jpeg-9e/jpeg/bin/wrjpgcom
    /bin/bash /mnt/e/configure/jpeg-9e/install-sh -d /mnt/e/configure/jpeg-9e/jpeg/include
    /usr/bin/install -c -m 644 jconfig.h /mnt/e/configure/jpeg-9e/jpeg/include/jconfig.h
    /usr/bin/mkdir -p '/mnt/e/configure/jpeg-9e/jpeg/include'
    /usr/bin/install -c -m 644 jerror.h jmorecfg.h jpeglib.h '/mnt/e/configure/jpeg-9e/jpeg/include'
    /usr/bin/mkdir -p '/mnt/e/configure/jpeg-9e/jpeg/share/man/man1'
    /usr/bin/install -c -m 644 cjpeg.1 djpeg.1 jpegtran.1 rdjpgcom.1 wrjpgcom.1 '/mnt/e/configure/jpeg-9e/jpeg/share/man/man1'
    /usr/bin/mkdir -p '/mnt/e/configure/jpeg-9e/jpeg/lib/pkgconfig'
    /usr/bin/install -c -m 644 libjpeg.pc '/mnt/e/configure/jpeg-9e/jpeg/lib/pkgconfig'
  ```
6. After the command is executed, install the corresponding file in the path specified by prefix.
  Run the **cd** command to go to the configured path and run the **ls** command to view the corresponding file.
  ```
  owner@ubuntu:/mnt/e/configure/jpeg-9e$ cd xxx/jpeg
  owner@ubuntu:/mnt/e/configure/jpeg-9e/jpeg$ ls
  bin  include  lib  share
  owner@ubuntu:/mnt/e/configure/jpeg-9e/jpeg$ ls lib
  libjpeg.a  libjpeg.la  libjpeg.so  libjpeg.so.9  libjpeg.so.9.5.0  pkgconfig
  owner@ubuntu:/mnt/e/configure/jpeg-9e/jpeg$ ls include/
  jconfig.h  jerror.h  jmorecfg.h  jpeglib.h
  owner@ubuntu:/mnt/e/configure/jpeg-9e/jpeg$ file lib/libjpeg.so.9.5.0
  lib/libjpeg.so.9.5.0: ELF 64-bit LSB shared object, ARM aarch64, version 1 (SYSV), dynamically linked, with debug_info, not stripped
  ```
7. After the installation is complete, move the files in the **bin** directory generated in JPEG to **jpeg-9e** directory of the third-party library.
  ```
  owner@ubuntu:/mnt/e/configure$ mv jpeg-9e/jpeg/bin/* jpeg-9e/
  ```
8. Source code of JPEG third-party libraries is successfully compiled.

#### Third-Party Libraries Integrated in Applications

For details, see [Integrating a Third-Party Dynamic Link Library](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/integrate-third-party-dlls).
