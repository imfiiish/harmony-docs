---
title: "Audio Creation Overview (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-suite
fileName: audio-suite
lang: en
section: "Guides and API references > Guides > Media > Audio Kit > Audio Creation"
updated: "2026-12-02 11:47:29"
---
# Audio Creation Overview (C/C++)

Starting from API version 22, [OHAudioSuite](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudiosuite) is provided for audio creation. OHAudioSuite is a professional audio effects processing interface designed to help you efficiently build audio creation applications. It offers high-quality, low-latency, intelligent audio processing capabilities, and integrates a variety of audio effects such as noise reduction, equalization, and vocal separation. You can easily integrate these features into your application based on specific use cases.

OHAudioSuite is built around three core concepts: engine, pipeline, and node.

**Figure 1** Implementation principle of audio creation

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/8BYIba01QZ-1hxv9MiJocA/en-us_image_0000002800269924.png?HW-CC-KV=V1&HW-CC-Date=20261205T130446Z&HW-CC-Expire=31536000000&HW-CC-Sign=6EDCA4FD375EC983A3D4DBCA08AFED49AB7304DF67EB000347042A34F0D3AEA3)

#### Engine

The engine in [OHAudioSuite](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudiosuite) is an object that centrally manages audio pipelines and controls [offline editing (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-suite-manual-rendering) and [real-time preview (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-suite-real-time-rendering). You can build audio processing chains based on your requirements. The calling process is shown in the figure above: initiated by the app, the interfaces of [OHAudioSuite](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudiosuite) are called to sequentially create an engine, pipelines, and nodes. The created nodes are then connected within a pipeline to transmit PCM (Pulse Code Modulation) audio data, enabling the corresponding effect nodes to perform audio effect processing. When a pipeline is stopped, you can connect, disconnect, and remove nodes with certain restrictions (for specific rules, see [Pipeline Usage Rules](#pipeline-usage-rules)), achieving complex audio effect processing by adjusting node orchestration.

An engine supports the creation of up to 10 pipelines. Before API version 26.0.0, at most one pipeline could be dedicated to real-time preview. Starting from API version 26.0.0, the number of real-time preview pipelines is no longer separately restricted, but the total number of pipelines must still not exceed 10.

#### Node

#### Introduction to Nodes

A node is the minimum unit of audio rendering. It provides the corresponding audio effect processing capability based on its functionality. Nodes themselves cannot be called independently; they must be attached to pipelines and engines for use.

[OHAudioSuite](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudiosuite) supports three types of nodes: input node, output node, and effect node.

| Node Type | Description |
| --- | --- |
| input node | Supports input of PCM audio data in various formats. |
| effect node | Provides audio effect processing. For details about the currently supported effect nodes, see [Audio Effects (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-suite-effects). |
| output node | Supports setting the PCM format of the output audio. |

For details about the complete node types, see [OH_AudioNode_Type](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audionode_type).

#### Functionalities of Nodes

- Input nodes are responsible for processing the input of PCM audio data and obtaining data from the application side.
- Output nodes are responsible for processing the output of PCM audio data. You can set the output format of audio data.
- In [offline editing (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-suite-manual-rendering) scenarios, audio effect nodes such as equalizers, source separation, sound field effects, noise reduction, voice beautification, environment effects, and audio mixer are supported.
- [Real-time preview (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-suite-real-time-rendering) scenarios support only equalizer effect nodes before API version 23 and all effect nodes in API version 23 and later.
- Audio effect nodes such as equalizers, source separation, sound field effects, and noise reduction support corresponding audio effect processing functionalities and multi-audio mixing operations. The output format of PCM audio data can be set (such as [OH_Audio_SampleFormat (bit depth)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audio_sampleformat), [OH_Audio_SampleRate (sampling rate)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audio_samplerate), and [OH_AudioChannelLayout (number of channels)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-channel-layout-h#oh_audiochannellayout)).

#### Pipeline

A pipeline is an object that centrally manages the connection and configuration of audio nodes. It supports two working modes: [offline editing (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-suite-manual-rendering) and [real-time preview (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-suite-real-time-rendering).

The pipeline data processing uses a reverse drive mechanism. Initiated by [OH_AudioSuiteEngine_RenderFrame()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-engine-h#oh_audiosuiteengine_renderframe) or [OH_AudioSuiteEngine_MultiRenderFrame()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-engine-h#oh_audiosuiteengine_multirenderframe), the output node requests data from the upstream connected nodes level by level, ultimately prompting the input node's [OH_InputNode_RequestDataCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-engine-h#oh_inputnode_requestdatacallback) callback function to request the audio data to be processed from the developer.

**Figure 2** Pipeline running state

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/hG7OkDIGRiK59jioMd2vDQ/en-us_image_0000002800109988.png?HW-CC-KV=V1&HW-CC-Date=20261205T130446Z&HW-CC-Expire=31536000000&HW-CC-Sign=270DEDC55BEF2643E2B0ADF1033889DB44B0F4B9A03588C9A44A1BA786401DD8)

The table below describes these states.

| State | Description |
| --- | --- |
| stopped | Initial state, or entered from the working state via the [OH_AudioSuiteEngine_StopPipeline()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-engine-h#oh_audiosuiteengine_stoppipeline) command. After switching to the stopped state, each node releases its buffers. |
| running | Working state, or entered from the initial state via the [OH_AudioSuiteEngine_StartPipeline()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-engine-h#oh_audiosuiteengine_startpipeline) command. This function performs a pipeline integrity check, including whether there are valid connections and whether any node has connection errors. |

#### Functionalities of Pipelines

- The pipeline is the audio effect chain in [OHAudioSuite](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudiosuite) that supports applications in rendering PCM audio data. The pipeline supports flexible networking between nodes, providing a richer and more flexible audio creation experience.
- The pipeline is used in the following scenarios:
  Create an input node, an effect node (for example, an equalizer node [EFFECT_NODE_TYPE_EQUALIZER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audionode_type)), and an output node, and connect them in the order of input node -> effect node -> output node to form a pipeline that implements the equalizer function (for a specific code example, see [Basic Offline Editing](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-suite-manual-rendering#basic-offline-editing)). Pipelines also support multi-input scenarios (for a specific code example, see [Mixing and Cascading](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-suite-manual-rendering#mixing-and-cascading)), where PCM data from each input passes through its respective effect node and is then mixed before output.

#### Pipeline Usage Rules

A pipeline is composed of nodes. The rules for creating nodes in a pipeline are as follows.

- When a pipeline creates a node through the [OH_AudioSuiteEngine_CreateNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-engine-h#oh_audiosuiteengine_createnode) API, if the number of created nodes exceeds the system limit, the API returns the error code [AUDIOSUITE_ERROR_CREATED_EXCEED_SYSTEM_LIMITS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audiosuite_result).
  - Before API version 24, the number of input nodes [INPUT_NODE_TYPE_DEFAULT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audionode_type) must not exceed 5. Starting from API version 24, the number of input nodes [INPUT_NODE_TYPE_DEFAULT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audionode_type) must not exceed 15.
  - The number of output nodes [OUTPUT_NODE_TYPE_DEFAULT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audionode_type) must not exceed 1.
  - The number of mixer nodes [EFFECT_NODE_TYPE_AUDIO_MIXER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audionode_type) must not exceed 3.
  - The number of source separation nodes [EFFECT_MULTII_OUTPUT_NODE_TYPE_AUDIO_SEPARATION](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audionode_type) must not exceed 1.
  - Before API version 24, the number of other effect nodes of each type must not exceed 5. Starting from API version 24, the number of other effect nodes of each type must not exceed 15.
- Each pipeline must have at least one input node and exactly one output node.
- Before creating a node, call [OH_AudioSuiteEngine_IsNodeTypeSupported()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-engine-h#oh_audiosuiteengine_isnodetypesupported) to check whether the node type is supported to avoid node creation failure.
- Input and output nodes support node format setting, whereas other nodes do not. The input format is the audio format of the audio source, and the output format is the audio format that you expect to output.

The rules for orchestrating nodes in a pipeline are as follows:

- The connection order of nodes in a pipeline is as follows: input node -> effect node -> output node.
- The source separation effect node [EFFECT_MULTII_OUTPUT_NODE_TYPE_AUDIO_SEPARATION](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audionode_type) can only be connected to an output node. There is no such restriction for other effect nodes.
- The audio mixer effect node [EFFECT_NODE_TYPE_AUDIO_MIXER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-suite-base-h#oh_audionode_type) supports multiple input connections, whereas other nodes do not.
- Node connections are unidirectional, and reverse connections from subsequent nodes to preceding nodes are not supported. The input node is the first node in each pipeline, and the output node is the last node in each pipeline.

#### Complete Sample Code

- Sample Code for Audio Creation
