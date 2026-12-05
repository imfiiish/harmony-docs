---
title: "Debugging Native Child Processes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-debug-native-child-process
fileName: ide-debug-native-child-process
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App > Code Debugging > Native Code Debugging"
updated: "2026-12-03 06:51:50"
---
# Debugging Native Child Processes

Since version 26.0.0, DevEco Studio supports debugging of native child processes, including [extension processes (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/capi-nativechildprocess-development-guideline) and [child processes developed with bin files integrated into the app package](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/hap-bin).

#### Constraints

- For debugging extension processes (C/C++), 2-in-1 devices running API version 26.0.0 or later are supported. For debugging child processes developed with bin files integrated into the app package, 2-in-1 devices running API version 26.0.1 or later are supported.
- For child processes created via OH_Ability_StartNativeChildProcess, debugging is unavailable for processes running in isolation mode (NCP_ISOLATION_MODE_ISOLATED = 1).
- For child processes created via OH_Ability_CreateNativeChildProcess, debugging is unavailable for processes with independent UIDs.

#### Debugging Configuration

The debugger automatically searches for symbol files in the module build output directory.

```
<module>/build/<product>/intermediates/libs/<target>/<abi>/
```

By default, both **<product>** and *<target>* are set to **default**, and **<abi>** is determined by the device architecture (such as **arm64-v8a** or **x86_64**).

Generally, no additional configuration is required for the .so or .bin files compiled locally. Manual configuration is required in the following scenarios.

#### Adding a Symbol Path

**Scenario**: Debugging a .bin file or a .so file that is not compiled locally.

Open the **Run/Debug Configurations** panel, choose **Debugger** > **LLDB Startup Commands**, and click **+** to add commands. Multiple paths are supported.

```
settings append target.exec-search-paths "<Path to the folder containing the symbol file>"
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/H7tvpwrHR9G38XrhL9GMxA/en-us_image_0000002821822571.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=8AF46070B2AB21B8DAF8599BD1289C76BDE93701655EB758674A66415EADD700)

#### Adding Source Code Mapping

**Scenario**: When the .so or .bin file is not compiled locally, the compile-time path differs from the local source code path, which prevents breakpoints from being hit. Source code mapping must be added.

Open the **Run/Debug Configurations** panel, choose **Debugger** > **LLDB Startup Commands**, and click **+** to add commands.

```
settings set target.source-map "<Compile-time path>" "<Local source code path>"
```

- Compile-time path: source code path recorded in the symbol file, which can be viewed using dwarfdump or LLDB image dump symfile.
- Local source code path: actual path of the local source code file.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/jaXzvp-SS9Ov-Mnrmac0iA/en-us_image_0000002792862658.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=522B287A8C9373386BCBFB12A9E246B96824267670F11050EBF759043EB9135A)

During debugging, if a source code file cannot be found, DevEco Studio also displays a notification at the top of the disassembly window, which you can click to directly select a local file for mapping.

#### Debugging Modes

Native child processes can be debugged via the attach mode. You can directly select the target child process in the attach window to start debugging.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/34nWLOpMSxirhbK0qd5hsw/en-us_image_0000002821742571.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=7AD423896AC666235301D42120ADDA62A30996B017A9F7043E7ADB594C8F6EE7)

Alternatively, attach to the main process first, then click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/PvJzfhtUSxiq4JlDOioZNA/en-us_image_0000002821742567.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=C19E0AA1484267B1763E8CD40AD4A51CA53C15CD61EB0BDF8143D7AE327EA6E9) on the **Debugger** panel to open the attach window, and select the child process for debugging.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/fGSu9igYTu-Lu9LorX-cOw/en-us_image_0000002821742569.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2F34EEAB8D3CE8045C28A8181A0D1052E4EC0A6464600E890D6194450C838DE)

#### FAQs

| Issue | Solution |
| --- | --- |
| A breakpoint appears as a hollow circle and is not hit. | The compile-time path is inconsistent with the local path. Add source code mapping. |
| The call stack contains only addresses without function names. | The symbol file is not loaded. Check the symbol path configuration. |
| The system prompts that the symbol file cannot be found. | The module is not compiled or the compilation output is empty. Rebuild the project. |
