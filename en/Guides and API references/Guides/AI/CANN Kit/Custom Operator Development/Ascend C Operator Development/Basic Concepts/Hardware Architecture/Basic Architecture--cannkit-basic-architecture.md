---
title: "Basic Architecture"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-basic-architecture
fileName: cannkit-basic-architecture
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Basic Concepts > Hardware Architecture"
updated: "2026-12-02 11:46:48"
---
# Basic Architecture

The following figure shows the overall hardware architecture. Operators developed based on Ascend C are transmitted through the data bus and finally run on the AI Core to collaborate with other basic units. The following programming model is introduced based on the abstraction of the hardware architecture. Understanding this content helps you better understand the programming model. For experienced developers who need to complete high-performance programming, it is even more important to learn about the hardware architecture. Many contents in the best practices are introduced based on this chapter.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/COEVo7_gTAaNOEnrtZ09cQ/en-us_image_0000002828670521.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=3FF903F2B40CF55F0955FDD2AAD572AFE9C1453AD94264CFE85B7A395E77AEBB)

The AI Core executes compute-intensive operators related to scalars, vectors, and tensors. In the AI Core, there are compute units (including the Cube Unit, Vector Unit, and Scalar Unit), storage units (including hardware storage and DMA units for data transfer), and control units. The hardware architecture is classified into **coupled architecture** and **decoupled architecture** based on whether the Cube Unit and Vector Unit are deployed on the same core.

Kirin 9050, Kirin 9020, Kirin 9030, and Kirin X90 series processors: coupled architecture

#### Coupled Architecture

The coupled architecture means that the Cube Unit and Vector Unit are deployed on the same core. See the following architecture diagram. The following figure illustrates the [storage units](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-storage-unit) and [compute units](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-computing-unit) in the computing architecture. Arrows indicate the data processing flow. MTE1, MTE2, and MTE3 represent the [DMA units](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-storage-unit).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/FNNiyoDaSa-EYiBzj7ySlA/en-us_image_0000002800270634.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=B22724372D11E195A5CD829996DF7FA435868AB55F7163905BCC8C8AB1BA7881)

The dotted line in the figure indicates that Kirin 9050, Kirin 9020, Kirin 9030, and Kirin X90 series processors support direct read and write of GM data by Scalar.

#### Decoupled Architecture

In the decoupled architecture, an AI Core is split into two independent cores, the AI Cube (AIC) and AI Vector (AIV). Each has its own Scalar Unit and can independently load code segments. In this way, the matrix compute and vector compute are decoupled, while the computing efficiency is optimized under unified system software scheduling. Data is transferred between the AIV and AIC through the Global Memory.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/8IfYEDEoTeOKjri17bTSOQ/en-us_image_0000002800110698.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0AE640969F722BB180F936A950DC07DD594327277A177919287D4A0DDA973C4)

- AIC architecture
  - Four parallel execution units (DMA units and compute units): MTE1, MTE2, Cube, and Scalar.
  - Seven memory units: GM (outside the core), L1, L0A, L0B, L0C, BiasTable buffer, and FixPipe buffer.
- AIV architecture
  - Four parallel execution units: MTE2, MTE3, Vector, and Scalar.
  - Two memory units: GM (outside the core) and UB.
- Typical compute data flow
  - Vector compute: GM-UB-[Vector]-UB-GM
  - Cube compute: GM-L1-L0A/L0B-Cube-L0C-FixPipe-GM and GM-L1-L0A/L0B-Cube-L0C-FixPipe-L1
