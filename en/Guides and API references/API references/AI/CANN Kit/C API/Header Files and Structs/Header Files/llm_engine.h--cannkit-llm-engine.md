---
title: "llm_engine.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit-llm-engine
fileName: cannkit-llm-engine
lang: en
section: "Guides and API references > API references > AI > CANN Kit > C API > Header Files and Structs > Header Files"
updated: "2026-12-02 11:53:37"
---
# llm_engine.h

#### Overview

This file defines APIs for LLM model inference.

**File to include:** <CANNKit/llm_engine.h>

**Library:** libcann_llm_engine.so

**System capability:** SystemCapability.AI.CANN.LLMEngine

**Since:** 6.1.1(24)

**Related module:** [CANN](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit)

#### Summary

#### Types

| Name | Description |
| --- | --- |
| typedef struct [HMS_LLMEngine_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_context) [HMS_LLMEngine_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_context) | Defines the alias of the LLM engine context. |
| typedef struct [HMS_LLMEngine_Executor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_executor) [HMS_LLMEngine_Executor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_executor) | Defines the LLM engine executor. |
| typedef struct [HMS_LLMEngine_Prompt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_prompt) [HMS_LLMEngine_Prompt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_prompt) | Defines the text input for the LLM engine. |
| typedef void(* [callbackFunctionType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#callbackfunctiontype)) (const [HMS_LLMEngine_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_context) *) | Defines the generation callback function. |

#### Enums

| Name | Description |
| --- | --- |
| [HMS_LLMEngine_InferPerfMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_inferperfmode) { [HMS_LLMENGINE_INFERPERF_UNSET](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit) = 0, [HMS_LLMENGINE_INFERPERF_LOW](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit), [HMS_LLMENGINE_INFERPERF_MIDDLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit), [HMS_LLMENGINE_INFERPERF_HIGH](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit), [HMS_LLMENGINE_INFERPERF_EXTREME_HIGH](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit) } | Enumerates inference performance modes. |

#### Functions

| Name | Description |
| --- | --- |
| [HMS_LLMEngine_Executor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_executor) * [HMS_LLMEngineExecutor_CreateFromExecutorJson](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengineexecutor_createfromexecutorjson) (const char *jsonFile) | Creates an LLM engine executor handle using a JSON configuration file. |
| void [HMS_LLMEngine_Context_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_context_destroy) ([HMS_LLMEngine_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_context) **ctx) | Destroys the LLM engine context. |
| [HMS_LLMEngine_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_context) * [HMS_LLMEngineContext_CreateFromContextJson](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmenginecontext_createfromcontextjson) (const char *jsonFile) | Creates an LLM engine context handle using a JSON configuration file. |
| void [HMS_LLMEngineExecutor_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengineexecutor_destroy) ([HMS_LLMEngine_Executor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_executor) **executor) | Destroys an LLM engine executor, deallocating its memory. |
| [HMS_LLMEngine_Prompt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_prompt) * [HMS_LLMEnginePrompt_Create](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengineprompt_create) (void) | Creates an LLM engine prompt handle. |
| OH_NN_ReturnCode [HMS_LLMEnginePrompt_SetText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengineprompt_settext) ([HMS_LLMEngine_Prompt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_prompt) *prompt, const char *text) | Sets the text input. |
| OH_NN_ReturnCode [HMS_LLMEnginePrompt_SetTokenId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengineprompt_settokenid) ([HMS_LLMEngine_Prompt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_prompt) *prompt, int32_t *tokenIds, uint32_t tokenNum) | Sets the input token IDs. |
| void [HMS_LLMEnginePrompt_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengineprompt_destroy) ([HMS_LLMEngine_Prompt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_prompt) **prompt) | Destroys the LLM engine prompt handle. |
| OH_NN_ReturnCode [HMS_LLMEngineContext_SetOnOneTokenGenerateDoneFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmenginecontext_setononetokengeneratedonefunc) ([HMS_LLMEngine_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_context) *ctx, [callbackFunctionType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#callbackfunctiontype) func) | Sets the callback function triggered during token generation. |
| OH_NN_ReturnCode [HMS_LLMEngineContext_SetOnAllTokensGenerateDoneFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmenginecontext_setonalltokensgeneratedonefunc) ([HMS_LLMEngine_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_context) *ctx, [callbackFunctionType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#callbackfunctiontype) func) | Sets the callback function triggered when all tokens are fully generated. |
| OH_NN_ReturnCode [HMS_LLMEngineContext_SetOnGenerateAsyncFailed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmenginecontext_setongenerateasyncfailed) ([HMS_LLMEngine_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_context) *ctx, [callbackFunctionType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#callbackfunctiontype) func) | Sets the callback function triggered upon generation failure. |
| OH_NN_ReturnCode [HMS_LLMEngineContext_GetOneGenerationLen](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmenginecontext_getonegenerationlen) (const [HMS_LLMEngine_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_context) *ctx, uint32_t *len) | Obtains the length of the generated text chunk. |
| OH_NN_ReturnCode [HMS_LLMEngineContext_GetOneGeneration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmenginecontext_getonegeneration) (const [HMS_LLMEngine_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_context) *ctx, char *generation, uint32_t len) | Obtains the generated text chunk. |
| OH_NN_ReturnCode [HMS_LLMEngineContext_GetAllGenerationLen](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmenginecontext_getallgenerationlen) (const [HMS_LLMEngine_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_context) *ctx, uint32_t *len) | Obtains the total length of all generated text. |
| OH_NN_ReturnCode [HMS_LLMEngineContext_GetAllGeneration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmenginecontext_getallgeneration) (const [HMS_LLMEngine_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_context) *ctx, char *generation, uint32_t len) | Obtains all generated text. |
| OH_NN_ReturnCode [HMS_LLMEngineContext_GetOneTokenGeneration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmenginecontext_getonetokengeneration) (const [HMS_LLMEngine_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_context) *ctx, int32_t *genToken) | Obtains the generated token ID. |
| OH_NN_ReturnCode [HMS_LLMEngineContext_GetAllTokenGenerationLen](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmenginecontext_getalltokengenerationlen) (const [HMS_LLMEngine_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_context) *ctx, uint32_t *len) | Obtains the length of all generated token IDs. |
| OH_NN_ReturnCode [HMS_LLMEngineContext_GetAllTokenGeneration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmenginecontext_getalltokengeneration) (const [HMS_LLMEngine_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_context) *ctx, int32_t *genToken, uint32_t len) | Obtains all generated token IDs. |
| OH_NN_ReturnCode [HMS_LLMEngineExecutor_Generate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengineexecutor_generate) ([HMS_LLMEngine_Executor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_executor) *executor, [HMS_LLMEngine_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_context) *ctx, const [HMS_LLMEngine_Prompt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_prompt) *prompt) | Executes synchronous LLM inference. |
| OH_NN_ReturnCode [HMS_LLMEngineExecutor_GenerateAsync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengineexecutor_generateasync) ([HMS_LLMEngine_Executor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_executor) *executor, [HMS_LLMEngine_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_context) *ctx, const [HMS_LLMEngine_Prompt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_prompt) *prompt) | Executes asynchronous LLM inference. |
| OH_NN_ReturnCode [HMS_LLMEngineExecutor_SetInferencePerfMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengineexecutor_setinferenceperfmode) ([HMS_LLMEngine_Executor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_executor) *executor, [HMS_LLMEngine_InferPerfMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_inferperfmode) inferPerfMode) | Sets the inference performance mode. |
| OH_NN_ReturnCode [HMS_LLMEngineContext_GetTotalTimeMs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmenginecontext_gettotaltimems) (const [HMS_LLMEngine_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_context) *ctx, double *ms) | Obtains the total consumed time, in ms. |
| OH_NN_ReturnCode [HMS_LLMEngineContext_GetPrefillTimeMs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmenginecontext_getprefilltimems) (const [HMS_LLMEngine_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_context) *ctx, double *ms) | Obtains the prefill time, in ms. |
| OH_NN_ReturnCode [HMS_LLMEngineContext_GetDecodeTimeMs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmenginecontext_getdecodetimems) (const [HMS_LLMEngine_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_context) *ctx, double *ms) | Obtains the decoding time, in ms. |
| OH_NN_ReturnCode [HMS_LLMEngineContext_GetInputTokenCount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmenginecontext_getinputtokencount) (const [HMS_LLMEngine_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_context) *ctx, uint64_t *count) | Obtains the number of input tokens. |
| OH_NN_ReturnCode [HMS_LLMEngineContext_GetOutputTokenCount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmenginecontext_getoutputtokencount) (const [HMS_LLMEngine_Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hms_llmengine_context) *ctx, uint64_t *count) | Obtains the number of output tokens. |
