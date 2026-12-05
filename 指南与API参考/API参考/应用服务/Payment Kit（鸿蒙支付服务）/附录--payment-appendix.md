---
title: "附录"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/payment-appendix
fileName: payment-appendix
lang: cn
section: "指南与API参考 > API参考 > 应用服务 > Payment Kit（鸿蒙支付服务）"
updated: "2026-11-30 07:16:35"
---
# 附录

#### 获取对应的UTC过期时间示例

```
/**
* 获取UTC格式的过期时间
* @param expectedExpiredTime 交易过期时间，请换算为分钟
* @return UTC时间
*/
private static String getTradeExpireTime(int expectedExpiredTime) {
     SimpleDateFormat formater = new SimpleDateFormat("yyyy-MM-dd'T'HH:mm:ss.SSSZ");
     formater.setTimeZone(TimeZone.getTimeZone("UTC"));
     Calendar calendar = Calendar.getInstance();
     calendar.set(Calendar.MINUTE, calendar.get(Calendar.MINUTE) + expectedExpiredTime);
     return formater.format(calendar.getTime());
 }
```
