---
title: "How does the third-party library @ohos/axios transfer parameters in queryParams when initiating a POST request?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-network-35
fileName: faqs-network-35
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Network Management > Network"
updated: "2026-05-15 01:46:56"
---
# How does the third-party library @ohos/axios transfer parameters in queryParams when initiating a POST request?

- Method 1: When the axios.post API is used, convert Url.URLParams to a string and append it to the URL.
  ```
  let params: url.URLParams = new url.URLParams()
  params.append('fod' ,'1')
  params.append('bard','2')
  axios.post('https://developer.mozilla.org/?' + params.toString()).then((res: AxiosResponse) => {
    let message = "request result: " + JSON.stringify(res.data);
  }).catch((err:AxiosError) => {
    let message = "request error: " + err.message;
  })
  ```
- Method 2: When the axios API is used, write the request parameters in params of the config object.
  ```
  axios({ url: 'https://developer.mozilla.org/?', method: 'post', params: { fod: '1', bard: '2', } }).then((res: AxiosResponse) => {
    let message = "request result: " + JSON.stringify(res.data);
  }).catch((err:AxiosError) => {
    let message = "request error: " + err.message;
  })
  ```

**Reference**

[URLParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-url#urlparams9)
