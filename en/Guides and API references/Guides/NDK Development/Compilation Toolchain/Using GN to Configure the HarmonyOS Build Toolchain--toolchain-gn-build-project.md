---
title: "Using GN to Configure the HarmonyOS Build Toolchain"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/toolchain-gn-build-project
fileName: toolchain-gn-build-project
lang: en
section: "Guides and API references > Guides > NDK Development > Compilation Toolchain"
updated: "2026-12-02 11:46:53"
---
# Using GN to Configure the HarmonyOS Build Toolchain

#### Overview

This section will describe how to configure the HarmonyOS toolchain in the GN project, and use the toolchain to compile third-party libraries that can be used in the HarmonyOS environment.

The HarmonyOS compilation and build subsystem provides a build framework based on Generate Ninja (GN) and Ninja. It abstracts the build and configuration granularity by component, and provides function enhancement for built-in modules and function extension for service modules. The subsystem provides the following functions:

- Allows products to be assembled and independently built by component.
- Supports version builds for mini, small, and standard systems and build of the Software Development Kit (SDK), which facilitates app developers in using DevEco Studio.
- Supports customization and independent build based on different chipset solutions.

**Ninja**: Ninja is a small high-speed build system.

**GN**: GN is used to generate Ninja files.

#### Build Environment Configuration

1. Set up the Linux build environment. (If the Linux development environment of the corresponding version is available, skip this step.) For details, see the following:
  [How to install Linux on Windows with WSL](https://learn.microsoft.com/en-us/windows/wsl/install)
  [Manual installation steps for older versions of WSL](https://learn.microsoft.com/en-us/windows/wsl/install-manual)
  Currently, only Ubuntu18.04 and Ubuntu20.04 are supported.
2. Download the HarmonyOS SDK image.
  Download the Command Line Tools for Linux from the HarmonyOS official website.
  [Download link](https://developer.huawei.com/consumer/en/download/)
3. Install the build tool depot_tools and add it to the environment variable.
  Create a working directory **depot_tools** at any location, run the **cd** command to go to the created directory, and obtain the tool (network environment required).
  ```
  mkdir depot_tools
  cd depot_tools
  git clone https://chromium.googlesource.com/chromium/tools/depot_tools.git
  ```
  Add the depot_tools path to the environment variable.
  Edit the **.bashrc** file and append the depot_tools path information to its last line.
  ```
  vi ~/.bashrc
  ```
  Add the following code to the end of the **.bashrc** file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/b54cUj_cRrqMHI5WNVi6GQ/en-us_image_0000002800270730.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=C30048F717DA7AD80EEAAFB0E896446EC52E988F243172031B99C1DC38392567)
  ```
  export PATH="$PATH:/xxx/depot_tools"
  ```
  Configure an absolute path. For example, the local path is **/mnt/d/my_code/depot_tools**. The preceding figure shows the configuration.
  Update the environment variable for it to take effect.
  ```
  source ~/.bashrc
  ```
4. Install a Python environment to use GN.
  ```
  sudo apt update
  sudo apt install python
  ```
  If you run the **sudo apt install python** command, the installation may fail. In this case, you need to run the **sudo apt update** command to update the latest list of available packages.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/yan_YejvTPKka2Ni8642Fw/en-us_image_0000002800110794.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=630FC7F554D2355546C2068D54D01C5B75E4D4BE28A8B595CE84F0CF608AC9ED)
  Check whether Python is successfully installed:
  Enter **python** to display the Python version.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/j_2H4j0LQLWdRvG43HpoIA/en-us_image_0000002828550687.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2EB5E1A92D873D068DC8C2627D0EA3E89411968F5AC812FBAC14FCBBD5BF1AD)

1. Add the macro definition for the HarmonyOS platform.
2. Configure the core toolchain information for the HarmonyOS platform, including key parameters such as the Clang toolchain path, sysroot directory, and Clang version.
3. In the toolchain directory, configure ohos_clang_toolchain for each architecture.
4. Extend the functionality of the gcc_toolchain template by adding configurations related to the .o files required for the HarmonyOS bootloader.
5. Set HarmonyOS compilation parameters, focusing on core configurations such as basic compilation options and macro definitions.
6. In the branch logic for each architecture platform in the BUILD.gn file, add the corresponding branch configuration for the HarmonyOS platform. For third-party libraries not yet adapted to HarmonyOS, the compilation configuration of the Linux branch may be temporarily retained.

