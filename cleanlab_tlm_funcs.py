"""مولّد تلقائياً — مكتبة cleanlab_tlm لـ APL.

مكتبة cleanlab_tlm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cleanlab_tlm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLEANLAB_TLM_FUNCS = {
    "كلينلاب_تلم_تلم_TLM": "cleanlab_tlm.tlm.TLM",
    "كلينلاب_تلم_تلم_TLM_برومبت": "cleanlab_tlm.tlm.TLM.prompt",
    "كلينلاب_تلم_تلم_TLM_برومبت_اسينك": "cleanlab_tlm.tlm.TLM.prompt_async",
    "كلينلاب_تلم_تلم_TLM_تري_برومبت": "cleanlab_tlm.tlm.TLM.try_prompt",
    "كلينلاب_تلم_تلم_TLM_تري_جلب_تروستورثينيس_سكور": "cleanlab_tlm.tlm.TLM.try_get_trustworthiness_score",
    "كلينلاب_تلم_تلم_TLM_جلب_تروستورثينيس_سكور": "cleanlab_tlm.tlm.TLM.get_trustworthiness_score",
    "كلينلاب_تلم_تلم_TLM_جلب_تروستورثينيس_سكور_اسينك": "cleanlab_tlm.tlm.TLM.get_trustworthiness_score_async",
    "كلينلاب_تلم_تلم_TLM_جلب_يكسبلاناتيون": "cleanlab_tlm.tlm.TLM.get_explanation",
    "كلينلاب_تلم_تلم_TLM_جلب_يكسبلاناتيون_اسينك": "cleanlab_tlm.tlm.TLM.get_explanation_async",
    "كلينلاب_تلم_تلم_TLM_خيارات": "cleanlab_tlm.tlm.TLMOptions",
    "كلينلاب_تلم_تلم_TLM_ريسبونس": "cleanlab_tlm.tlm.TLMResponse",
    "كلينلاب_تلم_تلم_TLM_سكور": "cleanlab_tlm.tlm.TLMScore",
    "كلينلاب_تلم_وتيلس_إعداد_جلب_افتراضي_أقصى_توكينس": "cleanlab_tlm.utils.config.get_default_max_tokens",
    "كلينلاب_تلم_وتيلس_إعداد_جلب_افتراضي_كواليتي_بريسيت": "cleanlab_tlm.utils.config.get_default_quality_preset",
    "كلينلاب_تلم_وتيلس_إعداد_جلب_افتراضي_كونتيكست_حد": "cleanlab_tlm.utils.config.get_default_context_limit",
    "كلينلاب_تلم_وتيلس_إعداد_جلب_افتراضي_موديل": "cleanlab_tlm.utils.config.get_default_model",
    "كلينلاب_تلم_وتيلس_تشات_فورم_برومبت_نص": "cleanlab_tlm.utils.chat.form_prompt_string",
    "كلينلاب_تلم_وتيلس_تشات_فورم_ريسبونس_نص_تشات_كومبليتيونس": "cleanlab_tlm.utils.chat.form_response_string_chat_completions",
    "كلينلاب_تلم_وتيلس_تشات_فورم_ريسبونس_نص_تشات_كومبليتيونس_ابي": "cleanlab_tlm.utils.chat.form_response_string_chat_completions_api",
    "كلينلاب_تلم_وتيلس_تشات_فورم_ريسبونس_نص_ريسبونسيس_ابي": "cleanlab_tlm.utils.chat.form_response_string_responses_api",
    "كلينلاب_تلم_وتيلس_تشات_كومبليتيونس_TLM_تشات_كومبليتيون": "cleanlab_tlm.utils.chat_completions.TLMChatCompletion",
    "كلينلاب_تلم_وتيلس_تشات_كومبليتيونس_TLM_تشات_كومبليتيون_جلب_ونتروستورثي_فيلدس": "cleanlab_tlm.utils.chat_completions.TLMChatCompletion.get_untrustworthy_fields",
    "كلينلاب_تلم_وتيلس_تشات_كومبليتيونس_TLM_تشات_كومبليتيون_جلب_يكسبلاناتيون": "cleanlab_tlm.utils.chat_completions.TLMChatCompletion.get_explanation",
    "كلينلاب_تلم_وتيلس_تشات_كومبليتيونس_TLM_تشات_كومبليتيون_سكور": "cleanlab_tlm.utils.chat_completions.TLMChatCompletion.score",
    "كلينلاب_تلم_وتيلس_تشات_كومبليتيونس_TLM_تشات_كومبليتيون_سكور_اسينك": "cleanlab_tlm.utils.chat_completions.TLMChatCompletion.score_async",
    "كلينلاب_تلم_وتيلس_تلم_كاليبراتيد_TLM_ريسبونس_ويث_كاليبراتيون": "cleanlab_tlm.utils.tlm_calibrated.TLMResponseWithCalibration",
    "كلينلاب_تلم_وتيلس_تلم_كاليبراتيد_TLM_سكور_ويث_كاليبراتيون": "cleanlab_tlm.utils.tlm_calibrated.TLMScoreWithCalibration",
    "كلينلاب_تلم_وتيلس_تلم_كاليبراتيد_TLM_كاليبراتيد": "cleanlab_tlm.utils.tlm_calibrated.TLMCalibrated",
    "كلينلاب_تلم_وتيلس_تلم_كاليبراتيد_TLM_كاليبراتيد_برومبت": "cleanlab_tlm.utils.tlm_calibrated.TLMCalibrated.prompt",
    "كلينلاب_تلم_وتيلس_تلم_كاليبراتيد_TLM_كاليبراتيد_جلب_تروستورثينيس_سكور": "cleanlab_tlm.utils.tlm_calibrated.TLMCalibrated.get_trustworthiness_score",
    "كلينلاب_تلم_وتيلس_تلم_كاليبراتيد_TLM_كاليبراتيد_فيت": "cleanlab_tlm.utils.tlm_calibrated.TLMCalibrated.fit",
    "كلينلاب_تلم_وتيلس_تلم_كاليبراتيد_حمّل_تلم_كاليبراتيد_حالة": "cleanlab_tlm.utils.tlm_calibrated.load_tlm_calibrated_state",
    "كلينلاب_تلم_وتيلس_تلم_كاليبراتيد_ساف_تلم_كاليبراتيد_حالة": "cleanlab_tlm.utils.tlm_calibrated.save_tlm_calibrated_state",
    "كلينلاب_تلم_وتيلس_تلم_ليت_TLM_ليت": "cleanlab_tlm.utils.tlm_lite.TLMLite",
    "كلينلاب_تلم_وتيلس_تلم_ليت_TLM_ليت_برومبت": "cleanlab_tlm.utils.tlm_lite.TLMLite.prompt",
    "كلينلاب_تلم_وتيلس_تلم_ليت_TLM_ليت_تري_برومبت": "cleanlab_tlm.utils.tlm_lite.TLMLite.try_prompt",
    "كلينلاب_تلم_وتيلس_تلم_ليت_TLM_ليت_جلب_موديل_ناميس": "cleanlab_tlm.utils.tlm_lite.TLMLite.get_model_names",
    "كلينلاب_تلم_وتيلس_راج_تروستورثي_RAG": "cleanlab_tlm.utils.rag.TrustworthyRAG",
    "كلينلاب_تلم_وتيلس_راج_تروستورثي_RAG_جلب_يفالس": "cleanlab_tlm.utils.rag.TrustworthyRAG.get_evals",
    "كلينلاب_تلم_وتيلس_راج_تروستورثي_RAG_جلب_يكسبلاناتيون": "cleanlab_tlm.utils.rag.TrustworthyRAG.get_explanation",
    "كلينلاب_تلم_وتيلس_راج_تروستورثي_RAG_جلب_يكسبلاناتيون_اسينك": "cleanlab_tlm.utils.rag.TrustworthyRAG.get_explanation_async",
    "كلينلاب_تلم_وتيلس_راج_تروستورثي_RAG_جينيرات": "cleanlab_tlm.utils.rag.TrustworthyRAG.generate",
    "كلينلاب_تلم_وتيلس_راج_تروستورثي_RAG_ريسبونس": "cleanlab_tlm.utils.rag.TrustworthyRAGResponse",
    "كلينلاب_تلم_وتيلس_راج_تروستورثي_RAG_سكور": "cleanlab_tlm.utils.rag.TrustworthyRAG.score",
    "كلينلاب_تلم_وتيلس_راج_تروستورثي_RAG_سكور_2": "cleanlab_tlm.utils.rag.TrustworthyRAGScore",
    "كلينلاب_تلم_وتيلس_راج_تروستورثي_RAG_سكور_اسينك": "cleanlab_tlm.utils.rag.TrustworthyRAG.score_async",
    "كلينلاب_تلم_وتيلس_راج_جلب_افتراضي_يفالس": "cleanlab_tlm.utils.rag.get_default_evals",
    "كلينلاب_تلم_وتيلس_راج_يفال": "cleanlab_tlm.utils.rag.Eval",
    "كلينلاب_تلم_وتيلس_راج_يفال_متري": "cleanlab_tlm.utils.rag.EvalMetric",
    "كلينلاب_تلم_وتيلس_ريسبونسيس_TLM_ريسبونسيس": "cleanlab_tlm.utils.responses.TLMResponses",
    "كلينلاب_تلم_وتيلس_ريسبونسيس_TLM_ريسبونسيس_سكور": "cleanlab_tlm.utils.responses.TLMResponses.score",
    "كلينلاب_تلم_وتيلس_فبك_تشات_كومبليتيونس_TLM_تشات_كومبليتيون": "cleanlab_tlm.utils.vpc.chat_completions.TLMChatCompletion",
    "كلينلاب_تلم_وتيلس_فبك_تشات_كومبليتيونس_TLM_تشات_كومبليتيون_جلب_ونتروستورثي_فيلدس": "cleanlab_tlm.utils.vpc.chat_completions.TLMChatCompletion.get_untrustworthy_fields",
    "كلينلاب_تلم_وتيلس_فبك_تشات_كومبليتيونس_TLM_تشات_كومبليتيون_سكور": "cleanlab_tlm.utils.vpc.chat_completions.TLMChatCompletion.score",
    "كلينلاب_تلم_وتيلس_فبك_تلم_فبكتلم_خيارات": "cleanlab_tlm.utils.vpc.tlm.VPCTLMOptions",
    "كلينلاب_تلم_وتيلس_فبك_تلم_موديل_بروفيدير": "cleanlab_tlm.utils.vpc.tlm.ModelProvider",
    "كلينلاب_تلم_يرورس_API_خطأ": "cleanlab_tlm.errors.APIError",
    "كلينلاب_تلم_يرورس_API_مهلة_خطأ": "cleanlab_tlm.errors.APITimeoutError",
    "كلينلاب_تلم_يرورس_HTTP_باد_ريكويست_خطأ": "cleanlab_tlm.errors.HTTPBadRequestError",
    "كلينلاب_تلم_يرورس_اوث_خطأ": "cleanlab_tlm.errors.AuthError",
    "كلينلاب_تلم_يرورس_تلم_باد_ريكويست_خطأ": "cleanlab_tlm.errors.TlmBadRequestError",
    "كلينلاب_تلم_يرورس_تلم_بارتيال_سوكسيس_خطأ": "cleanlab_tlm.errors.TlmPartialSuccessError",
    "كلينلاب_تلم_يرورس_تلم_سيرفير_خطأ": "cleanlab_tlm.errors.TlmServerError",
    "كلينلاب_تلم_يرورس_تلم_نوت_كاليبراتيد_خطأ": "cleanlab_tlm.errors.TlmNotCalibratedError",
    "كلينلاب_تلم_يرورس_فاليداتيون_خطأ": "cleanlab_tlm.errors.ValidationError",
    "كلينلاب_تلم_يرورس_معدل_حد_خطأ": "cleanlab_tlm.errors.RateLimitError",
    "كلينلاب_تلم_يرورس_ميسينج_ابي_مفتاح_خطأ": "cleanlab_tlm.errors.MissingApiKeyError",
    "كلينلاب_تلم_يرورس_هاندليد_خطأ": "cleanlab_tlm.errors.HandledError",
    "كلينلاب_تلم_يرورس_ينفاليد_بروجيكت_كونفيجوراتيون_خطأ": "cleanlab_tlm.errors.InvalidProjectConfigurationError",
    "كلينلاب_تلم_ينتيرنال_أساس_أساس_TLM": "cleanlab_tlm.internal.base.BaseTLM",
    "كلينلاب_تلم_ينتيرنال_أساس_أساس_TLM_جلب_موديل_اسم": "cleanlab_tlm.internal.base.BaseTLM.get_model_name",
    "كلينلاب_تلم_ينتيرنال_أساس_هل_نوتيبوك": "cleanlab_tlm.internal.base.is_notebook",
    "كلينلاب_تلم_ينتيرنال_أنواع_تاسك": "cleanlab_tlm.internal.types.Task",
    "كلينلاب_تلم_ينتيرنال_ابي_ابي_بول_بروجريس": "cleanlab_tlm.internal.api.api.poll_progress",
    "كلينلاب_تلم_ينتيرنال_ابي_ابي_تلم_إعادة_محاولة": "cleanlab_tlm.internal.api.api.tlm_retry",
    "كلينلاب_تلم_ينتيرنال_ابي_ابي_هاندل_ابي_خطأ": "cleanlab_tlm.internal.api.api.handle_api_error",
    "كلينلاب_تلم_ينتيرنال_ابي_ابي_هاندل_ابي_خطأ_فروم_جسون": "cleanlab_tlm.internal.api.api.handle_api_error_from_json",
    "كلينلاب_تلم_ينتيرنال_ابي_ابي_هاندل_ابي_مفتاح_خطأ_فروم_ريسب": "cleanlab_tlm.internal.api.api.handle_api_key_error_from_resp",
    "كلينلاب_تلم_ينتيرنال_ابي_ابي_هاندل_تلم_ابي_خطأ_فروم_ريسب": "cleanlab_tlm.internal.api.api.handle_tlm_api_error_from_resp",
    "كلينلاب_تلم_ينتيرنال_ابي_ابي_هاندل_تلم_كلينت_خطأ_فروم_ريسب": "cleanlab_tlm.internal.api.api.handle_tlm_client_error_from_resp",
    "كلينلاب_تلم_ينتيرنال_ابي_ابي_هاندل_معدل_حد_خطأ_فروم_ريسب": "cleanlab_tlm.internal.api.api.handle_rate_limit_error_from_resp",
    "كلينلاب_تلم_ينتيرنال_ابي_ابي_هاندل_هتب_باد_ريكويست_خطأ_فروم_ريسب": "cleanlab_tlm.internal.api.api.handle_http_bad_request_error_from_resp",
    "كلينلاب_تلم_ينتيرنال_استثناء_هاندلينج_هاندل_تلم_يكسيبتيونس": "cleanlab_tlm.internal.exception_handling.handle_tlm_exceptions",
    "كلينلاب_تلم_ينتيرنال_فاليداتيون_بروسيس_اند_فاليدات_كوارجس_كونسترين_اوتبوتس": "cleanlab_tlm.internal.validation.process_and_validate_kwargs_constrain_outputs",
    "كلينلاب_تلم_ينتيرنال_فاليداتيون_تلم_برومبت_بروسيس_اند_فاليدات_كوارجس": "cleanlab_tlm.internal.validation.tlm_prompt_process_and_validate_kwargs",
    "كلينلاب_تلم_ينتيرنال_فاليداتيون_تلم_سكور_بروسيس_ريسبونس_اند_كوارجس": "cleanlab_tlm.internal.validation.tlm_score_process_response_and_kwargs",
    "كلينلاب_تلم_ينتيرنال_فاليداتيون_تلم_يكسبلاناتيون_فورمات_تروستورثي_راج_نتيجة": "cleanlab_tlm.internal.validation.tlm_explanation_format_trustworthy_rag_result",
    "كلينلاب_تلم_ينتيرنال_فاليداتيون_تلم_يكسبلاناتيون_فورمات_تلم_نتيجة": "cleanlab_tlm.internal.validation.tlm_explanation_format_tlm_result",
    "كلينلاب_تلم_ينتيرنال_فاليداتيون_جلب_تلم_ليت_ريسبونس_خيارات": "cleanlab_tlm.internal.validation.get_tlm_lite_response_options",
    "كلينلاب_تلم_ينتيرنال_فاليداتيون_فاليدات_تسجيل": "cleanlab_tlm.internal.validation.validate_logging",
    "كلينلاب_تلم_ينتيرنال_فاليداتيون_فاليدات_تلم_برومبت": "cleanlab_tlm.internal.validation.validate_tlm_prompt",
    "كلينلاب_تلم_ينتيرنال_فاليداتيون_فاليدات_تلم_برومبت_ريسبونس": "cleanlab_tlm.internal.validation.validate_tlm_prompt_response",
    "كلينلاب_تلم_ينتيرنال_فاليداتيون_فاليدات_تلم_خيارات": "cleanlab_tlm.internal.validation.validate_tlm_options",
    "كلينلاب_تلم_ينتيرنال_فاليداتيون_فاليدات_تلم_ليت_سكور_خيارات": "cleanlab_tlm.internal.validation.validate_tlm_lite_score_options",
    "كلينلاب_تلم_ينتيرنال_فاليداتيون_فاليدات_راج_ينبوتس": "cleanlab_tlm.internal.validation.validate_rag_inputs",
    "كلينلاب_تلم_ينتيرنال_كونكورينسي_تلم_معدل_هاندلير": "cleanlab_tlm.internal.concurrency.TlmRateHandler",
}

CLEANLAB_TLM_CONSTS = {
    "كلينلاب_تلم_تلم_TYPE_تشيكينج": "cleanlab_tlm.tlm.TYPE_CHECKING",
    "كلينلاب_تلم_وتيلس_بير_فيلد_سكور_وتيلس_TYPE_تشيكينج": "cleanlab_tlm.utils.per_field_score_utils.TYPE_CHECKING",
    "كلينلاب_تلم_وتيلس_تشات_TYPE_تشيكينج": "cleanlab_tlm.utils.chat.TYPE_CHECKING",
    "كلينلاب_تلم_وتيلس_تشات_كومبليتيونس_TYPE_تشيكينج": "cleanlab_tlm.utils.chat_completions.TYPE_CHECKING",
    "كلينلاب_تلم_وتيلس_تلم_كاليبراتيد_TYPE_تشيكينج": "cleanlab_tlm.utils.tlm_calibrated.TYPE_CHECKING",
    "كلينلاب_تلم_وتيلس_راج_TYPE_تشيكينج": "cleanlab_tlm.utils.rag.TYPE_CHECKING",
    "كلينلاب_تلم_وتيلس_ريسبونسيس_TYPE_تشيكينج": "cleanlab_tlm.utils.responses.TYPE_CHECKING",
    "كلينلاب_تلم_وتيلس_فبك_تشات_كومبليتيونس_TYPE_تشيكينج": "cleanlab_tlm.utils.vpc.chat_completions.TYPE_CHECKING",
    "كلينلاب_تلم_يرورس_HTTP_BAD_ريكويست": "cleanlab_tlm.errors.HTTP_BAD_REQUEST",
    "كلينلاب_تلم_يرورس_HTTP_OK": "cleanlab_tlm.errors.HTTP_OK",
    "كلينلاب_تلم_يرورس_HTTP_TOO_MANY_ريكويستس": "cleanlab_tlm.errors.HTTP_TOO_MANY_REQUESTS",
    "كلينلاب_تلم_يرورس_HTTP_سيرفيك_ونافيلابل": "cleanlab_tlm.errors.HTTP_SERVICE_UNAVAILABLE",
    "كلينلاب_تلم_يرورس_HTTP_وناوثوريزيد": "cleanlab_tlm.errors.HTTP_UNAUTHORIZED",
    "كلينلاب_تلم_يرورس_HTTP_ونبروسيسابل_ينتيتي": "cleanlab_tlm.errors.HTTP_UNPROCESSABLE_ENTITY",
    "كلينلاب_تلم_ينتيرنال_أساس_TYPE_تشيكينج": "cleanlab_tlm.internal.base.TYPE_CHECKING",
    "كلينلاب_تلم_ينتيرنال_أنواع_تاسك_CODE_جينيراتيون": "cleanlab_tlm.internal.types.Task.CODE_GENERATION",
    "كلينلاب_تلم_ينتيرنال_أنواع_تاسك_افتراضي": "cleanlab_tlm.internal.types.Task.DEFAULT",
    "كلينلاب_تلم_ينتيرنال_أنواع_تاسك_كلاسيفيكاتيون": "cleanlab_tlm.internal.types.Task.CLASSIFICATION",
    "كلينلاب_تلم_ينتيرنال_ابي_ابي_HTTP_BAD_ريكويست": "cleanlab_tlm.internal.api.api.HTTP_BAD_REQUEST",
    "كلينلاب_تلم_ينتيرنال_ابي_ابي_HTTP_OK": "cleanlab_tlm.internal.api.api.HTTP_OK",
    "كلينلاب_تلم_ينتيرنال_ابي_ابي_HTTP_TOO_MANY_ريكويستس": "cleanlab_tlm.internal.api.api.HTTP_TOO_MANY_REQUESTS",
    "كلينلاب_تلم_ينتيرنال_ابي_ابي_HTTP_وناوثوريزيد": "cleanlab_tlm.internal.api.api.HTTP_UNAUTHORIZED",
    "كلينلاب_تلم_ينتيرنال_ابي_ابي_HTTP_ونبروسيسابل_ينتيتي": "cleanlab_tlm.internal.api.api.HTTP_UNPROCESSABLE_ENTITY",
    "كلينلاب_تلم_ينتيرنال_ابي_ابي_TYPE_تشيكينج": "cleanlab_tlm.internal.api.api.TYPE_CHECKING",
    "كلينلاب_تلم_ينتيرنال_استثناء_هاندلينج_RAG_SCORE_ريسبونس_TYPE": "cleanlab_tlm.internal.exception_handling.RAG_SCORE_RESPONSE_TYPE",
    "كلينلاب_تلم_ينتيرنال_استثناء_هاندلينج_RAG_جينيرات_ريسبونس_TYPE": "cleanlab_tlm.internal.exception_handling.RAG_GENERATE_RESPONSE_TYPE",
    "كلينلاب_تلم_ينتيرنال_استثناء_هاندلينج_TYPE_تشيكينج": "cleanlab_tlm.internal.exception_handling.TYPE_CHECKING",
    "كلينلاب_تلم_ينتيرنال_راج_TYPE_تشيكينج": "cleanlab_tlm.internal.rag.TYPE_CHECKING",
    "كلينلاب_تلم_ينتيرنال_فاليداتيون_SKIP_فاليدات_TLM_خيارات": "cleanlab_tlm.internal.validation.SKIP_VALIDATE_TLM_OPTIONS",
    "كلينلاب_تلم_ينتيرنال_فاليداتيون_TYPE_تشيكينج": "cleanlab_tlm.internal.validation.TYPE_CHECKING",
    "كلينلاب_تلم_ينتيرنال_كونكورينسي_HTTP_سيرفيك_ونافيلابل": "cleanlab_tlm.internal.concurrency.HTTP_SERVICE_UNAVAILABLE",
    "كلينلاب_تلم_ينتيرنال_كونكورينسي_تلم_معدل_هاندلير_MAX_كونكورينت_ريكويستس": "cleanlab_tlm.internal.concurrency.TlmRateHandler.MAX_CONCURRENT_REQUESTS",
    "كلينلاب_تلم_ينتيرنال_كونكورينسي_تلم_معدل_هاندلير_SLOW_START_ينكريس_عامل": "cleanlab_tlm.internal.concurrency.TlmRateHandler.SLOW_START_INCREASE_FACTOR",
    "كلينلاب_تلم_ينتيرنال_كونكورينسي_تلم_معدل_هاندلير_اديتيف_ينكريمينت": "cleanlab_tlm.internal.concurrency.TlmRateHandler.ADDITIVE_INCREMENT",
    "كلينلاب_تلم_ينتيرنال_كونكورينسي_تلم_معدل_هاندلير_افتراضي_SLOW_START_ثريشولد": "cleanlab_tlm.internal.concurrency.TlmRateHandler.DEFAULT_SLOW_START_THRESHOLD",
    "كلينلاب_تلم_ينتيرنال_كونكورينسي_تلم_معدل_هاندلير_افتراضي_كونجيستيون_نافذة": "cleanlab_tlm.internal.concurrency.TlmRateHandler.DEFAULT_CONGESTION_WINDOW",
    "كلينلاب_تلم_ينتيرنال_كونكورينسي_تلم_معدل_هاندلير_مولتيبليكاتيف_ديكريس_عامل": "cleanlab_tlm.internal.concurrency.TlmRateHandler.MULTIPLICATIVE_DECREASE_FACTOR",
}

IMPORT_MODULES = ['cleanlab_tlm', 'cleanlab_tlm.errors', 'cleanlab_tlm.internal.api.api', 'cleanlab_tlm.internal.base', 'cleanlab_tlm.internal.concurrency', 'cleanlab_tlm.internal.exception_handling', 'cleanlab_tlm.internal.rag', 'cleanlab_tlm.internal.types', 'cleanlab_tlm.internal.validation', 'cleanlab_tlm.tlm', 'cleanlab_tlm.utils.chat', 'cleanlab_tlm.utils.chat_completions', 'cleanlab_tlm.utils.config', 'cleanlab_tlm.utils.per_field_score_utils', 'cleanlab_tlm.utils.rag', 'cleanlab_tlm.utils.responses', 'cleanlab_tlm.utils.tlm_calibrated', 'cleanlab_tlm.utils.tlm_lite', 'cleanlab_tlm.utils.vpc.chat_completions', 'cleanlab_tlm.utils.vpc.tlm']
IMPORT_CHECK = r"(?<![\w.])(?:cleanlab_tlm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLEANLAB_TLM_HELP = [
    "# cleanlab_tlm - مكتبة cleanlab_tlm للغة APL",
]

_CLEANLAB_TLM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cleanlab_tlm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLEANLAB_TLM_CONSTS:
        return CLEANLAB_TLM_CONSTS[word]
    if word in CLEANLAB_TLM_FUNCS:
        return CLEANLAB_TLM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLEANLAB_TLM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLEANLAB_TLM_TOKEN.sub(_cleanlab_tlm_replace, text)
