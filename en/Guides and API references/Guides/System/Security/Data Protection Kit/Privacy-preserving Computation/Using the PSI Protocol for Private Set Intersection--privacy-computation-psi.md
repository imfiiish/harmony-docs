---
title: "Using the PSI Protocol for Private Set Intersection"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/privacy-computation-psi
fileName: privacy-computation-psi
lang: en
section: "Guides and API references > Guides > System > Security > Data Protection Kit > Privacy-preserving Computation"
updated: "2026-12-02 11:53:04"
---
# Using the PSI Protocol for Private Set Intersection

#### When to Use

The PSI protocol (Private Set Intersection) is used to determine whether a target element exists in the other party's dataset without revealing the elements or the content of the dataset. It applies to scenarios where two parties cannot exchange plaintext sets, such as contact matching and friend recommendation.

Performing private set intersection through the PSI protocol involves three steps: generating a privacy target [genPrivacyTarget](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-privacycomputation#privacycomputationgenprivacytarget), performing a privacy search [privacySearch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-privacycomputation#privacycomputationprivacysearch), and obtaining the search result [getSearchResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-privacycomputation#privacycomputationgetsearchresult). The PSI protocol returns only whether there is a match, without any additional value. To retrieve the additional value of a matched item, use the [PIR protocol](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/privacy-computation-pir).

#### How to Develop

1. Import the modules required by the APIs.
  ```
  import { privacyComputation } from '@kit.DataProtectionKit';
  ```
2. The initiator generates the privacy target.
  Construct [TargetElement](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-privacycomputation#targetelement) (the original data of the target element and the hash algorithm) and [PrivacyProtocol](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-privacycomputation#privacyprotocol) (set the protocol type to PSI_PROTOCOL), and call [genPrivacyTarget](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-privacycomputation#privacycomputationgenprivacytarget) to generate the privacy target.
  ```
  const targetElement: privacyComputation.TargetElement = {
    elemData: new Uint8Array([0x01, 0x02, 0x03]),
    hashAlg: privacyComputation.HashAlg.SHA256
  };
  const privacyProtocol: privacyComputation.PrivacyProtocol = {
    dataSetSize: privacyComputation.DataSetSize.SIZE_512,
    protocolType: privacyComputation.ProtocolType.PSI_PROTOCOL
  };
  const privacyTarget: Uint8Array = await privacyComputation.genPrivacyTarget(targetElement, privacyProtocol);
  ```
3. The responder performs the privacy search.
  Construct an array of [Element](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-privacycomputation#element) (dataset elements, including keys and hash algorithms), and call [privacySearch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-privacycomputation#privacycomputationprivacysearch) together with the privacy target and protocol configuration to perform the privacy search.
  ```
  const elements: privacyComputation.Element[] = [
    { elemKey: new Uint8Array([0x01, 0x02, 0x03]), hashAlg: privacyComputation.HashAlg.SHA256 },
    { elemKey: new Uint8Array([0x07, 0x08, 0x09]), hashAlg: privacyComputation.HashAlg.SHA256 }
  ];
  const searchResult: privacyComputation.PrivacySearchResult =
    await privacyComputation.privacySearch(privacyTarget, elements, privacyProtocol);
  ```
4. The initiator obtains the final result.
  Pass the result returned by [privacySearch](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-privacycomputation#privacycomputationprivacysearch) to [getSearchResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-privacycomputation#privacycomputationgetsearchresult), and decrypt it to obtain [SearchResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-privacycomputation#searchresult). matchedResult indicates whether the target element exists in the dataset.
  ```
  const result: privacyComputation.SearchResult =
    await privacyComputation.getSearchResult(searchResult, privacyProtocol);
  console.info('matched: ' + result.matchedResult);
  ```

- privacyProtocol must remain consistent across the three APIs.
- If an exception occurs during the call, use try/catch to catch BusinessError. For details about the error codes, see Key Asset Store Service Error Codes.