#### WebRTC Adaptation Cases

The GN project cases for WebRTC are used to describe the preceding adaptation process. Web Real-Time Communication (WebRTC), as a real-time communication technology, allows network apps or websites to establish peer-to-peer (P2P) connections between browsers without using intermediate media to transmit video streams, audio streams, or any other data. Now, let's see how to use the GN project to adapt the WebRTC to HarmonyOS.

Third-party library: [Download link](https://gitee.com/openharmony/build)

#### Adaptation Process

1. **Add the macro definition of HarmonyOS.**
  In this step, you need to adapt the default_compiler_configs and _default_toolchain of HarmonyOS in the build/config/BUILDCONFIG.gn file. In the GN project, **BUILDCONFIG.gn** is parsed first, in which the defined variables are equivalent to global variables and can be used by all subsequent .gn files. During the build process, build options and header file search paths will be configured. The file specified by **default_compiler_configs** contains some default build options and header file search paths, The file pointed to by _default_toolchain contains a function related to the toolchain. The modification is as follows.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/2UIGy9ubRUakbWD7GftpaA/en-us_image_0000002828670619.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=3004DBA9BCD0C677371ADCCA620D017904D0E89540F59CDF1CAAAA6D27E5A13F)
2. **Set the Clang toolchain path of HarmonyOS.**
  Toolchains vary with different platforms. You need to use the HarmonyOS toolchain to modify the **config/clang/clang.gni** file. The .gni file is similar to the GN header file and is imported to each .gn file to use some variables defined in the .gni file. The core modification in this file is that the configuration points to the toolchain path of HarmonyOS SDK. In addition, you need to change the value of clang_use_chrome_plugins to false. In HarmonyOS, the default value of clang_use_chrome_plugins is false. If this parameter is not set, an error may be reported, indicating that the find-bad-constructs file cannot be found.
  The value of ohos_sdk_native_root must be changed to the native path in the local HarmonyOS SDK. The modification is as follows.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/7oIcnGUbSuGoGuLAb-OVIw/en-us_image_0000002800270732.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=53229A19489F6C9097738AB706FBB758EBF26EC272AF1CBFE1521A5F30A615B9)
3. **Set the sysroot path of HarmonyOS.**
  Modify the **build/config/sysroot.gni** file. There are a lot of header file search paths in **sysroot**. After configuring **sysroot**, you can search for header files during the build process. In SDK, there are also a lot of header files stored in the sysroot directory. Therefore, you need to import the sysroot corresponding to HarmonyOS. The modification is as follows.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/bs2XEtf8QS2karWZidyKWQ/en-us_image_0000002800110796.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=79FED48C673E96E58E5B7C05DA23484DEBDA402883AD19594D44E35F3A1E8428)
4. **Modify the Clang version of HarmonyOS.**
  In the **build/toolchain/toolchain.gni** file, configure the Clang version number used. The modification is as follows.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/udQEsLKRSNmPB9zmAG57DA/en-us_image_0000002828550689.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=B93B4A10630A61CDF4C8B79FE77188F4CBFD74752ABCD62F1CAEEEC782C0827D)
