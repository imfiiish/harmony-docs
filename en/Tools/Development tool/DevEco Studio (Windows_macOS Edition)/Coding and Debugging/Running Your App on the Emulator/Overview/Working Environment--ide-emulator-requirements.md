---
title: "Working Environment"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-requirements
fileName: ide-emulator-requirements
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Running Your App on the Emulator > Overview"
updated: "2026-12-03 06:51:14"
---
# Working Environment

An emulator instance is created and runs on the local computer. It delivers smooth performance and stability when you run and debug apps or atomic services, yet it consumes a certain amount of host resources. Ensure that sufficient system CPU and memory resources are available. Specific runtime environment requirements are listed as follows. If your computer does not meet the minimum configuration requirements for the emulator, your experience may be suboptimal.

Requirements for Windows

| Item | Minimum Requirements | Recommendation |
| --- | --- | --- |
| Operating system | Windows 10 Enterprise/Pro/Education (build version: 10.0.18363 or later) | Latest 64-bit Windows |
| CPU | 64-bit processor with second level address translation (SLAT)Support for the AES instruction setSupport for VM monitor mode extensions (Intel VT-x)Running the Emulator in a virtual machine system: not supportedWindows Arm-based CPUs: not supportedSupported CPU models: models released after 2017 | Latest Intel Core i5, i7, and i9 series CPUsLatest AMD Ryzen 5, 7, and 9 series CPUsLaptops with CPUs featuring suffixes H/HK/HX, or desktops with CPU suffixes S/F/K Intel® Core™ N-series and U-series processors: not recommended due to their insufficient performance |
| Random Access Memory (RAM) | 16 GB | 32 GB or above |
| Disk space | 16 GB | 32 GB or above (SSD recommended) |
| Screen | Screen resolution: 1280 × 800 or higher | Screen resolution: 1920 × 1080 or higher |
| GPU | OpenGL 4.1 or laterIntegrated GPUs released after 2017, or discrete GPUs with 4 GB or more of VRAMFor DevEco Studio 6.0.0 Release and later versions: AMD GPU display driver 24.1.1 or later | OpenGL 4.1 or laterLatest integrated GPULatest discrete GPU with 8 GB or more of VRAM and the latest driver |

Requirements for macOS

| Item | Minimum Requirements | Recommendation |
| --- | --- | --- |
| Operating system | Operating system: macOS 12.5 or later | Latest 64-bit macOS |
| CPU | Running the Emulator in a virtual machine system: not supportedApple Silicon chips: supported; Intel chips: not supported | Latest Apple Silicon |
| RAM | 8 GB | 16 GB or above |
| Disk space | 16 GB | 32 GB or above |
| Screen | Screen resolution: 1280 × 800 or higher | Screen resolution: 1920 × 1080 or higher |
| GPU | OpenGL 4.1 or later | OpenGL 4.1 or later |

For details about how to run and use the Emulator on Linux, see [Using the Emulator](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-commandline-emulator).
