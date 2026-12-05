---
title: "Basic APIs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-programmingapi-basic-apis
fileName: cannkit-programmingapi-basic-apis
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Basic Concepts > Programming APIs"
updated: "2026-12-02 11:46:49"
---
# Basic APIs

#### Data Movement

Data movement APIs, including [common data movement](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/api_list.md) and [real-time format conversion](https://www.hiascend.com/en-sg/document/detail/en/CANNCommunityEdition/latest/API/ascendcopapi/docs/en/api/api_list.md)

- Common data movement API: moves continuous or discontinuous data.
- Real-time format conversion API: implements format conversion during data movement.

#### Memory management and sync control

The Ascend C programming paradigm divides the processing program in the operator core into multiple pipeline tasks, completes inter-task communication and synchronization through queues, and manages resources such as memories and events through a unified resource management module (Pipe).

Ascend C provides a group of APIs for memory management and synchronization control. You can use these APIs to implement task synchronization and memory management.

The core APIs are as follows:

- **AllocTensor**: allocates tensors from the queue. The size of the tensor is the length of each memory block during **InitBuffer**.
- **FreeTensor**: releases specified tensors in the queue for subsequent use.
- **EnQue**: adds tensors to the queue.
- **DeQue**: obtains tensors from the queue for subsequent processing.