5. **Setting ohos_clang_toolchain for each architecture**
  Create the **ohos/BUILD.gn** file in the **build/toolchain** directory and configure **ohos_clang_toolchain**. The file contains the .o file used by HarmonyOS to start the boot program. In addition, set the ohos_clang_toolchain configuration information for different HarmonyOS architectures (ohos_clang_arm, ohos_clang_arm64, and ohos_clang_x86_64). The content to be added is as follows:
  ```
  import("//build/config/sysroot.gni")
  import("//build/toolchain/gcc_toolchain.gni")
  
  declare_args() {
    # Whether unstripped binaries, i.e. compiled with debug symbols, should be
    # considered runtime_deps rather than stripped ones.
    ohos_unstripped_runtime_outputs = true
    ohos_extra_cflags = ""
    ohos_extra_cppflags = ""
    ohos_extra_cxxflags = ""
    ohos_extra_asmflags = ""
    ohos_extra_ldflags = ""
  }
  
  # The ohos clang toolchains share most of the same parameters, so we have this
  # wrapper around gcc_toolchain to avoid duplication of logic.
  #
  # Parameters:
  #  - toolchain_root
  #      Path to cpu-specific toolchain within the ndk.
  #  - sysroot
  #      Sysroot for this architecture.
  #  - lib_dir
  #      Subdirectory inside of sysroot where libs go.
  #  - binary_prefix
  #      Prefix of compiler executables.
  template("ohos_clang_toolchain") {
    gcc_toolchain(target_name) {
      assert(defined(invoker.toolchain_args),
             "toolchain_args must be defined for ohos_clang_toolchain()")
      toolchain_args = invoker.toolchain_args
      toolchain_args.current_os = "ohos"
  
      # Output linker map files for binary size analysis.
      enable_linker_map = true
  
      ohos_libc_dir =
          rebase_path(invoker.sysroot + "/" + invoker.lib_dir, root_build_dir)
      libs_section_prefix = "${ohos_libc_dir}/Scrt1.o"
      libs_section_prefix += " ${ohos_libc_dir}/crti.o"
      libs_section_postfix = "${ohos_libc_dir}/crtn.o"
  
      if (invoker.target_name == "ohos_clang_arm") {
        abi_target = "arm-linux-ohos"
      } else if (invoker.target_name == "ohos_clang_arm64") {
        abi_target = "aarch64-linux-ohos"
      } else if (invoker.target_name == "ohos_clang_x86_64") {
        abi_target = "x86_64-linux-ohos"
      }
  
      clang_rt_dir =
          rebase_path("${clang_lib_path}/${abi_target}/nanlegacy",
                      root_build_dir)
      print("ohos_libc_dir :", ohos_libc_dir)
      print("clang_rt_dir :", clang_rt_dir)
      solink_libs_section_prefix = "${ohos_libc_dir}/crti.o"
      solink_libs_section_prefix += " ${clang_rt_dir}/clang_rt.crtbegin.o"
      solink_libs_section_postfix = "${ohos_libc_dir}/crtn.o"
      solink_libs_section_postfix += " ${clang_rt_dir}/clang_rt.crtend.o"
  
      _prefix = rebase_path("${clang_base_path}/bin", root_build_dir)
      cc = "${_prefix}/clang"
      cxx = "${_prefix}/clang++"
      ar = "${_prefix}/llvm-ar"
      ld = cxx
      readelf = "${_prefix}/llvm-readobj"
      nm = "${_prefix}/llvm-nm"
      if (!is_debug) {
        strip = rebase_path("${clang_base_path}/bin/llvm-strip", root_build_dir)
        use_unstripped_as_runtime_outputs = ohos_unstripped_runtime_outputs
      }
      extra_cflags = ohos_extra_cflags
      extra_cppflags = ohos_extra_cppflags
      extra_cxxflags = ohos_extra_cxxflags
      extra_asmflags = ohos_extra_asmflags
      extra_ldflags = ohos_extra_ldflags
    }
  }
  
  ohos_clang_toolchain("ohos_clang_arm") {
    sysroot = "${sysroot}"
    lib_dir = "usr/lib/arm-linux-ohos"
    toolchain_args = {
      current_cpu = "arm"
    }
  }
  
  ohos_clang_toolchain("ohos_clang_arm64") {
    sysroot = "${sysroot}"
    lib_dir = "usr/lib/aarch64-linux-ohos"
    toolchain_args = {
      current_cpu = "arm64"
    }
  }
  
  ohos_clang_toolchain("ohos_clang_x86_64") {
    sysroot = "${sysroot}"
    lib_dir = "usr/lib/x86_64-linux-ohos"
    toolchain_args = {
      current_cpu = "x86_64"
    }
  }
  ```
