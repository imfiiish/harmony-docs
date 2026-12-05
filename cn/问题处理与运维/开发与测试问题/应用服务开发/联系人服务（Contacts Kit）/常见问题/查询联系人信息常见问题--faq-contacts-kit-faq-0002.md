---
title: "查询联系人信息常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faq-contacts-kit-faq-0002
fileName: faq-contacts-kit-faq-0002
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 联系人服务（Contacts Kit） > 常见问题"
updated: "2026-11-25 08:18:36"
---
# 查询联系人信息常见问题

**Q：查询联系人信息时，存在events有值而significantDates没有值的场景，应用应如何处理？**

**A：**Contact对象中events的类型labelId与通讯录实际存储/显示语义相反。通讯录存储为1=生日、3=周年纪念日，而Contact对象的Event常量为EVENT_ANNIVERSARY(1)=周年纪念日、EVENT_BIRTHDAY(3)=生日，导致与通讯录的显示相反。为了避免新的数据significantDates被历史错乱的数据污染，联系人存储端未将历史数据events同步到significantDates，查询联系人信息时，存在events有值而significantDates没有值的场景，建议处理措施如下：

1. significantDates有值时，直接使用significantDates的值，无需进行转换。
2. significantDates没有值时，先读取events数据，转换为significantDates（转换规则如下表，注意：若应用之前已识别到通讯录显示和资料定义相反的问题，并反着调用，则联系人存储的数据是正确的，否则联系人存储的数据是相反的），再进行更新或插入。

events和significantDates的类型转换规则如下：

| events数据中的类型（labelId） | 通讯录实际显示（真实类型） | 转换后significantDates类型（dateType） |
| --- | --- | --- |
| EVENT_ANNIVERSARY = 1（周年纪念日） | 生日 | DATE_TYPE_BIRTHDAY = 1 |
| EVENT_BIRTHDAY = 3（生日） | 周年纪念日 | DATE_TYPE_ANNIVERSARY = 3 |
| EVENT_OTHER = 2（其他） | 农历生日 | DATE_TYPE_LUNAR_BIRTHDAY = 2 |
| CUSTOM_LABEL = 0（自定义） | 其他 | DATE_TYPE_OTHER = 0 |

示例代码

```
/**
 * 应用之前未识别到通讯录显示和资料定义相反的问题，按照kit资料定义添加联系人，通讯录实际显示和资料相反的场景。
 * 将历史events数据（生日/周年纪念日与通讯录显示相反）转换为significantDates数据。
 * events中类型为"周年纪念日"（EVENT_ANNIVERSARY）的数据，通讯录显示为生日。
 * events中类型为"生日"（EVENT_BIRTHDAY）的数据，通讯录显示为周年纪念日。
 */
private convertEventsToSignificantDates(events: Array<contact.Event>): Array<contact.SignificantDate> {
  let significantDates: Array<contact.SignificantDate> = [];
  events.forEach((event: contact.Event) => {
    if (event.labelId === contact.Event.EVENT_ANNIVERSARY) {
      significantDates.push({
        dateValue: event.eventDate,
        dateType: contact.SignificantDateType.DATE_TYPE_ANNIVERSARY
      });
    } else if (event.labelId === contact.Event.EVENT_BIRTHDAY) {
      significantDates.push({
        dateValue: event.eventDate,
        dateType: contact.SignificantDateType.DATE_TYPE_BIRTHDAY
      });
    }
  });
  return significantDates;
}

/**
 * 应用之前已识别到通讯录显示和资料定义相反的问题，生日和周年纪念日按照kit资料反着调用添加联系人，通讯录实际显示和资料匹配的场景。
 * 将历史events数据（通讯录显示正确）转换为significantDates数据。
 */
private convertEventsToSignificantDates(events: Array<contact.Event>): Array<contact.SignificantDate> {
  let significantDates: Array<contact.SignificantDate> = [];
  events.forEach((event: contact.Event) => {
    if (event.labelId === contact.Event.EVENT_ANNIVERSARY) {
      significantDates.push({
        dateValue: event.eventDate,
        dateType: contact.SignificantDateType.DATE_TYPE_BIRTHDAY
      });
    } else if (event.labelId === contact.Event.EVENT_BIRTHDAY) {
      significantDates.push({
        dateValue: event.eventDate,
        dateType: contact.SignificantDateType.DATE_TYPE_ANNIVERSARY
      });
    }
  });
  return significantDates;
}
```
