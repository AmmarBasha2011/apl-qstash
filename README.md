Last updated: 2026-12-05

# مكتبة qstash للغة APL

مكتبة qstash للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `qstash`.

## التثبيت

```
عمار مكتبة تحميل qstash
```

أو من داخل مشروعك:

```apl
استورد qstash
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `qstash`، فلازم تكون متسطبة:

```
pip install qstash
```

## الكلمات اللي بتضيفها

**180 عنصراً عربياً** (الدوال: 178، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `قستاش_اسينسيو_دلق_اسينك_دلق_ابي` | `qstash.asyncio.dlq.AsyncDlqApi` | دالة |
| `قستاش_اسينسيو_دلق_اسينك_دلق_ابي_احذف` | `qstash.asyncio.dlq.AsyncDlqApi.delete` | دالة |
| `قستاش_اسينسيو_دلق_اسينك_دلق_ابي_احذف_كثير` | `qstash.asyncio.dlq.AsyncDlqApi.delete_many` | دالة |
| `قستاش_اسينسيو_دلق_اسينك_دلق_ابي_جلب` | `qstash.asyncio.dlq.AsyncDlqApi.get` | دالة |
| `قستاش_اسينسيو_دلق_اسينك_دلق_ابي_قائمة` | `qstash.asyncio.dlq.AsyncDlqApi.list` | دالة |
| `قستاش_اسينسيو_ستشيدول_اسينك_ستشيدول_ابي` | `qstash.asyncio.schedule.AsyncScheduleApi` | دالة |
| `قستاش_اسينسيو_ستشيدول_اسينك_ستشيدول_ابي_إنشاء` | `qstash.asyncio.schedule.AsyncScheduleApi.create` | دالة |
| `قستاش_اسينسيو_ستشيدول_اسينك_ستشيدول_ابي_إنشاء_جسون` | `qstash.asyncio.schedule.AsyncScheduleApi.create_json` | دالة |
| `قستاش_اسينسيو_ستشيدول_اسينك_ستشيدول_ابي_احذف` | `qstash.asyncio.schedule.AsyncScheduleApi.delete` | دالة |
| `قستاش_اسينسيو_ستشيدول_اسينك_ستشيدول_ابي_باوس` | `qstash.asyncio.schedule.AsyncScheduleApi.pause` | دالة |
| `قستاش_اسينسيو_ستشيدول_اسينك_ستشيدول_ابي_جلب` | `qstash.asyncio.schedule.AsyncScheduleApi.get` | دالة |
| `قستاش_اسينسيو_ستشيدول_اسينك_ستشيدول_ابي_ريسوم` | `qstash.asyncio.schedule.AsyncScheduleApi.resume` | دالة |
| `قستاش_اسينسيو_ستشيدول_اسينك_ستشيدول_ابي_قائمة` | `qstash.asyncio.schedule.AsyncScheduleApi.list` | دالة |
| `قستاش_اسينسيو_سجل_اسينك_سجل_ابي` | `qstash.asyncio.log.AsyncLogApi` | دالة |
| `قستاش_اسينسيو_سجل_اسينك_سجل_ابي_قائمة` | `qstash.asyncio.log.AsyncLogApi.list` | دالة |
| `قستاش_اسينسيو_سيجنينج_مفتاح_اسينك_سيجنينج_مفتاح_ابي` | `qstash.asyncio.signing_key.AsyncSigningKeyApi` | دالة |
| `قستاش_اسينسيو_سيجنينج_مفتاح_اسينك_سيجنينج_مفتاح_ابي_جلب` | `qstash.asyncio.signing_key.AsyncSigningKeyApi.get` | دالة |
| `قستاش_اسينسيو_سيجنينج_مفتاح_اسينك_سيجنينج_مفتاح_ابي_دوّر` | `qstash.asyncio.signing_key.AsyncSigningKeyApi.rotate` | دالة |
| `قستاش_اسينسيو_فلو_كونترول_اسينك_فلو_كونترول_ابي` | `qstash.asyncio.flow_control.AsyncFlowControlApi` | دالة |
| `قستاش_اسينسيو_فلو_كونترول_اسينك_فلو_كونترول_ابي_باوس` | `qstash.asyncio.flow_control.AsyncFlowControlApi.pause` | دالة |
| `قستاش_اسينسيو_فلو_كونترول_اسينك_فلو_كونترول_ابي_بين` | `qstash.asyncio.flow_control.AsyncFlowControlApi.pin` | دالة |
| `قستاش_اسينسيو_فلو_كونترول_اسينك_فلو_كونترول_ابي_جلب` | `qstash.asyncio.flow_control.AsyncFlowControlApi.get` | دالة |
| `قستاش_اسينسيو_فلو_كونترول_اسينك_فلو_كونترول_ابي_جلب_جلوبال_باراليليسم` | `qstash.asyncio.flow_control.AsyncFlowControlApi.get_global_parallelism` | دالة |
| `قستاش_اسينسيو_فلو_كونترول_اسينك_فلو_كونترول_ابي_ريسوم` | `qstash.asyncio.flow_control.AsyncFlowControlApi.resume` | دالة |
| `قستاش_اسينسيو_فلو_كونترول_اسينك_فلو_كونترول_ابي_ريسيت_معدل` | `qstash.asyncio.flow_control.AsyncFlowControlApi.reset_rate` | دالة |
| `قستاش_اسينسيو_فلو_كونترول_اسينك_فلو_كونترول_ابي_ونبين` | `qstash.asyncio.flow_control.AsyncFlowControlApi.unpin` | دالة |
| `قستاش_اسينسيو_كلينت_اسينك_Q_ستاش` | `qstash.asyncio.client.AsyncQStash` | دالة |
| `قستاش_اسينسيو_كويوي_اسينك_كويوي_ابي` | `qstash.asyncio.queue.AsyncQueueApi` | دالة |
| `قستاش_اسينسيو_كويوي_اسينك_كويوي_ابي_احذف` | `qstash.asyncio.queue.AsyncQueueApi.delete` | دالة |
| `قستاش_اسينسيو_كويوي_اسينك_كويوي_ابي_باوس` | `qstash.asyncio.queue.AsyncQueueApi.pause` | دالة |
| `قستاش_اسينسيو_كويوي_اسينك_كويوي_ابي_جلب` | `qstash.asyncio.queue.AsyncQueueApi.get` | دالة |
| `قستاش_اسينسيو_كويوي_اسينك_كويوي_ابي_ريسوم` | `qstash.asyncio.queue.AsyncQueueApi.resume` | دالة |
| `قستاش_اسينسيو_كويوي_اسينك_كويوي_ابي_قائمة` | `qstash.asyncio.queue.AsyncQueueApi.list` | دالة |
| `قستاش_اسينسيو_كويوي_اسينك_كويوي_ابي_وبسيرت` | `qstash.asyncio.queue.AsyncQueueApi.upsert` | دالة |
| `قستاش_اسينسيو_ميساج_اسينك_ميساج_ابي` | `qstash.asyncio.message.AsyncMessageApi` | دالة |
| `قستاش_اسينسيو_ميساج_اسينك_ميساج_ابي_باتش` | `qstash.asyncio.message.AsyncMessageApi.batch` | دالة |
| `قستاش_اسينسيو_ميساج_اسينك_ميساج_ابي_باتش_جسون` | `qstash.asyncio.message.AsyncMessageApi.batch_json` | دالة |
| `قستاش_اسينسيو_ميساج_اسينك_ميساج_ابي_بوبليش` | `qstash.asyncio.message.AsyncMessageApi.publish` | دالة |
| `قستاش_اسينسيو_ميساج_اسينك_ميساج_ابي_بوبليش_جسون` | `qstash.asyncio.message.AsyncMessageApi.publish_json` | دالة |
| `قستاش_اسينسيو_ميساج_اسينك_ميساج_ابي_جلب` | `qstash.asyncio.message.AsyncMessageApi.get` | دالة |
| `قستاش_اسينسيو_ميساج_اسينك_ميساج_ابي_كانسيل` | `qstash.asyncio.message.AsyncMessageApi.cancel` | دالة |
| `قستاش_اسينسيو_ميساج_اسينك_ميساج_ابي_كانسيل_كثير` | `qstash.asyncio.message.AsyncMessageApi.cancel_many` | دالة |
| `قستاش_اسينسيو_ميساج_اسينك_ميساج_ابي_كانسيل_كل` | `qstash.asyncio.message.AsyncMessageApi.cancel_all` | دالة |
| `قستاش_اسينسيو_ميساج_اسينك_ميساج_ابي_ينكويوي` | `qstash.asyncio.message.AsyncMessageApi.enqueue` | دالة |
| `قستاش_اسينسيو_ميساج_اسينك_ميساج_ابي_ينكويوي_جسون` | `qstash.asyncio.message.AsyncMessageApi.enqueue_json` | دالة |
| `قستاش_اسينسيو_هتب_اسينك_هتب_كلينت` | `qstash.asyncio.http.AsyncHttpClient` | دالة |
| `قستاش_اسينسيو_هتب_اسينك_هتب_كلينت_تدفق` | `qstash.asyncio.http.AsyncHttpClient.stream` | دالة |
| `قستاش_اسينسيو_هتب_اسينك_هتب_كلينت_ريكويست` | `qstash.asyncio.http.AsyncHttpClient.request` | دالة |
| `قستاش_اسينسيو_ورل_جمّع_اسينك_ورل_جمّع_ابي` | `qstash.asyncio.url_group.AsyncUrlGroupApi` | دالة |
| `قستاش_اسينسيو_ورل_جمّع_اسينك_ورل_جمّع_ابي_احذف` | `qstash.asyncio.url_group.AsyncUrlGroupApi.delete` | دالة |
| `قستاش_اسينسيو_ورل_جمّع_اسينك_ورل_جمّع_ابي_احذف_يندبوينتس` | `qstash.asyncio.url_group.AsyncUrlGroupApi.remove_endpoints` | دالة |
| `قستاش_اسينسيو_ورل_جمّع_اسينك_ورل_جمّع_ابي_جلب` | `qstash.asyncio.url_group.AsyncUrlGroupApi.get` | دالة |
| `قستاش_اسينسيو_ورل_جمّع_اسينك_ورل_جمّع_ابي_قائمة` | `qstash.asyncio.url_group.AsyncUrlGroupApi.list` | دالة |
| `قستاش_اسينسيو_ورل_جمّع_اسينك_ورل_جمّع_ابي_وبسيرت_يندبوينتس` | `qstash.asyncio.url_group.AsyncUrlGroupApi.upsert_endpoints` | دالة |
| `قستاش_تشات_كوستوم` | `qstash.chat.custom` | دالة |
| `قستاش_تشات_لم_بروفيدير` | `qstash.chat.LlmProvider` | دالة |
| `قستاش_تشات_وبيني` | `qstash.chat.openai` | دالة |
| `قستاش_دلق_بارس_دلق_ميساج_ريسبونس` | `qstash.dlq.parse_dlq_message_response` | دالة |
| `قستاش_دلق_بريبار_قائمة_دلق_ميساجيس_بارامس` | `qstash.dlq.prepare_list_dlq_messages_params` | دالة |
| `قستاش_دلق_دلق_ابي` | `qstash.dlq.DlqApi` | دالة |
| `قستاش_دلق_دلق_ابي_احذف` | `qstash.dlq.DlqApi.delete` | دالة |
| `قستاش_دلق_دلق_ابي_احذف_كثير` | `qstash.dlq.DlqApi.delete_many` | دالة |
| `قستاش_دلق_دلق_ابي_جلب` | `qstash.dlq.DlqApi.get` | دالة |
| `قستاش_دلق_دلق_ابي_قائمة` | `qstash.dlq.DlqApi.list` | دالة |
| `قستاش_دلق_دلق_صفّي` | `qstash.dlq.DlqFilter` | دالة |
| `قستاش_دلق_دلق_ميساج` | `qstash.dlq.DlqMessage` | دالة |
| `قستاش_دلق_قائمة_دلق_ميساجيس_ريسبونس` | `qstash.dlq.ListDlqMessagesResponse` | دالة |
| `قستاش_ريسيفير_ريسيفير` | `qstash.receiver.Receiver` | دالة |
| `قستاش_ريسيفير_ريسيفير_فيريفي` | `qstash.receiver.Receiver.verify` | دالة |
| `قستاش_ريسيفير_فيريفي_ويث_مفتاح` | `qstash.receiver.verify_with_key` | دالة |
| `قستاش_ستشيدول_بارس_ستشيدول_ريسبونس` | `qstash.schedule.parse_schedule_response` | دالة |
| `قستاش_ستشيدول_بريبار_ستشيدول_هيديرس` | `qstash.schedule.prepare_schedule_headers` | دالة |
| `قستاش_ستشيدول_ستشيدول` | `qstash.schedule.Schedule` | دالة |
| `قستاش_ستشيدول_ستشيدول_ابي` | `qstash.schedule.ScheduleApi` | دالة |
| `قستاش_ستشيدول_ستشيدول_ابي_إنشاء` | `qstash.schedule.ScheduleApi.create` | دالة |
| `قستاش_ستشيدول_ستشيدول_ابي_إنشاء_جسون` | `qstash.schedule.ScheduleApi.create_json` | دالة |
| `قستاش_ستشيدول_ستشيدول_ابي_احذف` | `qstash.schedule.ScheduleApi.delete` | دالة |
| `قستاش_ستشيدول_ستشيدول_ابي_باوس` | `qstash.schedule.ScheduleApi.pause` | دالة |
| `قستاش_ستشيدول_ستشيدول_ابي_جلب` | `qstash.schedule.ScheduleApi.get` | دالة |
| `قستاش_ستشيدول_ستشيدول_ابي_ريسوم` | `qstash.schedule.ScheduleApi.resume` | دالة |
| `قستاش_ستشيدول_ستشيدول_ابي_قائمة` | `qstash.schedule.ScheduleApi.list` | دالة |
| `قستاش_ستشيدول_ستشيدول_حالة` | `qstash.schedule.ScheduleState` | دالة |
| `قستاش_سجل_بارس_لوجس_ريسبونس` | `qstash.log.parse_logs_response` | دالة |
| `قستاش_سجل_بريبار_قائمة_لوجس_ريكويست_بارامس` | `qstash.log.prepare_list_logs_request_params` | دالة |
| `قستاش_سجل_سجل` | `qstash.log.Log` | دالة |
| `قستاش_سجل_سجل_ابي` | `qstash.log.LogApi` | دالة |
| `قستاش_سجل_سجل_ابي_قائمة` | `qstash.log.LogApi.list` | دالة |
| `قستاش_سجل_سجل_حالة` | `qstash.log.LogState` | دالة |
| `قستاش_سجل_سجل_صفّي` | `qstash.log.LogFilter` | دالة |
| `قستاش_سجل_قائمة_لوجس_ريسبونس` | `qstash.log.ListLogsResponse` | دالة |
| `قستاش_سيجنينج_مفتاح_بارس_سيجنينج_مفتاح_ريسبونس` | `qstash.signing_key.parse_signing_key_response` | دالة |
| `قستاش_سيجنينج_مفتاح_سيجنينج_مفتاح` | `qstash.signing_key.SigningKey` | دالة |
| `قستاش_سيجنينج_مفتاح_سيجنينج_مفتاح_ابي` | `qstash.signing_key.SigningKeyApi` | دالة |
| `قستاش_سيجنينج_مفتاح_سيجنينج_مفتاح_ابي_جلب` | `qstash.signing_key.SigningKeyApi.get` | دالة |
| `قستاش_سيجنينج_مفتاح_سيجنينج_مفتاح_ابي_دوّر` | `qstash.signing_key.SigningKeyApi.rotate` | دالة |
| `قستاش_فلو_كونترول_ابي_بارس_فلو_كونترول_معلومات` | `qstash.flow_control_api.parse_flow_control_info` | دالة |
| `قستاش_فلو_كونترول_ابي_بين_فلو_كونترول_خيارات` | `qstash.flow_control_api.PinFlowControlOptions` | دالة |
| `قستاش_فلو_كونترول_ابي_جلوبال_باراليليسم_معلومات` | `qstash.flow_control_api.GlobalParallelismInfo` | دالة |
| `قستاش_فلو_كونترول_ابي_فلو_كونترول_ابي` | `qstash.flow_control_api.FlowControlApi` | دالة |
| `قستاش_فلو_كونترول_ابي_فلو_كونترول_ابي_باوس` | `qstash.flow_control_api.FlowControlApi.pause` | دالة |
| `قستاش_فلو_كونترول_ابي_فلو_كونترول_ابي_بين` | `qstash.flow_control_api.FlowControlApi.pin` | دالة |
| `قستاش_فلو_كونترول_ابي_فلو_كونترول_ابي_جلب` | `qstash.flow_control_api.FlowControlApi.get` | دالة |
| `قستاش_فلو_كونترول_ابي_فلو_كونترول_ابي_جلب_جلوبال_باراليليسم` | `qstash.flow_control_api.FlowControlApi.get_global_parallelism` | دالة |
| `قستاش_فلو_كونترول_ابي_فلو_كونترول_ابي_ريسوم` | `qstash.flow_control_api.FlowControlApi.resume` | دالة |
| `قستاش_فلو_كونترول_ابي_فلو_كونترول_ابي_ريسيت_معدل` | `qstash.flow_control_api.FlowControlApi.reset_rate` | دالة |
| `قستاش_فلو_كونترول_ابي_فلو_كونترول_ابي_ونبين` | `qstash.flow_control_api.FlowControlApi.unpin` | دالة |
| `قستاش_فلو_كونترول_ابي_فلو_كونترول_معلومات` | `qstash.flow_control_api.FlowControlInfo` | دالة |
| `قستاش_فلو_كونترول_ابي_ونبين_فلو_كونترول_خيارات` | `qstash.flow_control_api.UnpinFlowControlOptions` | دالة |
| `قستاش_كلينت_Q_ستاش` | `qstash.client.QStash` | دالة |
| `قستاش_كويوي_بارس_كويوي_ريسبونس` | `qstash.queue.parse_queue_response` | دالة |
| `قستاش_كويوي_بريبار_وبسيرت_بودي` | `qstash.queue.prepare_upsert_body` | دالة |
| `قستاش_كويوي_كويوي` | `qstash.queue.Queue` | دالة |
| `قستاش_كويوي_كويوي_ابي` | `qstash.queue.QueueApi` | دالة |
| `قستاش_كويوي_كويوي_ابي_احذف` | `qstash.queue.QueueApi.delete` | دالة |
| `قستاش_كويوي_كويوي_ابي_باوس` | `qstash.queue.QueueApi.pause` | دالة |
| `قستاش_كويوي_كويوي_ابي_جلب` | `qstash.queue.QueueApi.get` | دالة |
| `قستاش_كويوي_كويوي_ابي_ريسوم` | `qstash.queue.QueueApi.resume` | دالة |
| `قستاش_كويوي_كويوي_ابي_قائمة` | `qstash.queue.QueueApi.list` | دالة |
| `قستاش_كويوي_كويوي_ابي_وبسيرت` | `qstash.queue.QueueApi.upsert` | دالة |
| `قستاش_ميساج_باتش_جسون_ريكويست` | `qstash.message.BatchJsonRequest` | دالة |
| `قستاش_ميساج_باتش_ريسبونس` | `qstash.message.BatchResponse` | دالة |
| `قستاش_ميساج_باتش_ريكويست` | `qstash.message.BatchRequest` | دالة |
| `قستاش_ميساج_باتش_ورل_جمّع_ريسبونس` | `qstash.message.BatchUrlGroupResponse` | دالة |
| `قستاش_ميساج_بارس_باتش_ريسبونس` | `qstash.message.parse_batch_response` | دالة |
| `قستاش_ميساج_بارس_بوبليش_ريسبونس` | `qstash.message.parse_publish_response` | دالة |
| `قستاش_ميساج_بارس_فلو_كونترول` | `qstash.message.parse_flow_control` | دالة |
| `قستاش_ميساج_بارس_ميساج_ريسبونس` | `qstash.message.parse_message_response` | دالة |
| `قستاش_ميساج_بارس_ينكويوي_ريسبونس` | `qstash.message.parse_enqueue_response` | دالة |
| `قستاش_ميساج_بريبار_باتش_ميساج_بودي` | `qstash.message.prepare_batch_message_body` | دالة |
| `قستاش_ميساج_بريبار_هيديرس` | `qstash.message.prepare_headers` | دالة |
| `قستاش_ميساج_بوبليش_ريسبونس` | `qstash.message.PublishResponse` | دالة |
| `قستاش_ميساج_بوبليش_ورل_جمّع_ريسبونس` | `qstash.message.PublishUrlGroupResponse` | دالة |
| `قستاش_ميساج_جلب_ديستيناتيون` | `qstash.message.get_destination` | دالة |
| `قستاش_ميساج_ريداكت` | `qstash.message.Redact` | دالة |
| `قستاش_ميساج_فلو_كونترول` | `qstash.message.FlowControl` | دالة |
| `قستاش_ميساج_فلو_كونترول_بروبيرتيس` | `qstash.message.FlowControlProperties` | دالة |
| `قستاش_ميساج_كونفيرت_إلى_باتش_ميساجيس` | `qstash.message.convert_to_batch_messages` | دالة |
| `قستاش_ميساج_لم_ابي` | `qstash.message.LlmApi` | دالة |
| `قستاش_ميساج_ميساج` | `qstash.message.Message` | دالة |
| `قستاش_ميساج_ميساج_ابي` | `qstash.message.MessageApi` | دالة |
| `قستاش_ميساج_ميساج_ابي_باتش` | `qstash.message.MessageApi.batch` | دالة |
| `قستاش_ميساج_ميساج_ابي_باتش_جسون` | `qstash.message.MessageApi.batch_json` | دالة |
| `قستاش_ميساج_ميساج_ابي_بوبليش` | `qstash.message.MessageApi.publish` | دالة |
| `قستاش_ميساج_ميساج_ابي_بوبليش_جسون` | `qstash.message.MessageApi.publish_json` | دالة |
| `قستاش_ميساج_ميساج_ابي_جلب` | `qstash.message.MessageApi.get` | دالة |
| `قستاش_ميساج_ميساج_ابي_كانسيل` | `qstash.message.MessageApi.cancel` | دالة |
| `قستاش_ميساج_ميساج_ابي_كانسيل_كثير` | `qstash.message.MessageApi.cancel_many` | دالة |
| `قستاش_ميساج_ميساج_ابي_كانسيل_كل` | `qstash.message.MessageApi.cancel_all` | دالة |
| `قستاش_ميساج_ميساج_ابي_ينكويوي` | `qstash.message.MessageApi.enqueue` | دالة |
| `قستاش_ميساج_ميساج_ابي_ينكويوي_جسون` | `qstash.message.MessageApi.enqueue_json` | دالة |
| `قستاش_ميساج_ينكويوي_ريسبونس` | `qstash.message.EnqueueResponse` | دالة |
| `قستاش_ميساج_ينكويوي_ورل_جمّع_ريسبونس` | `qstash.message.EnqueueUrlGroupResponse` | دالة |
| `قستاش_هتب_إعادة_محاولة_إعداد` | `qstash.http.RetryConfig` | دالة |
| `قستاش_هتب_بورست_معدل_حد_خطأ` | `qstash.http.burst_rate_limit_error` | دالة |
| `قستاش_هتب_ديستيناتيون_مسار` | `qstash.http.destination_path` | دالة |
| `قستاش_هتب_ديلي_ميساج_حد_خطأ` | `qstash.http.daily_message_limit_error` | دالة |
| `قستاش_هتب_ريس_فور_نون_وك_ستاتوس` | `qstash.http.raise_for_non_ok_status` | دالة |
| `قستاش_هتب_مسار_سيجمينت` | `qstash.http.path_segment` | دالة |
| `قستاش_هتب_هتب_كلينت` | `qstash.http.HttpClient` | دالة |
| `قستاش_هتب_هتب_كلينت_تدفق` | `qstash.http.HttpClient.stream` | دالة |
| `قستاش_هتب_هتب_كلينت_ريكويست` | `qstash.http.HttpClient.request` | دالة |
| `قستاش_ورل_جمّع_احذف_يندبوينت_ريكويست` | `qstash.url_group.RemoveEndpointRequest` | دالة |
| `قستاش_ورل_جمّع_بارس_ورل_جمّع_ريسبونس` | `qstash.url_group.parse_url_group_response` | دالة |
| `قستاش_ورل_جمّع_بريبار_أضف_يندبوينتس_بودي` | `qstash.url_group.prepare_add_endpoints_body` | دالة |
| `قستاش_ورل_جمّع_بريبار_احذف_يندبوينتس_بودي` | `qstash.url_group.prepare_remove_endpoints_body` | دالة |
| `قستاش_ورل_جمّع_وبسيرت_يندبوينت_ريكويست` | `qstash.url_group.UpsertEndpointRequest` | دالة |
| `قستاش_ورل_جمّع_ورل_جمّع` | `qstash.url_group.UrlGroup` | دالة |
| `قستاش_ورل_جمّع_ورل_جمّع_ابي` | `qstash.url_group.UrlGroupApi` | دالة |
| `قستاش_ورل_جمّع_ورل_جمّع_ابي_احذف` | `qstash.url_group.UrlGroupApi.delete` | دالة |
| `قستاش_ورل_جمّع_ورل_جمّع_ابي_احذف_يندبوينتس` | `qstash.url_group.UrlGroupApi.remove_endpoints` | دالة |
| `قستاش_ورل_جمّع_ورل_جمّع_ابي_جلب` | `qstash.url_group.UrlGroupApi.get` | دالة |
| `قستاش_ورل_جمّع_ورل_جمّع_ابي_قائمة` | `qstash.url_group.UrlGroupApi.list` | دالة |
| `قستاش_ورل_جمّع_ورل_جمّع_ابي_وبسيرت_يندبوينتس` | `qstash.url_group.UrlGroupApi.upsert_endpoints` | دالة |
| `قستاش_ورل_جمّع_يندبوينت` | `qstash.url_group.Endpoint` | دالة |
| `قستاش_يرورس_Q_ستاش_خطأ` | `qstash.errors.QStashError` | دالة |
| `قستاش_يرورس_ديلي_ميساج_حد_يكسيديد_خطأ` | `qstash.errors.DailyMessageLimitExceededError` | دالة |
| `قستاش_يرورس_سيجناتور_خطأ` | `qstash.errors.SignatureError` | دالة |
| `قستاش_يرورس_معدل_حد_يكسيديد_خطأ` | `qstash.errors.RateLimitExceededError` | دالة |
| `قستاش_اسينسيو_هتب_BASE_URL` | `qstash.asyncio.http.BASE_URL` | ثابت |
| `قستاش_هتب_BASE_URL` | `qstash.http.BASE_URL` | ثابت |