6. **Extend the original gcc_toolchain template functions.**
  Modify the /build/toolchain/gcc_toolchain.gni file. In the GN project, **gcc_toolchain** will be configured by default. There are some tools in **gcc_toolchain**, such as tool("cc"), tool("cxx"), and tool("tolink"). The corresponding configuration items are called when different content is compiled. You need to modify the rspfile_content configuration in tool("solink") and tool("solink_module") and the link_command configuration in tool("link"). You need to add the identification of several parameters (libs_section_prefix, libs_section_postfix, solink_libs_section_prefix, and solink_libs_section_postfix) under template("gcc_toolchain") in the gcc_toolchain.gni file. These parameters point to the .o file configured in the previous step for starting the boot program, These parameters will be used in the rspfile_content and link_comand parameters to be modified. The details are as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/f7dmJuxPRv6xKL1saefrgw/en-us_image_0000002828670621.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=33FFD38AA7AD3E9488B9DF807D75DDF9BC373D66171331C0ED3A4AAC6278EF88)
  Change rspfile_content in tool("solink") and tool("solink_module") to rspfile_content = "-Wl,--whole-archive {{inputs}} {{solibs}} -Wl,--no-whole-archive $solink_libs_section_prefix {{libs}} $solink_libs_section_postfix". The newly defined parameters are required. The details are as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/KkT2xyxySi63UIKsgay6aA/en-us_image_0000002800270734.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=CEDE246E3898C39F113E963FC62314E34D3A91BFCF96036D1F1A45FFDD577C9A)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/hLxJbYmnSzG_75B3XJWcJw/en-us_image_0000002800110798.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D5547C6DD121F25BAFBD50F2254BDCD5EE1A575B10FDF9717BD0EAA6C0DC13F)
  Change the value of link_command in tool("link") to link_command = "$ld {{ldflags}}${extra_ldflags} -o \"$unstripped_outfile\" $libs_section_prefix $start_group_flag @\"$rspfile\" {{solibs}} {{libs}} $end_group_flag $libs_section_postfix". The previously defined parameters are required.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/yBkrTPH1SWmYgtc0Gg-QZQ/en-us_image_0000002828550691.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB0D18F226D9456DB81BEA4EF8369F3FB7DEC15974CE404012F7E0ECA0C85FFA)
7. **Set build parameters of HarmonyOS and add them to BUILDCONFIG.gn.**
  Create the **ohos/BUILD.gn** file in the **build/config** directory. This file defines a **config("compiler")**, which is registered with all build targets, and contains basic build options and macro definitions.
  Change the value of ohos_clang_base_path to the LLVM path in the local HarmonyOS SDK. The content to be added is as follows:
  ```
  import("//build/config/sysroot.gni")
  assert(is_ohos)
  
  ohos_clang_base_path = "/mnt/d/ohos/ohos-sdk/linux/native/llvm"
  ohos_clang_version = "15.0.4"
  
  if (is_ohos) {
    if (current_cpu == "arm") {
      abi_target = "arm-linux-ohos"
    } else if (current_cpu == "x86") {
      abi_target = ""
    } else if (current_cpu == "arm64") {
      abi_target = "aarch64-linux-ohos"
    } else if (current_cpu == "x86_64") {
      abi_target = "x86_64-linux-ohos"
    } else {
      assert(false, "Architecture not supported")
    }
  }
  
  config("compiler") {
    cflags = [
      "-ffunction-sections",
      "-fno-short-enums",
      "-fno-addrsig",
    ]
  
    cflags += [
      "-Wno-unknown-warning-option",
      "-Wno-int-conversion",
      "-Wno-unused-variable",
      "-Wno-misleading-indentation",
      "-Wno-missing-field-initializers",
      "-Wno-unused-parameter",
      "-Wno-c++11-narrowing",
      "-Wno-unneeded-internal-declaration",
      "-Wno-undefined-var-template",
      "-Wno-implicit-int-float-conversion",
    ]
    defines = [
      # The NDK has these things, but doesn't define the constants to say that it
      # does. Define them here instead.
      "HAVE_SYS_UIO_H",
    ]
  
    defines += [
      "OHOS",
      "__MUSL__",
      "_LIBCPP_HAS_MUSL_LIBC",
      "__BUILD_LINUX_WITH_CLANG",
      "__GNU_SOURCE",
      "_GNU_SOURCE",
    ]
  
    ldflags = [
      "-Wl,--no-undefined",
      "-Wl,--exclude-libs=libunwind_llvm.a",
      "-Wl,--exclude-libs=libc++_static.a",
  
      # Don't allow visible symbols from libraries that contain
      # assembly code with symbols that aren't hidden properly.
      # http://crbug.com/448386
      "-Wl,--exclude-libs=libvpx_assembly_arm.a",
    ]
  
    cflags += [ "--target=$abi_target" ]
    include_dirs = [
      "${sysroot}/usr/include/${abi_target}",
      "${ohos_clang_base_path}/lib/clang/${ohos_clang_version}/include",
    ]
  
    ldflags += [ "--target=$abi_target" ]
  
    # Assign any flags set for the C compiler to asmflags so that they are sent
    # to the assembler.
    asmflags = cflags
  }
  ```
