---
title: "@hms.fast.mathPrediction (Mathematical Prediction)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast-math-prediction
fileName: fast-kit-fast-math-prediction
lang: en
section: "Guides and API references > API references > System > Basic Functions > FAST Kit > ArkTS API"
updated: "2026-12-02 12:00:53"
---
# @hms.fast.mathPrediction (Mathematical Prediction)

This module provides the capability to model and predict sequential data based on historical sampling data. It is ideal for real-time prediction scenarios such as gesture tracking, animation curve prediction, and motion trajectory estimation.

**Since**: 26.0.0

#### Modules to Import

```
import { mathPrediction } from '@kit.FASTKit';
```

#### predictIndex

predictIndex(samples: IndexSample[]): number

Predicts the next frame index based on historical sampling data.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.FAST.Core

**Since**: 26.0.0

**Parameters:**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| samples | [IndexSample](#indexsample)[] | Yes | Array of sampling points of the most recent frame, sorted by timestamp in ascending order. This parameter is used to provide historical data for trend analysis and forecasting. For example, in gesture tracking, it represents position changes of the user's hand across consecutive time points; in animation curve prediction, it represents keyframe index sequences. The array must contain at least two data points. Otherwise, error code 1023100001 will be reported. |

**Returns:**

| Type | Description |
| --- | --- |
| number | Predicted index value for the next frame (rounded to the nearest integer), representing the expected next index position inferred from historical sample data. It can be used for subsequent data processing or animation rendering. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-errorcode).

| Error Code | Error Message |
| --- | --- |
| 1023100001 | Array length invalid. |

**Example:**

```
import { mathPrediction } from '@kit.FASTKit';
import { BusinessError } from '@kit.BasicServicesKit';

// Define an array of historical sampling points, which must contain at least two data points for prediction.
let samples: mathPrediction.IndexSample[] = [
  // First sampling point: The index is 0 and the timestamp is 0.
  { index: 0, timestamp: 0 },
  // Second sampling point: The index is 10 and the timestamp is 100.
  { index: 10, timestamp: 100 },
  // Third sampling point: The index is 20 and the timestamp is 200.
  { index: 20, timestamp: 200 }
];

try {
  // Call the predictIndex method to perform index prediction.
  let predicted = mathPrediction.predictIndex(samples);
  // Output the prediction result.
  console.info(`predicted index: ${predicted}`);
} catch (err) {
  // Obtain the error code and error information.
  let code = (err as BusinessError).code;
  let message = (err as BusinessError).message;
  // Log the prediction failure.
  console.error(`predictIndex failed, code: ${code}, message: ${message}`);
}
```

#### IndexSample

Index sampling point that describes the index status at a specific timestamp.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.FAST.Core

**Since**: 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| index | number | No | No | ID of the sampling point (for example, frame index). The value can be any integer. |
| timestamp | number | No | No | Timestamp of the sampling point, in milliseconds. The value can be any integer. |
