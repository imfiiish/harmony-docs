---
title: "API Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-api-overview
fileName: cannkit-api-overview
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Basic Concepts > Programming APIs"
updated: "2026-12-02 11:46:48"
---
# API Overview

Ascend C operator is programmed using the standard C++ syntax and a set of class library APIs. You can select appropriate APIs based on your requirements. The following figure shows the programming class library APIs of Ascend C. The operands of Ascend C APIs are of the tensor type: GlobalTensor and LocalTensor. The class library APIs are classified into basic APIs and high-level APIs.

- **Basic APIs**: Implement abstract hardware capabilities and open chip capabilities to ensure completeness and compatibility. The APIs marked as Instruction Set Architecture Special Interface (ISASI, hardware architecture-related APIs) do not guarantee compatibility across hardware versions.
- **High-level APIs**: Implement common compute algorithms to improve programming and development efficiency based on basic APIs. High-level APIs include math library, Matmul, and Softmax APIs. High-level APIs can ensure compatibility.

**Figure 1** Ascend C programming class library APIs

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/906JDKbgTiSscYATF8bodQ/en-us_image_0000002800110710.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=98EDAA60453BC1688B99C0C90BC58738965A9F16917D8A58EB2EF7E72AD70E2B)

Basic APIs are classified into the following types:

- Compute APIs, including scalar compute APIs, vector compute APIs, and matrix compute APIs, are used to call the Scalar Unit, Vector Unit, and Cube Unit to perform computation.
- Data transfer APIs. The compute APIs perform computation based on data in local memory. Therefore, data needs to be transferred from global memory to local memory, computed by calling the compute APIs, and then transferred from local memory to global memory. The APIs that perform the transfer process are called data transfer APIs, such as the [DataCopy](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/SIMD-API/basic_api/memory_vector_compute/data_move/DataCopy_GMAndUB_continuous.md) API.
- Memory management APIs, such as the **AllocTensor** and **FreeTensor** APIs, are used to allocate and manage memory.
- Synchronization control APIs, such as the **EnQue** and **DeQue** APIs, are used to implement communication and synchronization between tasks. Different API instructions may depend on each other. It can be learned from [Hardware Architecture Abstraction](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-hardware-architecture-abstraction) that different instructions are executed asynchronously in parallel. To ensure that instructions in different instruction queues are executed according to correct logic, synchronization instructions need to be sent to different units. Synchronization control APIs complete the process of sending synchronization instructions internally. You do not need to pay attention to the internal implementation logic. Instead, you can simply use the APIs to complete the process.
- Instruction Set Architecture Special APIs (ISASIs) are related to the hardware architecture. This type of APIs cannot ensure cross-hardware version compatibility.

**Compute APIs** involve the **following computation methods** based on data operation methods:

- Computation of the entire tensor: This type of computation is implemented through operator overloading. Operators (+, -, *, /, |, &, <, >, <=, >=, ==, !=) are supported to simplify the computation. Examples:
  dst = src1 + src2
- Computation of the first n data elements of a tensor: Computes the continuous n data elements of the source operand and continuously writes the data to the destination operand to solve the continuous computing problem of the one-dimensional tensor. Examples:
  Add(dst, src1, src2, n);

The following figure uses vector addition as an example to show the characteristics of these computation methods.

**Figure 2** Characteristics of computation methods of compute APIs

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/9N9c-AnkSASnB73YZdGXVw/en-us_image_0000002828550603.png?HW-CC-KV=V1&HW-CC-Date=20261205T130507Z&HW-CC-Expire=31536000000&HW-CC-Sign=8EAD563B9C57836CDFFD97C772DAEA75762F17EDD13800D00D03D66914C979C8)