8. **Adding the is_ohos judgment to build/config/compiler/BUILD.gn**
  Ensure that the build branches supported by HarmonyOS can be correctly taken. This is to prevent exceptions caused by any failure to verify the Clang version number. The details are as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/8lpLp-a3QAyxRFq_SK4eDg/en-us_image_0000002828670623.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=6587CE0FE0A0110A401A201071B65E30A053DACCAF1474416E8D81610223EE27)
9. **Use Linux to compile third-party libraries that are not adapted to HarmonyOS.**
  Currently, some third-party libraries are not adapted to HarmonyOS. You can use the Linux build configuration, for example, when you need to obtain the **config.h** file.
  Modify the BUILD.gn file in modules/video_capture. The details are as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/kCppq7ILQRW9VtC52FFVuQ/en-us_image_0000002800270736.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=6ABE80E10D0AC759AC37DE9B2FBD36A1D04DCA3B7D831AEC062DB18AB75C1281)
  Modify the BUILD.gn file in third_party/zlib. The details are as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/va_yMMRERcq0pFrxRi_e3g/en-us_image_0000002800110800.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=0BF0B3F4D8617DFCEF2DC60E49E7D1318944409F77B4A554465F87335BEB00DC)
  Modify the BUILD.gn file in third_party/libevent. The HarmonyOS SDK does not contain the **queue.h** file. You need to use the **queue.h** file in the **compat dir** directory. The details are as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/WJkM4LG8Te6_j4xltbdApw/en-us_image_0000002828550693.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=38326771E2ED09DD5573276721A757E4D49E5122759BB7B6C863DD1AA4A7B5A1)
10. **Compile the file.**
  Run the **GN** command to generate the corresponding ninja file, and then run the **ninja** command to compile the file.
  ```
  gn gen ../out/xxx --args='is_clang=true target_os="ohos" target_cpu="arm64" xxx'
  ninja -v -C ../out/xxx ${target_name} -j16
  ```
  You can add corresponding parameter information to the build instruction as required.
  To view the build command:
  Add **--ninja-args="-v -dkeeprsp"** to the **gn gen** command. The **gn gen** command will print the detailed build command and retain the generated **.rsp** file.
  To check who depends on a target:
  For example, gn refs out/intermediate/arm64_72 //pc:rtc_pc_base. will display all dependencies related to the target **//pc:rtc_pc_base** and list all other targets or files that reference the target.

#### FAQs

You may encounter some common problems during the HarmonyOS toolchain adaptation process for the GN project of WebRTC. The following analyzes these problems in detail.

1. **Assertion failed. Unsupported ARM OS**
  **Details**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/hfI-mzPYT0mK5pWXNaJ0Xg/en-us_image_0000002828670625.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=FEC340F2017C99ABF493C21281A454FC4AACC339EB9CED04FA3F50C73B38FBE6)
  **Cause/Solution**
  The third-party library does not check **is_ohos**. As a result, an incorrect branch is taken. Currently, many service modules are not adapted to HarmonyOS. You can use the Linux branch to ensure normal build.
  **Modification**
  Modify the BUILD.gn file in third_party/zlib.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/QEmAlGWBQKGajhreFEsQ1Q/en-us_image_0000002800270738.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=032718C22820D566296DA8175269B747F17FD73A4234F7FAE3E5AE43B387F4A1)
2. **Python cannot find the pkg-config file: No such file or directory: 'pkg-config'.**
  **Details:**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/NrmumbYYQzGeUaOGysf5LQ/en-us_image_0000002800110802.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=DADC6A3252095EA775786F960A362CAD8E2EDCD07DA4F314DB81E4FFFD3C7431)
  **Cause/Solution**
  The pkg-config plug-in is missing. Install the plug-in.
  **Instruction**
  ```
  sudo apt-get install pkg-config
  ```
3. **Unknown command line argument '-split-threshold-for-reg-with-hint=0'**
  **Details:**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/CrRBE_TFRIO-v8Nm_-kX_g/en-us_image_0000002828550695.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=DA53FD5CD50F0FDCE73C94B434615B1130AE84ECB76A0830199DF95A00FEF1A7)
  **Cause/Solution**
  During the build, a message is displayed, indicating that some configurations cannot be identified. In this case, you need to delete these configuration items.
  **Modification**
  Delete the following configurations from **build/config/compiler/BUILD.gn**:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/NKECyhLsRnWG8CafP0d4zQ/en-us_image_0000002828670627.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=435EF6988C13FD2774462100F17A5821916F8C0404FA7069A3F1E0C407A54AA8)
