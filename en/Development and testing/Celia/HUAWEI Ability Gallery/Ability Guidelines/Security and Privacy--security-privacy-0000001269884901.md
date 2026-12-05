---
title: "Security and Privacy"
source: https://developer.huawei.com/consumer/en/doc/doccenter-celia/security-privacy-0000001269884901
fileName: security-privacy-0000001269884901
lang: en
section: "Development and testing > Celia > HUAWEI Ability Gallery > Ability Guidelines"
updated: "2023-10-13 00:35:57"
---
# Security and Privacy

#### **1. Security**

Please take note of and strictly comply with the following requirements for ability security:

1. Interface protocol and header fields
  Interface protocol: HTTPS
  HTTPS certificate: Use a certificate issued by a valid CA. A self-signed certificate is not permitted.
  Data format: Both the request and response are in JSON format.
  Request method: POST
  Packet compression: Responses must be compressed in GZ format to reduce bandwidth consumption.
  Persistent connection: HTTP keep-alive is supported to avoid repeated TLS connection establishment. The Huawei ability server uses persistent connections to call APIs.
  Here's an example of a request header:
  POST / HTTP/1.1
  Content-Type : application/json;charset=UTF-8
  Host : your.host.of.api
  Accept : application/json
  Accept-Charset : utf-8
  Content-Length : 1024
2. Identity authentication
  APIs support identity authentication based on the Access Key ID/Secret Access Key (AK/SK) and OAuth identity authentication.
  Parameters related to AK/SK-based authentication
  | Parameters | Type | Mandatory | Description |
  | --- | --- | --- | --- |
  | accessKey | String(64) | Yes | Access key that you enter in HUAWEI Ability Gallery. |
  | sign | String(256) | Yes | Parameter signature: Base64(HMAC-SHA256(secretKey, ts)). In the signature, SecretKey indicates the secret access key that you enter in HUAWEI Ability Gallery. |
  | ts | String(16) | Yes | Timestamp, which is used for encryption and cache penetration. The value is the number of milliseconds between the current computer time and 00:00:00 on January 1, 1970 (GMT). For example, the timestamp of 08:00:00.000 on January 1, 2018 is 1514764800000. |
  1) To prevent replay attacks, the server must verify that the absolute value of the difference between the timestamp specified by **ts** in the request and the current time is within a specified range, such as 15 minutes.
  2) Here's an example of calculating the signature. The server can perform identity authentication by calculating the signature based on the value of**ts**, and checking whether the calculation result is the same as the signature in the request.
  String secret = "*Key*";
  String ts = String.valueOf(System.currentTimeMillis());
  Mac mac = Mac.getInstance("HmacSHA256");
  SecretKey secretKey = new SecretKeySpec(secret.getBytes(SystemCharsets.UTF_8), "HmacSHA256");
  mac.init(secretKey);
  byte[] byteHMAC = mac.doFinal(ts.getBytes(SystemCharsets.UTF_8));
  byte[] sign = Base64.getEncoder().encode(byteHMAC);
  For example:
  If the value of secret is 2e3b71f5def64d95a727314f028bf5aa and that of ts is 1547630863716, the signature shall be 6lFqepUu79KSxVCsrXyB/aLVFIdutsTLLx1cZjxDE4I=.
  ² Parameters related to OAuth identity authentication
  For details about OAuth2.0 protocol specifications, please visit the OAuth2.0 official website https://oauth.net/2/. Currently, the Implicit Grant mode is used.
3. API response
  - The total response size of APIs does not exceed 1 MB.
  - The speech response does not exceed 8 KB.
  - Resource links (such as image and audio links) in APIs use the HTTPS protocol.

#### **2. Privacy**

Exercise caution when processing personal data, and comply with the laws and regulations of the countries or regions where the ability is to be released. In addition, please take note of and strictly comply with the following requirements:

1. The ability does not collect, transfer, or use users' private data (such as location and contacts list) without users' authorization, or in violation of existing laws and regulations.
2. If the ability transfers user's personal information, the users are informed of how and where the information is being used.
3. The ability takes encryption measures to ensure data confidentiality and integrity when collecting, storing, and transferring user identity, authentication, and other personal data.
4. After the ability achieves the purpose specified in the personal data collection statement, it deletes the personal data.
5. The ability for processing financial, payment, or identity information does not disclose any user personal data.
6. The ability does not apply for or use any sensitive privacy permission or data that is irrelevant to its functions.
