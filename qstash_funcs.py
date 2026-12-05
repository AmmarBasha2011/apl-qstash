"""مولّد تلقائياً — مكتبة qstash لـ APL.

مكتبة qstash للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية qstash، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QSTASH_FUNCS = {
    "قستاش_اسينسيو_دلق_اسينك_دلق_ابي": "qstash.asyncio.dlq.AsyncDlqApi",
    "قستاش_اسينسيو_دلق_اسينك_دلق_ابي_احذف": "qstash.asyncio.dlq.AsyncDlqApi.delete",
    "قستاش_اسينسيو_دلق_اسينك_دلق_ابي_احذف_كثير": "qstash.asyncio.dlq.AsyncDlqApi.delete_many",
    "قستاش_اسينسيو_دلق_اسينك_دلق_ابي_جلب": "qstash.asyncio.dlq.AsyncDlqApi.get",
    "قستاش_اسينسيو_دلق_اسينك_دلق_ابي_قائمة": "qstash.asyncio.dlq.AsyncDlqApi.list",
    "قستاش_اسينسيو_ستشيدول_اسينك_ستشيدول_ابي": "qstash.asyncio.schedule.AsyncScheduleApi",
    "قستاش_اسينسيو_ستشيدول_اسينك_ستشيدول_ابي_إنشاء": "qstash.asyncio.schedule.AsyncScheduleApi.create",
    "قستاش_اسينسيو_ستشيدول_اسينك_ستشيدول_ابي_إنشاء_جسون": "qstash.asyncio.schedule.AsyncScheduleApi.create_json",
    "قستاش_اسينسيو_ستشيدول_اسينك_ستشيدول_ابي_احذف": "qstash.asyncio.schedule.AsyncScheduleApi.delete",
    "قستاش_اسينسيو_ستشيدول_اسينك_ستشيدول_ابي_باوس": "qstash.asyncio.schedule.AsyncScheduleApi.pause",
    "قستاش_اسينسيو_ستشيدول_اسينك_ستشيدول_ابي_جلب": "qstash.asyncio.schedule.AsyncScheduleApi.get",
    "قستاش_اسينسيو_ستشيدول_اسينك_ستشيدول_ابي_ريسوم": "qstash.asyncio.schedule.AsyncScheduleApi.resume",
    "قستاش_اسينسيو_ستشيدول_اسينك_ستشيدول_ابي_قائمة": "qstash.asyncio.schedule.AsyncScheduleApi.list",
    "قستاش_اسينسيو_سجل_اسينك_سجل_ابي": "qstash.asyncio.log.AsyncLogApi",
    "قستاش_اسينسيو_سجل_اسينك_سجل_ابي_قائمة": "qstash.asyncio.log.AsyncLogApi.list",
    "قستاش_اسينسيو_سيجنينج_مفتاح_اسينك_سيجنينج_مفتاح_ابي": "qstash.asyncio.signing_key.AsyncSigningKeyApi",
    "قستاش_اسينسيو_سيجنينج_مفتاح_اسينك_سيجنينج_مفتاح_ابي_جلب": "qstash.asyncio.signing_key.AsyncSigningKeyApi.get",
    "قستاش_اسينسيو_سيجنينج_مفتاح_اسينك_سيجنينج_مفتاح_ابي_دوّر": "qstash.asyncio.signing_key.AsyncSigningKeyApi.rotate",
    "قستاش_اسينسيو_فلو_كونترول_اسينك_فلو_كونترول_ابي": "qstash.asyncio.flow_control.AsyncFlowControlApi",
    "قستاش_اسينسيو_فلو_كونترول_اسينك_فلو_كونترول_ابي_باوس": "qstash.asyncio.flow_control.AsyncFlowControlApi.pause",
    "قستاش_اسينسيو_فلو_كونترول_اسينك_فلو_كونترول_ابي_بين": "qstash.asyncio.flow_control.AsyncFlowControlApi.pin",
    "قستاش_اسينسيو_فلو_كونترول_اسينك_فلو_كونترول_ابي_جلب": "qstash.asyncio.flow_control.AsyncFlowControlApi.get",
    "قستاش_اسينسيو_فلو_كونترول_اسينك_فلو_كونترول_ابي_جلب_جلوبال_باراليليسم": "qstash.asyncio.flow_control.AsyncFlowControlApi.get_global_parallelism",
    "قستاش_اسينسيو_فلو_كونترول_اسينك_فلو_كونترول_ابي_ريسوم": "qstash.asyncio.flow_control.AsyncFlowControlApi.resume",
    "قستاش_اسينسيو_فلو_كونترول_اسينك_فلو_كونترول_ابي_ريسيت_معدل": "qstash.asyncio.flow_control.AsyncFlowControlApi.reset_rate",
    "قستاش_اسينسيو_فلو_كونترول_اسينك_فلو_كونترول_ابي_ونبين": "qstash.asyncio.flow_control.AsyncFlowControlApi.unpin",
    "قستاش_اسينسيو_كلينت_اسينك_Q_ستاش": "qstash.asyncio.client.AsyncQStash",
    "قستاش_اسينسيو_كويوي_اسينك_كويوي_ابي": "qstash.asyncio.queue.AsyncQueueApi",
    "قستاش_اسينسيو_كويوي_اسينك_كويوي_ابي_احذف": "qstash.asyncio.queue.AsyncQueueApi.delete",
    "قستاش_اسينسيو_كويوي_اسينك_كويوي_ابي_باوس": "qstash.asyncio.queue.AsyncQueueApi.pause",
    "قستاش_اسينسيو_كويوي_اسينك_كويوي_ابي_جلب": "qstash.asyncio.queue.AsyncQueueApi.get",
    "قستاش_اسينسيو_كويوي_اسينك_كويوي_ابي_ريسوم": "qstash.asyncio.queue.AsyncQueueApi.resume",
    "قستاش_اسينسيو_كويوي_اسينك_كويوي_ابي_قائمة": "qstash.asyncio.queue.AsyncQueueApi.list",
    "قستاش_اسينسيو_كويوي_اسينك_كويوي_ابي_وبسيرت": "qstash.asyncio.queue.AsyncQueueApi.upsert",
    "قستاش_اسينسيو_ميساج_اسينك_ميساج_ابي": "qstash.asyncio.message.AsyncMessageApi",
    "قستاش_اسينسيو_ميساج_اسينك_ميساج_ابي_باتش": "qstash.asyncio.message.AsyncMessageApi.batch",
    "قستاش_اسينسيو_ميساج_اسينك_ميساج_ابي_باتش_جسون": "qstash.asyncio.message.AsyncMessageApi.batch_json",
    "قستاش_اسينسيو_ميساج_اسينك_ميساج_ابي_بوبليش": "qstash.asyncio.message.AsyncMessageApi.publish",
    "قستاش_اسينسيو_ميساج_اسينك_ميساج_ابي_بوبليش_جسون": "qstash.asyncio.message.AsyncMessageApi.publish_json",
    "قستاش_اسينسيو_ميساج_اسينك_ميساج_ابي_جلب": "qstash.asyncio.message.AsyncMessageApi.get",
    "قستاش_اسينسيو_ميساج_اسينك_ميساج_ابي_كانسيل": "qstash.asyncio.message.AsyncMessageApi.cancel",
    "قستاش_اسينسيو_ميساج_اسينك_ميساج_ابي_كانسيل_كثير": "qstash.asyncio.message.AsyncMessageApi.cancel_many",
    "قستاش_اسينسيو_ميساج_اسينك_ميساج_ابي_كانسيل_كل": "qstash.asyncio.message.AsyncMessageApi.cancel_all",
    "قستاش_اسينسيو_ميساج_اسينك_ميساج_ابي_ينكويوي": "qstash.asyncio.message.AsyncMessageApi.enqueue",
    "قستاش_اسينسيو_ميساج_اسينك_ميساج_ابي_ينكويوي_جسون": "qstash.asyncio.message.AsyncMessageApi.enqueue_json",
    "قستاش_اسينسيو_هتب_اسينك_هتب_كلينت": "qstash.asyncio.http.AsyncHttpClient",
    "قستاش_اسينسيو_هتب_اسينك_هتب_كلينت_تدفق": "qstash.asyncio.http.AsyncHttpClient.stream",
    "قستاش_اسينسيو_هتب_اسينك_هتب_كلينت_ريكويست": "qstash.asyncio.http.AsyncHttpClient.request",
    "قستاش_اسينسيو_ورل_جمّع_اسينك_ورل_جمّع_ابي": "qstash.asyncio.url_group.AsyncUrlGroupApi",
    "قستاش_اسينسيو_ورل_جمّع_اسينك_ورل_جمّع_ابي_احذف": "qstash.asyncio.url_group.AsyncUrlGroupApi.delete",
    "قستاش_اسينسيو_ورل_جمّع_اسينك_ورل_جمّع_ابي_احذف_يندبوينتس": "qstash.asyncio.url_group.AsyncUrlGroupApi.remove_endpoints",
    "قستاش_اسينسيو_ورل_جمّع_اسينك_ورل_جمّع_ابي_جلب": "qstash.asyncio.url_group.AsyncUrlGroupApi.get",
    "قستاش_اسينسيو_ورل_جمّع_اسينك_ورل_جمّع_ابي_قائمة": "qstash.asyncio.url_group.AsyncUrlGroupApi.list",
    "قستاش_اسينسيو_ورل_جمّع_اسينك_ورل_جمّع_ابي_وبسيرت_يندبوينتس": "qstash.asyncio.url_group.AsyncUrlGroupApi.upsert_endpoints",
    "قستاش_تشات_كوستوم": "qstash.chat.custom",
    "قستاش_تشات_لم_بروفيدير": "qstash.chat.LlmProvider",
    "قستاش_تشات_وبيني": "qstash.chat.openai",
    "قستاش_دلق_بارس_دلق_ميساج_ريسبونس": "qstash.dlq.parse_dlq_message_response",
    "قستاش_دلق_بريبار_قائمة_دلق_ميساجيس_بارامس": "qstash.dlq.prepare_list_dlq_messages_params",
    "قستاش_دلق_دلق_ابي": "qstash.dlq.DlqApi",
    "قستاش_دلق_دلق_ابي_احذف": "qstash.dlq.DlqApi.delete",
    "قستاش_دلق_دلق_ابي_احذف_كثير": "qstash.dlq.DlqApi.delete_many",
    "قستاش_دلق_دلق_ابي_جلب": "qstash.dlq.DlqApi.get",
    "قستاش_دلق_دلق_ابي_قائمة": "qstash.dlq.DlqApi.list",
    "قستاش_دلق_دلق_صفّي": "qstash.dlq.DlqFilter",
    "قستاش_دلق_دلق_ميساج": "qstash.dlq.DlqMessage",
    "قستاش_دلق_قائمة_دلق_ميساجيس_ريسبونس": "qstash.dlq.ListDlqMessagesResponse",
    "قستاش_ريسيفير_ريسيفير": "qstash.receiver.Receiver",
    "قستاش_ريسيفير_ريسيفير_فيريفي": "qstash.receiver.Receiver.verify",
    "قستاش_ريسيفير_فيريفي_ويث_مفتاح": "qstash.receiver.verify_with_key",
    "قستاش_ستشيدول_بارس_ستشيدول_ريسبونس": "qstash.schedule.parse_schedule_response",
    "قستاش_ستشيدول_بريبار_ستشيدول_هيديرس": "qstash.schedule.prepare_schedule_headers",
    "قستاش_ستشيدول_ستشيدول": "qstash.schedule.Schedule",
    "قستاش_ستشيدول_ستشيدول_ابي": "qstash.schedule.ScheduleApi",
    "قستاش_ستشيدول_ستشيدول_ابي_إنشاء": "qstash.schedule.ScheduleApi.create",
    "قستاش_ستشيدول_ستشيدول_ابي_إنشاء_جسون": "qstash.schedule.ScheduleApi.create_json",
    "قستاش_ستشيدول_ستشيدول_ابي_احذف": "qstash.schedule.ScheduleApi.delete",
    "قستاش_ستشيدول_ستشيدول_ابي_باوس": "qstash.schedule.ScheduleApi.pause",
    "قستاش_ستشيدول_ستشيدول_ابي_جلب": "qstash.schedule.ScheduleApi.get",
    "قستاش_ستشيدول_ستشيدول_ابي_ريسوم": "qstash.schedule.ScheduleApi.resume",
    "قستاش_ستشيدول_ستشيدول_ابي_قائمة": "qstash.schedule.ScheduleApi.list",
    "قستاش_ستشيدول_ستشيدول_حالة": "qstash.schedule.ScheduleState",
    "قستاش_سجل_بارس_لوجس_ريسبونس": "qstash.log.parse_logs_response",
    "قستاش_سجل_بريبار_قائمة_لوجس_ريكويست_بارامس": "qstash.log.prepare_list_logs_request_params",
    "قستاش_سجل_سجل": "qstash.log.Log",
    "قستاش_سجل_سجل_ابي": "qstash.log.LogApi",
    "قستاش_سجل_سجل_ابي_قائمة": "qstash.log.LogApi.list",
    "قستاش_سجل_سجل_حالة": "qstash.log.LogState",
    "قستاش_سجل_سجل_صفّي": "qstash.log.LogFilter",
    "قستاش_سجل_قائمة_لوجس_ريسبونس": "qstash.log.ListLogsResponse",
    "قستاش_سيجنينج_مفتاح_بارس_سيجنينج_مفتاح_ريسبونس": "qstash.signing_key.parse_signing_key_response",
    "قستاش_سيجنينج_مفتاح_سيجنينج_مفتاح": "qstash.signing_key.SigningKey",
    "قستاش_سيجنينج_مفتاح_سيجنينج_مفتاح_ابي": "qstash.signing_key.SigningKeyApi",
    "قستاش_سيجنينج_مفتاح_سيجنينج_مفتاح_ابي_جلب": "qstash.signing_key.SigningKeyApi.get",
    "قستاش_سيجنينج_مفتاح_سيجنينج_مفتاح_ابي_دوّر": "qstash.signing_key.SigningKeyApi.rotate",
    "قستاش_فلو_كونترول_ابي_بارس_فلو_كونترول_معلومات": "qstash.flow_control_api.parse_flow_control_info",
    "قستاش_فلو_كونترول_ابي_بين_فلو_كونترول_خيارات": "qstash.flow_control_api.PinFlowControlOptions",
    "قستاش_فلو_كونترول_ابي_جلوبال_باراليليسم_معلومات": "qstash.flow_control_api.GlobalParallelismInfo",
    "قستاش_فلو_كونترول_ابي_فلو_كونترول_ابي": "qstash.flow_control_api.FlowControlApi",
    "قستاش_فلو_كونترول_ابي_فلو_كونترول_ابي_باوس": "qstash.flow_control_api.FlowControlApi.pause",
    "قستاش_فلو_كونترول_ابي_فلو_كونترول_ابي_بين": "qstash.flow_control_api.FlowControlApi.pin",
    "قستاش_فلو_كونترول_ابي_فلو_كونترول_ابي_جلب": "qstash.flow_control_api.FlowControlApi.get",
    "قستاش_فلو_كونترول_ابي_فلو_كونترول_ابي_جلب_جلوبال_باراليليسم": "qstash.flow_control_api.FlowControlApi.get_global_parallelism",
    "قستاش_فلو_كونترول_ابي_فلو_كونترول_ابي_ريسوم": "qstash.flow_control_api.FlowControlApi.resume",
    "قستاش_فلو_كونترول_ابي_فلو_كونترول_ابي_ريسيت_معدل": "qstash.flow_control_api.FlowControlApi.reset_rate",
    "قستاش_فلو_كونترول_ابي_فلو_كونترول_ابي_ونبين": "qstash.flow_control_api.FlowControlApi.unpin",
    "قستاش_فلو_كونترول_ابي_فلو_كونترول_معلومات": "qstash.flow_control_api.FlowControlInfo",
    "قستاش_فلو_كونترول_ابي_ونبين_فلو_كونترول_خيارات": "qstash.flow_control_api.UnpinFlowControlOptions",
    "قستاش_كلينت_Q_ستاش": "qstash.client.QStash",
    "قستاش_كويوي_بارس_كويوي_ريسبونس": "qstash.queue.parse_queue_response",
    "قستاش_كويوي_بريبار_وبسيرت_بودي": "qstash.queue.prepare_upsert_body",
    "قستاش_كويوي_كويوي": "qstash.queue.Queue",
    "قستاش_كويوي_كويوي_ابي": "qstash.queue.QueueApi",
    "قستاش_كويوي_كويوي_ابي_احذف": "qstash.queue.QueueApi.delete",
    "قستاش_كويوي_كويوي_ابي_باوس": "qstash.queue.QueueApi.pause",
    "قستاش_كويوي_كويوي_ابي_جلب": "qstash.queue.QueueApi.get",
    "قستاش_كويوي_كويوي_ابي_ريسوم": "qstash.queue.QueueApi.resume",
    "قستاش_كويوي_كويوي_ابي_قائمة": "qstash.queue.QueueApi.list",
    "قستاش_كويوي_كويوي_ابي_وبسيرت": "qstash.queue.QueueApi.upsert",
    "قستاش_ميساج_باتش_جسون_ريكويست": "qstash.message.BatchJsonRequest",
    "قستاش_ميساج_باتش_ريسبونس": "qstash.message.BatchResponse",
    "قستاش_ميساج_باتش_ريكويست": "qstash.message.BatchRequest",
    "قستاش_ميساج_باتش_ورل_جمّع_ريسبونس": "qstash.message.BatchUrlGroupResponse",
    "قستاش_ميساج_بارس_باتش_ريسبونس": "qstash.message.parse_batch_response",
    "قستاش_ميساج_بارس_بوبليش_ريسبونس": "qstash.message.parse_publish_response",
    "قستاش_ميساج_بارس_فلو_كونترول": "qstash.message.parse_flow_control",
    "قستاش_ميساج_بارس_ميساج_ريسبونس": "qstash.message.parse_message_response",
    "قستاش_ميساج_بارس_ينكويوي_ريسبونس": "qstash.message.parse_enqueue_response",
    "قستاش_ميساج_بريبار_باتش_ميساج_بودي": "qstash.message.prepare_batch_message_body",
    "قستاش_ميساج_بريبار_هيديرس": "qstash.message.prepare_headers",
    "قستاش_ميساج_بوبليش_ريسبونس": "qstash.message.PublishResponse",
    "قستاش_ميساج_بوبليش_ورل_جمّع_ريسبونس": "qstash.message.PublishUrlGroupResponse",
    "قستاش_ميساج_جلب_ديستيناتيون": "qstash.message.get_destination",
    "قستاش_ميساج_ريداكت": "qstash.message.Redact",
    "قستاش_ميساج_فلو_كونترول": "qstash.message.FlowControl",
    "قستاش_ميساج_فلو_كونترول_بروبيرتيس": "qstash.message.FlowControlProperties",
    "قستاش_ميساج_كونفيرت_إلى_باتش_ميساجيس": "qstash.message.convert_to_batch_messages",
    "قستاش_ميساج_لم_ابي": "qstash.message.LlmApi",
    "قستاش_ميساج_ميساج": "qstash.message.Message",
    "قستاش_ميساج_ميساج_ابي": "qstash.message.MessageApi",
    "قستاش_ميساج_ميساج_ابي_باتش": "qstash.message.MessageApi.batch",
    "قستاش_ميساج_ميساج_ابي_باتش_جسون": "qstash.message.MessageApi.batch_json",
    "قستاش_ميساج_ميساج_ابي_بوبليش": "qstash.message.MessageApi.publish",
    "قستاش_ميساج_ميساج_ابي_بوبليش_جسون": "qstash.message.MessageApi.publish_json",
    "قستاش_ميساج_ميساج_ابي_جلب": "qstash.message.MessageApi.get",
    "قستاش_ميساج_ميساج_ابي_كانسيل": "qstash.message.MessageApi.cancel",
    "قستاش_ميساج_ميساج_ابي_كانسيل_كثير": "qstash.message.MessageApi.cancel_many",
    "قستاش_ميساج_ميساج_ابي_كانسيل_كل": "qstash.message.MessageApi.cancel_all",
    "قستاش_ميساج_ميساج_ابي_ينكويوي": "qstash.message.MessageApi.enqueue",
    "قستاش_ميساج_ميساج_ابي_ينكويوي_جسون": "qstash.message.MessageApi.enqueue_json",
    "قستاش_ميساج_ينكويوي_ريسبونس": "qstash.message.EnqueueResponse",
    "قستاش_ميساج_ينكويوي_ورل_جمّع_ريسبونس": "qstash.message.EnqueueUrlGroupResponse",
    "قستاش_هتب_إعادة_محاولة_إعداد": "qstash.http.RetryConfig",
    "قستاش_هتب_بورست_معدل_حد_خطأ": "qstash.http.burst_rate_limit_error",
    "قستاش_هتب_ديستيناتيون_مسار": "qstash.http.destination_path",
    "قستاش_هتب_ديلي_ميساج_حد_خطأ": "qstash.http.daily_message_limit_error",
    "قستاش_هتب_ريس_فور_نون_وك_ستاتوس": "qstash.http.raise_for_non_ok_status",
    "قستاش_هتب_مسار_سيجمينت": "qstash.http.path_segment",
    "قستاش_هتب_هتب_كلينت": "qstash.http.HttpClient",
    "قستاش_هتب_هتب_كلينت_تدفق": "qstash.http.HttpClient.stream",
    "قستاش_هتب_هتب_كلينت_ريكويست": "qstash.http.HttpClient.request",
    "قستاش_ورل_جمّع_احذف_يندبوينت_ريكويست": "qstash.url_group.RemoveEndpointRequest",
    "قستاش_ورل_جمّع_بارس_ورل_جمّع_ريسبونس": "qstash.url_group.parse_url_group_response",
    "قستاش_ورل_جمّع_بريبار_أضف_يندبوينتس_بودي": "qstash.url_group.prepare_add_endpoints_body",
    "قستاش_ورل_جمّع_بريبار_احذف_يندبوينتس_بودي": "qstash.url_group.prepare_remove_endpoints_body",
    "قستاش_ورل_جمّع_وبسيرت_يندبوينت_ريكويست": "qstash.url_group.UpsertEndpointRequest",
    "قستاش_ورل_جمّع_ورل_جمّع": "qstash.url_group.UrlGroup",
    "قستاش_ورل_جمّع_ورل_جمّع_ابي": "qstash.url_group.UrlGroupApi",
    "قستاش_ورل_جمّع_ورل_جمّع_ابي_احذف": "qstash.url_group.UrlGroupApi.delete",
    "قستاش_ورل_جمّع_ورل_جمّع_ابي_احذف_يندبوينتس": "qstash.url_group.UrlGroupApi.remove_endpoints",
    "قستاش_ورل_جمّع_ورل_جمّع_ابي_جلب": "qstash.url_group.UrlGroupApi.get",
    "قستاش_ورل_جمّع_ورل_جمّع_ابي_قائمة": "qstash.url_group.UrlGroupApi.list",
    "قستاش_ورل_جمّع_ورل_جمّع_ابي_وبسيرت_يندبوينتس": "qstash.url_group.UrlGroupApi.upsert_endpoints",
    "قستاش_ورل_جمّع_يندبوينت": "qstash.url_group.Endpoint",
    "قستاش_يرورس_Q_ستاش_خطأ": "qstash.errors.QStashError",
    "قستاش_يرورس_ديلي_ميساج_حد_يكسيديد_خطأ": "qstash.errors.DailyMessageLimitExceededError",
    "قستاش_يرورس_سيجناتور_خطأ": "qstash.errors.SignatureError",
    "قستاش_يرورس_معدل_حد_يكسيديد_خطأ": "qstash.errors.RateLimitExceededError",
}

QSTASH_CONSTS = {
    "قستاش_اسينسيو_هتب_BASE_URL": "qstash.asyncio.http.BASE_URL",
    "قستاش_هتب_BASE_URL": "qstash.http.BASE_URL",
}

IMPORT_MODULES = ['qstash', 'qstash.asyncio.client', 'qstash.asyncio.dlq', 'qstash.asyncio.flow_control', 'qstash.asyncio.http', 'qstash.asyncio.log', 'qstash.asyncio.message', 'qstash.asyncio.queue', 'qstash.asyncio.schedule', 'qstash.asyncio.signing_key', 'qstash.asyncio.url_group', 'qstash.chat', 'qstash.client', 'qstash.dlq', 'qstash.errors', 'qstash.flow_control_api', 'qstash.http', 'qstash.log', 'qstash.message', 'qstash.queue', 'qstash.receiver', 'qstash.schedule', 'qstash.signing_key', 'qstash.url_group']
IMPORT_CHECK = r"(?<![\w.])(?:qstash)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QSTASH_HELP = [
    "# qstash - مكتبة qstash للغة APL",
]

_QSTASH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qstash_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QSTASH_CONSTS:
        return QSTASH_CONSTS[word]
    if word in QSTASH_FUNCS:
        return QSTASH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QSTASH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QSTASH_TOKEN.sub(_qstash_replace, text)