4. **Error caused by warning**
  **Details:**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/o3G6PSoxSJ2TLKaM2_FHqw/en-us_image_0000002800270740.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=C18CA86A87F8045FFD1F188208D54C0CE441DB61D9274DCA6C1205ACC96F8235)
  **Cause/Solution**
  The compiler driver sometimes (rarely) reports warnings before calling. The actual linker needs to check whether these warnings are also considered fatal errors. To avoid errors caused by warnings during compilation, you can add the compilation parameter treat_warnings_as_errors = false or remove the -Werror configured in config(treat_warnings_as_errors). The details are as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/OajvAxQBTFiARk6QUNPORA/en-us_image_0000002800110804.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC0E2000B2EBADC692A1C72BB9A7386E616FCF39BDE59274B0100D571363D673)
  **Modification**
  - Add the compilation instruction configuration item treat_warnings_as_errors. (Recommended)
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/lTLyG4VbQOuJodBzEfMzjQ/en-us_image_0000002828550697.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=44EC9ADC279DE94FCCCC13DFD3AC3215C28DE510E5AD38CE11593431F386AA6E)
  - Delete the following configurations from **build/config/compiler/BUILD.gn**:
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/JrKwxsP5SbawNH94QQwiWQ/en-us_image_0000002828670629.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE37BCAA6F4DD46CADA381DFB12B69A0BA9A5B28BFDF32BFA28142816E182198)
5. **error: reinterpret_cast from 'pthread_t' (aka 'unsigned long') to 'rtc::PlatformThreadId' (aka 'int') is not allowed**
  **Details:**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/tGqww9EWR3-6VLQQZIWsgw/en-us_image_0000002800270742.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=37A54139FE968F1AC3CB72973650F9B837E2485422F503938F1A09BF3438DD22)
  **Cause/Solution**
  The is_ohos function is not identified in the rtc_base/platform_thread_types.cc file. As a result, the internal branch is incorrectly executed, causing an exception. Currently, the gettid() API supported by HarmonyOS needs to be identified by is_ohos in the rtc_base/platform_thread_types.cc file, and then gettid() is called. As many service modules have not been identified and need to take the Linux branch, the definition of Linux should be retained.
  **Modification**
  - Configure the **is_ohos** variable in the **BUILD.gn** file in the root directory to identify HarmonyOS.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/xh7gHUm8QXCDjmQGuzjYvg/en-us_image_0000002800110806.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B30760D5A4137DC7416DD25EFFC15DCB6D0D8400CCF3AC8AA33578A825D2A7D)
  - Modify the service code in the rtc_base/platform_thread_types.cc file.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/7r0DG3L9SzKxdXEPuN2vyg/en-us_image_0000002828550699.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=B72DAA6E65B16EC23026F29D35EC52652C62A698FACB21DF9B5229C34E9E4AD7)
6. **fatal error: 'config.h' file not found**
  **fatal error: 'sys/queue.h' file not found**
  **Details:**
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/UOmtvMD-SFu6vm_nVYNmrg/en-us_image_0000002828670631.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=59F0D9117C3AAA06D3695C013B89CF95347CDA5AFAC43172A9B4B18F4F3FB1FB)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/MA8MpABXQoO8sVs88kzvmw/en-us_image_0000002800270744.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C474FD8B9D50050C5EE019E5B89F99403D47ADEACEC0614AE3870A2E13C6DA1)
  **Cause/Solution**
  If the **config.h** file cannot be found because libevent has not been adapted to HarmonyOS, you need to add the **is_ohos** judgment and search for **config.h** in the Linux file path.
  If the **sys/queue.h** file cannot be found and the HarmonyOS SDK does not contain the **queue.h** file, you need to use the **queue.h** file in the **compat dir** directory.
  **Modification**
  Modify the BUILD.gn file in third_party/libevent.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/IjWamdZtSpSKEqluCDM2FQ/en-us_image_0000002800110808.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=F1A327133C39CDE4AB40FF34C6D433E88229A1B4EBF00C6FD092EC021B53695C)
