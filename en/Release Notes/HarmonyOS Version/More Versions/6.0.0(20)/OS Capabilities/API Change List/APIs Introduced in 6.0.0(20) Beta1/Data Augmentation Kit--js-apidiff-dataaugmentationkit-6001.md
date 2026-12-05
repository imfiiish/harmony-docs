---
title: "Data Augmentation Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-dataaugmentationkit-6001
fileName: js-apidiff-dataaugmentationkit-6001
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta1"
updated: "2026-09-14 03:12:12"
---
# Data Augmentation Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace rag Difference: declare namespace rag | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: rag; API declaration: interface LLMStreamAnswer Difference: interface LLMStreamAnswer | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: LLMStreamAnswer; API declaration: isFinished: boolean; Difference: isFinished: boolean; | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: LLMStreamAnswer; API declaration: chunk: string; Difference: chunk: string; | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: LLMStreamAnswer; API declaration: err?: BusinessError<string>; Difference: err?: BusinessError<string>; | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: rag; API declaration: enum LLMRequestStatus Difference: enum LLMRequestStatus | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: LLMRequestStatus; API declaration: LLM_SUCCESS = 0 Difference: LLM_SUCCESS = 0 | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: LLMRequestStatus; API declaration: LLM_REQUEST_ERROR = 1 Difference: LLM_REQUEST_ERROR = 1 | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: LLMRequestStatus; API declaration: LLM_LOAD_FAILED = 2 Difference: LLM_LOAD_FAILED = 2 | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: LLMRequestStatus; API declaration: LLM_TIMEOUT = 3 Difference: LLM_TIMEOUT = 3 | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: LLMRequestStatus; API declaration: LLM_BUSY = 4 Difference: LLM_BUSY = 4 | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: rag; API declaration: interface LLMRequestInfo Difference: interface LLMRequestInfo | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: LLMRequestInfo; API declaration: chatId: number; Difference: chatId: number; | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: LLMRequestInfo; API declaration: status: LLMRequestStatus; Difference: status: LLMRequestStatus; | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: rag; API declaration: abstract class ChatLLM Difference: abstract class ChatLLM | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: ChatLLM; API declaration: abstract streamChat(query: string, callback: Callback<LLMStreamAnswer>): Promise<LLMRequestInfo>; Difference: abstract streamChat(query: string, callback: Callback<LLMStreamAnswer>): Promise<LLMRequestInfo>; | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: rag; API declaration: interface Config Difference: interface Config | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: Config; API declaration: llm: ChatLLM; Difference: llm: ChatLLM; | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: Config; API declaration: retrievalConfig: retrieval.RetrievalConfig; Difference: retrievalConfig: retrieval.RetrievalConfig; | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: Config; API declaration: retrievalCondition: retrieval.RetrievalCondition; Difference: retrievalCondition: retrieval.RetrievalCondition; | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: rag; API declaration: interface Answer Difference: interface Answer | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: Answer; API declaration: chunk: string; Difference: chunk: string; | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: Answer; API declaration: data?: Array<retrieval.ItemInfo>; Difference: data?: Array<retrieval.ItemInfo>; | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: rag; API declaration: enum StreamType Difference: enum StreamType | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: StreamType; API declaration: THOUGHT = 0 Difference: THOUGHT = 0 | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: StreamType; API declaration: REFERENCE = 1 Difference: REFERENCE = 1 | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: StreamType; API declaration: ANSWER = 2 Difference: ANSWER = 2 | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: rag; API declaration: interface Stream Difference: interface Stream | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: Stream; API declaration: type: StreamType; Difference: type: StreamType; | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: Stream; API declaration: answer: Answer; Difference: answer: Answer; | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: Stream; API declaration: isFinished: boolean; Difference: isFinished: boolean; | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: rag; API declaration: interface RunConfig Difference: interface RunConfig | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: RunConfig; API declaration: answerTypes: Array<StreamType>; Difference: answerTypes: Array<StreamType>; | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: rag; API declaration: interface FeedbackInfo Difference: interface FeedbackInfo | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: FeedbackInfo; API declaration: runId: number; Difference: runId: number; | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: FeedbackInfo; API declaration: score: number; Difference: score: number; | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: FeedbackInfo; API declaration: source?: Record<StreamType, Answer>; Difference: source?: Record<StreamType, Answer>; | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: FeedbackInfo; API declaration: comment?: string; Difference: comment?: string; | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: rag; API declaration: interface RagSession Difference: interface RagSession | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: RagSession; API declaration: streamRun(question: string, config: RunConfig, callback: AsyncCallback<Stream>): Promise<number>; Difference: streamRun(question: string, config: RunConfig, callback: AsyncCallback<Stream>): Promise<number>; | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: RagSession; API declaration: close(): Promise<void>; Difference: close(): Promise<void>; | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: rag; API declaration: function createRagSession(context: common.Context, config: Config): Promise<RagSession>; Difference: function createRagSession(context: common.Context, config: Config): Promise<RagSession>; | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: rag; API declaration: function feedback(context: common.Context, feedbackInfo: FeedbackInfo): Promise<void>; Difference: function feedback(context: common.Context, feedbackInfo: FeedbackInfo): Promise<void>; | api/@hms.data.rag.d.ts |
| API added | NA | Class Name: global; API declaration: declare namespace retrieval Difference: declare namespace retrieval | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: function getRetriever(config: RetrievalConfig): Promise<Retriever>; Difference: function getRetriever(config: RetrievalConfig): Promise<Retriever>; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: interface RetrievalConfig Difference: interface RetrievalConfig | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: RetrievalConfig; API declaration: channelConfigs: Array<ChannelConfig>; Difference: channelConfigs: Array<ChannelConfig>; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: interface ChannelConfig Difference: interface ChannelConfig | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: ChannelConfig; API declaration: channelType: ChannelType; Difference: channelType: ChannelType; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: ChannelConfig; API declaration: context: common.BaseContext; Difference: context: common.BaseContext; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: ChannelConfig; API declaration: dbConfig: DbConfig; Difference: dbConfig: DbConfig; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: enum ChannelType Difference: enum ChannelType | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: ChannelType; API declaration: VECTOR_DATABASE = 0 Difference: VECTOR_DATABASE = 0 | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: ChannelType; API declaration: INVERTED_INDEX_DATABASE = 1 Difference: INVERTED_INDEX_DATABASE = 1 | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: type DbConfig = relationalStore.StoreConfig; Difference: type DbConfig = relationalStore.StoreConfig; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: interface Retriever Difference: interface Retriever | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: Retriever; API declaration: retrieveRdb(query: string, condition: RetrievalCondition): Promise<RdbRecords>; Difference: retrieveRdb(query: string, condition: RetrievalCondition): Promise<RdbRecords>; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: interface RetrievalCondition Difference: interface RetrievalCondition | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: RetrievalCondition; API declaration: recallConditions: Array<RecallCondition>; Difference: recallConditions: Array<RecallCondition>; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: RetrievalCondition; API declaration: rerankMethod?: RerankMethod; Difference: rerankMethod?: RerankMethod; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: RetrievalCondition; API declaration: resultCount?: number; Difference: resultCount?: number; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: type RecallCondition = InvertedIndexRecallCondition \| VectorRecallCondition; Difference: type RecallCondition = InvertedIndexRecallCondition \| VectorRecallCondition; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: interface InvertedIndexRecallCondition Difference: interface InvertedIndexRecallCondition | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: InvertedIndexRecallCondition; API declaration: ftsTableName: string; Difference: ftsTableName: string; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: InvertedIndexRecallCondition; API declaration: fromClause: string; Difference: fromClause: string; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: InvertedIndexRecallCondition; API declaration: primaryKey: Array<ColumnName>; Difference: primaryKey: Array<ColumnName>; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: InvertedIndexRecallCondition; API declaration: responseColumns: Array<ColumnName>; Difference: responseColumns: Array<ColumnName>; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: InvertedIndexRecallCondition; API declaration: invertedIndexStrategies?: Array<InvertedIndexStrategy>; Difference: invertedIndexStrategies?: Array<InvertedIndexStrategy>; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: InvertedIndexRecallCondition; API declaration: recallName?: RecallName; Difference: recallName?: RecallName; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: InvertedIndexRecallCondition; API declaration: filters?: Array<FilterInfo>; Difference: filters?: Array<FilterInfo>; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: InvertedIndexRecallCondition; API declaration: deepSize?: number; Difference: deepSize?: number; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: type ColumnName = string; Difference: type ColumnName = string; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: type RecallName = string; Difference: type RecallName = string; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: interface FilterInfo Difference: interface FilterInfo | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: FilterInfo; API declaration: columns: Array<ColumnName>; Difference: columns: Array<ColumnName>; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: FilterInfo; API declaration: operator?: Operator; Difference: operator?: Operator; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: FilterInfo; API declaration: filterValue?: FilterValue; Difference: filterValue?: FilterValue; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: FilterInfo; API declaration: filterRange?: FilterRange; Difference: filterRange?: FilterRange; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: type FilterValue = string \| number \| bigint; Difference: type FilterValue = string \| number \| bigint; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: interface FilterRange Difference: interface FilterRange | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: FilterRange; API declaration: max: number; Difference: max: number; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: FilterRange; API declaration: min: number; Difference: min: number; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: enum Operator Difference: enum Operator | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: Operator; API declaration: OP_EQ = '=' Difference: OP_EQ = '=' | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: Operator; API declaration: OP_NE = '!=' Difference: OP_NE = '!=' | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: Operator; API declaration: OP_LT = '<' Difference: OP_LT = '<' | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: Operator; API declaration: OP_LE = '<=' Difference: OP_LE = '<=' | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: Operator; API declaration: OP_GT = '>' Difference: OP_GT = '>' | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: Operator; API declaration: OP_GE = '>=' Difference: OP_GE = '>=' | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: Operator; API declaration: OP_IN = 'IN' Difference: OP_IN = 'IN' | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: Operator; API declaration: OP_NOT_IN = 'NOT_IN' Difference: OP_NOT_IN = 'NOT_IN' | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: Operator; API declaration: OP_BETWEEN = 'BETWEEN' Difference: OP_BETWEEN = 'BETWEEN' | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: Operator; API declaration: OP_LIKE = 'LIKE' Difference: OP_LIKE = 'LIKE' | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: Operator; API declaration: OP_NOT_LIKE = 'NOT_LIKE' Difference: OP_NOT_LIKE = 'NOT_LIKE' | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: type InvertedIndexStrategy = Bm25Strategy \| ExactMatchingStrategy \| ProximityStrategy; Difference: type InvertedIndexStrategy = Bm25Strategy \| ExactMatchingStrategy \| ProximityStrategy; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: interface Bm25Strategy Difference: interface Bm25Strategy | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: Bm25Strategy; API declaration: bm25Weight: number; Difference: bm25Weight: number; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: Bm25Strategy; API declaration: columnWeight?: Record<ColumnName, number>; Difference: columnWeight?: Record<ColumnName, number>; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: interface ExactMatchingStrategy Difference: interface ExactMatchingStrategy | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: ExactMatchingStrategy; API declaration: exactMatchingWeight: number; Difference: exactMatchingWeight: number; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: ExactMatchingStrategy; API declaration: columnWeight?: Record<ColumnName, number>; Difference: columnWeight?: Record<ColumnName, number>; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: interface ProximityStrategy Difference: interface ProximityStrategy | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: ProximityStrategy; API declaration: proximityWeight: number; Difference: proximityWeight: number; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: ProximityStrategy; API declaration: columnWeight?: Record<ColumnName, number>; Difference: columnWeight?: Record<ColumnName, number>; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: ProximityStrategy; API declaration: columnSlops?: Record<ColumnName, number>; Difference: columnSlops?: Record<ColumnName, number>; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: interface VectorRecallCondition Difference: interface VectorRecallCondition | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: VectorRecallCondition; API declaration: vectorQuery: VectorQuery; Difference: vectorQuery: VectorQuery; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: VectorRecallCondition; API declaration: fromClause: string; Difference: fromClause: string; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: VectorRecallCondition; API declaration: primaryKey: Array<ColumnName>; Difference: primaryKey: Array<ColumnName>; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: VectorRecallCondition; API declaration: responseColumns: Array<ColumnName>; Difference: responseColumns: Array<ColumnName>; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: VectorRecallCondition; API declaration: recallName?: RecallName; Difference: recallName?: RecallName; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: VectorRecallCondition; API declaration: filters?: Array<FilterInfo>; Difference: filters?: Array<FilterInfo>; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: VectorRecallCondition; API declaration: deepSize?: number; Difference: deepSize?: number; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: interface VectorQuery Difference: interface VectorQuery | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: VectorQuery; API declaration: column: ColumnName; Difference: column: ColumnName; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: VectorQuery; API declaration: value: Float32Array; Difference: value: Float32Array; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: VectorQuery; API declaration: similarityThreshold?: number; Difference: similarityThreshold?: number; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: interface RerankMethod Difference: interface RerankMethod | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: RerankMethod; API declaration: rerankType: RerankType; Difference: rerankType: RerankType; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: RerankMethod; API declaration: parameters?: Record<ChannelType, RerankParameter>; Difference: parameters?: Record<ChannelType, RerankParameter>; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: RerankMethod; API declaration: isSoftmaxNormalized?: boolean; Difference: isSoftmaxNormalized?: boolean; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: enum RerankType Difference: enum RerankType | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: RerankType; API declaration: RRF = 0 Difference: RRF = 0 | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: RerankType; API declaration: FUSION_SCORE = 1 Difference: FUSION_SCORE = 1 | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: type RerankParameter = InvertedIndexRerankParameter \| VectorRerankParameter; Difference: type RerankParameter = InvertedIndexRerankParameter \| VectorRerankParameter; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: interface InvertedIndexRerankParameter Difference: interface InvertedIndexRerankParameter | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: InvertedIndexRerankParameter; API declaration: invertedIndexWeights: Record<RecallName, number>; Difference: invertedIndexWeights: Record<RecallName, number>; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: interface VectorRerankParameter Difference: interface VectorRerankParameter | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: VectorRerankParameter; API declaration: vectorWeights: Record<RecallName, number>; Difference: vectorWeights: Record<RecallName, number>; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: VectorRerankParameter; API declaration: thresholds?: Array<number>; Difference: thresholds?: Array<number>; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: VectorRerankParameter; API declaration: numberInspector?: Record<RecallName, ColumnName>; Difference: numberInspector?: Record<RecallName, ColumnName>; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: interface RdbRecords Difference: interface RdbRecords | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: RdbRecords; API declaration: records: Array<ItemInfo>; Difference: records: Array<ItemInfo>; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: interface ItemInfo Difference: interface ItemInfo | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: ItemInfo; API declaration: primaryKey: string; Difference: primaryKey: string; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: ItemInfo; API declaration: columns: Record<string, relationalStore.ValueType>; Difference: columns: Record<string, relationalStore.ValueType>; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: ItemInfo; API declaration: score: number; Difference: score: number; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: ItemInfo; API declaration: recallScores: Record<ChannelType, Record<string, RecallScore>>; Difference: recallScores: Record<ChannelType, Record<string, RecallScore>>; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: ItemInfo; API declaration: features: Record<string, number>; Difference: features: Record<string, number>; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: ItemInfo; API declaration: similarityLevel: SimilarityLevel; Difference: similarityLevel: SimilarityLevel; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: interface RecallScore Difference: interface RecallScore | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: RecallScore; API declaration: score: number; Difference: score: number; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: RecallScore; API declaration: isReverseQuery: boolean; Difference: isReverseQuery: boolean; | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: retrieval; API declaration: enum SimilarityLevel Difference: enum SimilarityLevel | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: SimilarityLevel; API declaration: NONE = 0 Difference: NONE = 0 | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: SimilarityLevel; API declaration: LOW = 1 Difference: LOW = 1 | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: SimilarityLevel; API declaration: MEDIUM = 2 Difference: MEDIUM = 2 | api/@hms.data.retrieval.d.ts |
| API added | NA | Class Name: SimilarityLevel; API declaration: HIGH = 3 Difference: HIGH = 3 | api/@hms.data.retrieval.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.data.rag.d.ts Difference: DataAugmentationKit | api/@hms.data.rag.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.data.retrieval.d.ts Difference: DataAugmentationKit | api/@hms.data.retrieval.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: kits@kit.DataAugmentationKit.d.ts Difference: DataAugmentationKit | kits/@kit.DataAugmentationKit.d.ts |
