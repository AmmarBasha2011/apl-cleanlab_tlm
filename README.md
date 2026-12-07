# مكتبة cleanlab_tlm للغة APL

مكتبة cleanlab_tlm للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cleanlab_tlm`.

## التثبيت

```
عمار مكتبة تحميل cleanlab_tlm
```

أو من داخل مشروعك:

```apl
استورد cleanlab_tlm
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cleanlab_tlm`، فلازم تكون متسطبة:

```
pip install cleanlab-tlm
```

## الكلمات اللي بتضيفها

**133 عنصراً عربياً** (الدوال: 96، الثوابت: 37).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كلينلاب_تلم_تلم_TLM` | `cleanlab_tlm.tlm.TLM` | دالة |
| `كلينلاب_تلم_تلم_TLM_برومبت` | `cleanlab_tlm.tlm.TLM.prompt` | دالة |
| `كلينلاب_تلم_تلم_TLM_برومبت_اسينك` | `cleanlab_tlm.tlm.TLM.prompt_async` | دالة |
| `كلينلاب_تلم_تلم_TLM_تري_برومبت` | `cleanlab_tlm.tlm.TLM.try_prompt` | دالة |
| `كلينلاب_تلم_تلم_TLM_تري_جلب_تروستورثينيس_سكور` | `cleanlab_tlm.tlm.TLM.try_get_trustworthiness_score` | دالة |
| `كلينلاب_تلم_تلم_TLM_جلب_تروستورثينيس_سكور` | `cleanlab_tlm.tlm.TLM.get_trustworthiness_score` | دالة |
| `كلينلاب_تلم_تلم_TLM_جلب_تروستورثينيس_سكور_اسينك` | `cleanlab_tlm.tlm.TLM.get_trustworthiness_score_async` | دالة |
| `كلينلاب_تلم_تلم_TLM_جلب_يكسبلاناتيون` | `cleanlab_tlm.tlm.TLM.get_explanation` | دالة |
| `كلينلاب_تلم_تلم_TLM_جلب_يكسبلاناتيون_اسينك` | `cleanlab_tlm.tlm.TLM.get_explanation_async` | دالة |
| `كلينلاب_تلم_تلم_TLM_خيارات` | `cleanlab_tlm.tlm.TLMOptions` | دالة |
| `كلينلاب_تلم_تلم_TLM_ريسبونس` | `cleanlab_tlm.tlm.TLMResponse` | دالة |
| `كلينلاب_تلم_تلم_TLM_سكور` | `cleanlab_tlm.tlm.TLMScore` | دالة |
| `كلينلاب_تلم_وتيلس_إعداد_جلب_افتراضي_أقصى_توكينس` | `cleanlab_tlm.utils.config.get_default_max_tokens` | دالة |
| `كلينلاب_تلم_وتيلس_إعداد_جلب_افتراضي_كواليتي_بريسيت` | `cleanlab_tlm.utils.config.get_default_quality_preset` | دالة |
| `كلينلاب_تلم_وتيلس_إعداد_جلب_افتراضي_كونتيكست_حد` | `cleanlab_tlm.utils.config.get_default_context_limit` | دالة |
| `كلينلاب_تلم_وتيلس_إعداد_جلب_افتراضي_موديل` | `cleanlab_tlm.utils.config.get_default_model` | دالة |
| `كلينلاب_تلم_وتيلس_تشات_فورم_برومبت_نص` | `cleanlab_tlm.utils.chat.form_prompt_string` | دالة |
| `كلينلاب_تلم_وتيلس_تشات_فورم_ريسبونس_نص_تشات_كومبليتيونس` | `cleanlab_tlm.utils.chat.form_response_string_chat_completions` | دالة |
| `كلينلاب_تلم_وتيلس_تشات_فورم_ريسبونس_نص_تشات_كومبليتيونس_ابي` | `cleanlab_tlm.utils.chat.form_response_string_chat_completions_api` | دالة |
| `كلينلاب_تلم_وتيلس_تشات_فورم_ريسبونس_نص_ريسبونسيس_ابي` | `cleanlab_tlm.utils.chat.form_response_string_responses_api` | دالة |
| `كلينلاب_تلم_وتيلس_تشات_كومبليتيونس_TLM_تشات_كومبليتيون` | `cleanlab_tlm.utils.chat_completions.TLMChatCompletion` | دالة |
| `كلينلاب_تلم_وتيلس_تشات_كومبليتيونس_TLM_تشات_كومبليتيون_جلب_ونتروستورثي_فيلدس` | `cleanlab_tlm.utils.chat_completions.TLMChatCompletion.get_untrustworthy_fields` | دالة |
| `كلينلاب_تلم_وتيلس_تشات_كومبليتيونس_TLM_تشات_كومبليتيون_جلب_يكسبلاناتيون` | `cleanlab_tlm.utils.chat_completions.TLMChatCompletion.get_explanation` | دالة |
| `كلينلاب_تلم_وتيلس_تشات_كومبليتيونس_TLM_تشات_كومبليتيون_سكور` | `cleanlab_tlm.utils.chat_completions.TLMChatCompletion.score` | دالة |
| `كلينلاب_تلم_وتيلس_تشات_كومبليتيونس_TLM_تشات_كومبليتيون_سكور_اسينك` | `cleanlab_tlm.utils.chat_completions.TLMChatCompletion.score_async` | دالة |
| `كلينلاب_تلم_وتيلس_تلم_كاليبراتيد_TLM_ريسبونس_ويث_كاليبراتيون` | `cleanlab_tlm.utils.tlm_calibrated.TLMResponseWithCalibration` | دالة |
| `كلينلاب_تلم_وتيلس_تلم_كاليبراتيد_TLM_سكور_ويث_كاليبراتيون` | `cleanlab_tlm.utils.tlm_calibrated.TLMScoreWithCalibration` | دالة |
| `كلينلاب_تلم_وتيلس_تلم_كاليبراتيد_TLM_كاليبراتيد` | `cleanlab_tlm.utils.tlm_calibrated.TLMCalibrated` | دالة |
| `كلينلاب_تلم_وتيلس_تلم_كاليبراتيد_TLM_كاليبراتيد_برومبت` | `cleanlab_tlm.utils.tlm_calibrated.TLMCalibrated.prompt` | دالة |
| `كلينلاب_تلم_وتيلس_تلم_كاليبراتيد_TLM_كاليبراتيد_جلب_تروستورثينيس_سكور` | `cleanlab_tlm.utils.tlm_calibrated.TLMCalibrated.get_trustworthiness_score` | دالة |
| `كلينلاب_تلم_وتيلس_تلم_كاليبراتيد_TLM_كاليبراتيد_فيت` | `cleanlab_tlm.utils.tlm_calibrated.TLMCalibrated.fit` | دالة |
| `كلينلاب_تلم_وتيلس_تلم_كاليبراتيد_حمّل_تلم_كاليبراتيد_حالة` | `cleanlab_tlm.utils.tlm_calibrated.load_tlm_calibrated_state` | دالة |
| `كلينلاب_تلم_وتيلس_تلم_كاليبراتيد_ساف_تلم_كاليبراتيد_حالة` | `cleanlab_tlm.utils.tlm_calibrated.save_tlm_calibrated_state` | دالة |
| `كلينلاب_تلم_وتيلس_تلم_ليت_TLM_ليت` | `cleanlab_tlm.utils.tlm_lite.TLMLite` | دالة |
| `كلينلاب_تلم_وتيلس_تلم_ليت_TLM_ليت_برومبت` | `cleanlab_tlm.utils.tlm_lite.TLMLite.prompt` | دالة |
| `كلينلاب_تلم_وتيلس_تلم_ليت_TLM_ليت_تري_برومبت` | `cleanlab_tlm.utils.tlm_lite.TLMLite.try_prompt` | دالة |
| `كلينلاب_تلم_وتيلس_تلم_ليت_TLM_ليت_جلب_موديل_ناميس` | `cleanlab_tlm.utils.tlm_lite.TLMLite.get_model_names` | دالة |
| `كلينلاب_تلم_وتيلس_راج_تروستورثي_RAG` | `cleanlab_tlm.utils.rag.TrustworthyRAG` | دالة |
| `كلينلاب_تلم_وتيلس_راج_تروستورثي_RAG_جلب_يفالس` | `cleanlab_tlm.utils.rag.TrustworthyRAG.get_evals` | دالة |
| `كلينلاب_تلم_وتيلس_راج_تروستورثي_RAG_جلب_يكسبلاناتيون` | `cleanlab_tlm.utils.rag.TrustworthyRAG.get_explanation` | دالة |
| `كلينلاب_تلم_وتيلس_راج_تروستورثي_RAG_جلب_يكسبلاناتيون_اسينك` | `cleanlab_tlm.utils.rag.TrustworthyRAG.get_explanation_async` | دالة |
| `كلينلاب_تلم_وتيلس_راج_تروستورثي_RAG_جينيرات` | `cleanlab_tlm.utils.rag.TrustworthyRAG.generate` | دالة |
| `كلينلاب_تلم_وتيلس_راج_تروستورثي_RAG_ريسبونس` | `cleanlab_tlm.utils.rag.TrustworthyRAGResponse` | دالة |
| `كلينلاب_تلم_وتيلس_راج_تروستورثي_RAG_سكور` | `cleanlab_tlm.utils.rag.TrustworthyRAG.score` | دالة |
| `كلينلاب_تلم_وتيلس_راج_تروستورثي_RAG_سكور_2` | `cleanlab_tlm.utils.rag.TrustworthyRAGScore` | دالة |
| `كلينلاب_تلم_وتيلس_راج_تروستورثي_RAG_سكور_اسينك` | `cleanlab_tlm.utils.rag.TrustworthyRAG.score_async` | دالة |
| `كلينلاب_تلم_وتيلس_راج_جلب_افتراضي_يفالس` | `cleanlab_tlm.utils.rag.get_default_evals` | دالة |
| `كلينلاب_تلم_وتيلس_راج_يفال` | `cleanlab_tlm.utils.rag.Eval` | دالة |
| `كلينلاب_تلم_وتيلس_راج_يفال_متري` | `cleanlab_tlm.utils.rag.EvalMetric` | دالة |
| `كلينلاب_تلم_وتيلس_ريسبونسيس_TLM_ريسبونسيس` | `cleanlab_tlm.utils.responses.TLMResponses` | دالة |
| `كلينلاب_تلم_وتيلس_ريسبونسيس_TLM_ريسبونسيس_سكور` | `cleanlab_tlm.utils.responses.TLMResponses.score` | دالة |
| `كلينلاب_تلم_وتيلس_فبك_تشات_كومبليتيونس_TLM_تشات_كومبليتيون` | `cleanlab_tlm.utils.vpc.chat_completions.TLMChatCompletion` | دالة |
| `كلينلاب_تلم_وتيلس_فبك_تشات_كومبليتيونس_TLM_تشات_كومبليتيون_جلب_ونتروستورثي_فيلدس` | `cleanlab_tlm.utils.vpc.chat_completions.TLMChatCompletion.get_untrustworthy_fields` | دالة |
| `كلينلاب_تلم_وتيلس_فبك_تشات_كومبليتيونس_TLM_تشات_كومبليتيون_سكور` | `cleanlab_tlm.utils.vpc.chat_completions.TLMChatCompletion.score` | دالة |
| `كلينلاب_تلم_وتيلس_فبك_تلم_فبكتلم_خيارات` | `cleanlab_tlm.utils.vpc.tlm.VPCTLMOptions` | دالة |
| `كلينلاب_تلم_وتيلس_فبك_تلم_موديل_بروفيدير` | `cleanlab_tlm.utils.vpc.tlm.ModelProvider` | دالة |
| `كلينلاب_تلم_يرورس_API_خطأ` | `cleanlab_tlm.errors.APIError` | دالة |
| `كلينلاب_تلم_يرورس_API_مهلة_خطأ` | `cleanlab_tlm.errors.APITimeoutError` | دالة |
| `كلينلاب_تلم_يرورس_HTTP_باد_ريكويست_خطأ` | `cleanlab_tlm.errors.HTTPBadRequestError` | دالة |
| `كلينلاب_تلم_يرورس_اوث_خطأ` | `cleanlab_tlm.errors.AuthError` | دالة |
| `كلينلاب_تلم_يرورس_تلم_باد_ريكويست_خطأ` | `cleanlab_tlm.errors.TlmBadRequestError` | دالة |
| `كلينلاب_تلم_يرورس_تلم_بارتيال_سوكسيس_خطأ` | `cleanlab_tlm.errors.TlmPartialSuccessError` | دالة |
| `كلينلاب_تلم_يرورس_تلم_سيرفير_خطأ` | `cleanlab_tlm.errors.TlmServerError` | دالة |
| `كلينلاب_تلم_يرورس_تلم_نوت_كاليبراتيد_خطأ` | `cleanlab_tlm.errors.TlmNotCalibratedError` | دالة |
| `كلينلاب_تلم_يرورس_فاليداتيون_خطأ` | `cleanlab_tlm.errors.ValidationError` | دالة |
| `كلينلاب_تلم_يرورس_معدل_حد_خطأ` | `cleanlab_tlm.errors.RateLimitError` | دالة |
| `كلينلاب_تلم_يرورس_ميسينج_ابي_مفتاح_خطأ` | `cleanlab_tlm.errors.MissingApiKeyError` | دالة |
| `كلينلاب_تلم_يرورس_هاندليد_خطأ` | `cleanlab_tlm.errors.HandledError` | دالة |
| `كلينلاب_تلم_يرورس_ينفاليد_بروجيكت_كونفيجوراتيون_خطأ` | `cleanlab_tlm.errors.InvalidProjectConfigurationError` | دالة |
| `كلينلاب_تلم_ينتيرنال_أساس_أساس_TLM` | `cleanlab_tlm.internal.base.BaseTLM` | دالة |
| `كلينلاب_تلم_ينتيرنال_أساس_أساس_TLM_جلب_موديل_اسم` | `cleanlab_tlm.internal.base.BaseTLM.get_model_name` | دالة |
| `كلينلاب_تلم_ينتيرنال_أساس_هل_نوتيبوك` | `cleanlab_tlm.internal.base.is_notebook` | دالة |
| `كلينلاب_تلم_ينتيرنال_أنواع_تاسك` | `cleanlab_tlm.internal.types.Task` | دالة |
| `كلينلاب_تلم_ينتيرنال_ابي_ابي_بول_بروجريس` | `cleanlab_tlm.internal.api.api.poll_progress` | دالة |
| `كلينلاب_تلم_ينتيرنال_ابي_ابي_تلم_إعادة_محاولة` | `cleanlab_tlm.internal.api.api.tlm_retry` | دالة |
| `كلينلاب_تلم_ينتيرنال_ابي_ابي_هاندل_ابي_خطأ` | `cleanlab_tlm.internal.api.api.handle_api_error` | دالة |
| `كلينلاب_تلم_ينتيرنال_ابي_ابي_هاندل_ابي_خطأ_فروم_جسون` | `cleanlab_tlm.internal.api.api.handle_api_error_from_json` | دالة |
| `كلينلاب_تلم_ينتيرنال_ابي_ابي_هاندل_ابي_مفتاح_خطأ_فروم_ريسب` | `cleanlab_tlm.internal.api.api.handle_api_key_error_from_resp` | دالة |
| `كلينلاب_تلم_ينتيرنال_ابي_ابي_هاندل_تلم_ابي_خطأ_فروم_ريسب` | `cleanlab_tlm.internal.api.api.handle_tlm_api_error_from_resp` | دالة |
| `كلينلاب_تلم_ينتيرنال_ابي_ابي_هاندل_تلم_كلينت_خطأ_فروم_ريسب` | `cleanlab_tlm.internal.api.api.handle_tlm_client_error_from_resp` | دالة |
| `كلينلاب_تلم_ينتيرنال_ابي_ابي_هاندل_معدل_حد_خطأ_فروم_ريسب` | `cleanlab_tlm.internal.api.api.handle_rate_limit_error_from_resp` | دالة |
| `كلينلاب_تلم_ينتيرنال_ابي_ابي_هاندل_هتب_باد_ريكويست_خطأ_فروم_ريسب` | `cleanlab_tlm.internal.api.api.handle_http_bad_request_error_from_resp` | دالة |
| `كلينلاب_تلم_ينتيرنال_استثناء_هاندلينج_هاندل_تلم_يكسيبتيونس` | `cleanlab_tlm.internal.exception_handling.handle_tlm_exceptions` | دالة |
| `كلينلاب_تلم_ينتيرنال_فاليداتيون_بروسيس_اند_فاليدات_كوارجس_كونسترين_اوتبوتس` | `cleanlab_tlm.internal.validation.process_and_validate_kwargs_constrain_outputs` | دالة |
| `كلينلاب_تلم_ينتيرنال_فاليداتيون_تلم_برومبت_بروسيس_اند_فاليدات_كوارجس` | `cleanlab_tlm.internal.validation.tlm_prompt_process_and_validate_kwargs` | دالة |
| `كلينلاب_تلم_ينتيرنال_فاليداتيون_تلم_سكور_بروسيس_ريسبونس_اند_كوارجس` | `cleanlab_tlm.internal.validation.tlm_score_process_response_and_kwargs` | دالة |
| `كلينلاب_تلم_ينتيرنال_فاليداتيون_تلم_يكسبلاناتيون_فورمات_تروستورثي_راج_نتيجة` | `cleanlab_tlm.internal.validation.tlm_explanation_format_trustworthy_rag_result` | دالة |
| `كلينلاب_تلم_ينتيرنال_فاليداتيون_تلم_يكسبلاناتيون_فورمات_تلم_نتيجة` | `cleanlab_tlm.internal.validation.tlm_explanation_format_tlm_result` | دالة |
| `كلينلاب_تلم_ينتيرنال_فاليداتيون_جلب_تلم_ليت_ريسبونس_خيارات` | `cleanlab_tlm.internal.validation.get_tlm_lite_response_options` | دالة |
| `كلينلاب_تلم_ينتيرنال_فاليداتيون_فاليدات_تسجيل` | `cleanlab_tlm.internal.validation.validate_logging` | دالة |
| `كلينلاب_تلم_ينتيرنال_فاليداتيون_فاليدات_تلم_برومبت` | `cleanlab_tlm.internal.validation.validate_tlm_prompt` | دالة |
| `كلينلاب_تلم_ينتيرنال_فاليداتيون_فاليدات_تلم_برومبت_ريسبونس` | `cleanlab_tlm.internal.validation.validate_tlm_prompt_response` | دالة |
| `كلينلاب_تلم_ينتيرنال_فاليداتيون_فاليدات_تلم_خيارات` | `cleanlab_tlm.internal.validation.validate_tlm_options` | دالة |
| `كلينلاب_تلم_ينتيرنال_فاليداتيون_فاليدات_تلم_ليت_سكور_خيارات` | `cleanlab_tlm.internal.validation.validate_tlm_lite_score_options` | دالة |
| `كلينلاب_تلم_ينتيرنال_فاليداتيون_فاليدات_راج_ينبوتس` | `cleanlab_tlm.internal.validation.validate_rag_inputs` | دالة |
| `كلينلاب_تلم_ينتيرنال_كونكورينسي_تلم_معدل_هاندلير` | `cleanlab_tlm.internal.concurrency.TlmRateHandler` | دالة |
| `كلينلاب_تلم_تلم_TYPE_تشيكينج` | `cleanlab_tlm.tlm.TYPE_CHECKING` | ثابت |
| `كلينلاب_تلم_وتيلس_بير_فيلد_سكور_وتيلس_TYPE_تشيكينج` | `cleanlab_tlm.utils.per_field_score_utils.TYPE_CHECKING` | ثابت |
| `كلينلاب_تلم_وتيلس_تشات_TYPE_تشيكينج` | `cleanlab_tlm.utils.chat.TYPE_CHECKING` | ثابت |
| `كلينلاب_تلم_وتيلس_تشات_كومبليتيونس_TYPE_تشيكينج` | `cleanlab_tlm.utils.chat_completions.TYPE_CHECKING` | ثابت |
| `كلينلاب_تلم_وتيلس_تلم_كاليبراتيد_TYPE_تشيكينج` | `cleanlab_tlm.utils.tlm_calibrated.TYPE_CHECKING` | ثابت |
| `كلينلاب_تلم_وتيلس_راج_TYPE_تشيكينج` | `cleanlab_tlm.utils.rag.TYPE_CHECKING` | ثابت |
| `كلينلاب_تلم_وتيلس_ريسبونسيس_TYPE_تشيكينج` | `cleanlab_tlm.utils.responses.TYPE_CHECKING` | ثابت |
| `كلينلاب_تلم_وتيلس_فبك_تشات_كومبليتيونس_TYPE_تشيكينج` | `cleanlab_tlm.utils.vpc.chat_completions.TYPE_CHECKING` | ثابت |
| `كلينلاب_تلم_يرورس_HTTP_BAD_ريكويست` | `cleanlab_tlm.errors.HTTP_BAD_REQUEST` | ثابت |
| `كلينلاب_تلم_يرورس_HTTP_OK` | `cleanlab_tlm.errors.HTTP_OK` | ثابت |
| `كلينلاب_تلم_يرورس_HTTP_TOO_MANY_ريكويستس` | `cleanlab_tlm.errors.HTTP_TOO_MANY_REQUESTS` | ثابت |
| `كلينلاب_تلم_يرورس_HTTP_سيرفيك_ونافيلابل` | `cleanlab_tlm.errors.HTTP_SERVICE_UNAVAILABLE` | ثابت |
| `كلينلاب_تلم_يرورس_HTTP_وناوثوريزيد` | `cleanlab_tlm.errors.HTTP_UNAUTHORIZED` | ثابت |
| `كلينلاب_تلم_يرورس_HTTP_ونبروسيسابل_ينتيتي` | `cleanlab_tlm.errors.HTTP_UNPROCESSABLE_ENTITY` | ثابت |
| `كلينلاب_تلم_ينتيرنال_أساس_TYPE_تشيكينج` | `cleanlab_tlm.internal.base.TYPE_CHECKING` | ثابت |
| `كلينلاب_تلم_ينتيرنال_أنواع_تاسك_CODE_جينيراتيون` | `cleanlab_tlm.internal.types.Task.CODE_GENERATION` | ثابت |
| `كلينلاب_تلم_ينتيرنال_أنواع_تاسك_افتراضي` | `cleanlab_tlm.internal.types.Task.DEFAULT` | ثابت |
| `كلينلاب_تلم_ينتيرنال_أنواع_تاسك_كلاسيفيكاتيون` | `cleanlab_tlm.internal.types.Task.CLASSIFICATION` | ثابت |
| `كلينلاب_تلم_ينتيرنال_ابي_ابي_HTTP_BAD_ريكويست` | `cleanlab_tlm.internal.api.api.HTTP_BAD_REQUEST` | ثابت |
| `كلينلاب_تلم_ينتيرنال_ابي_ابي_HTTP_OK` | `cleanlab_tlm.internal.api.api.HTTP_OK` | ثابت |
| `كلينلاب_تلم_ينتيرنال_ابي_ابي_HTTP_TOO_MANY_ريكويستس` | `cleanlab_tlm.internal.api.api.HTTP_TOO_MANY_REQUESTS` | ثابت |
| `كلينلاب_تلم_ينتيرنال_ابي_ابي_HTTP_وناوثوريزيد` | `cleanlab_tlm.internal.api.api.HTTP_UNAUTHORIZED` | ثابت |
| `كلينلاب_تلم_ينتيرنال_ابي_ابي_HTTP_ونبروسيسابل_ينتيتي` | `cleanlab_tlm.internal.api.api.HTTP_UNPROCESSABLE_ENTITY` | ثابت |
| `كلينلاب_تلم_ينتيرنال_ابي_ابي_TYPE_تشيكينج` | `cleanlab_tlm.internal.api.api.TYPE_CHECKING` | ثابت |
| `كلينلاب_تلم_ينتيرنال_استثناء_هاندلينج_RAG_SCORE_ريسبونس_TYPE` | `cleanlab_tlm.internal.exception_handling.RAG_SCORE_RESPONSE_TYPE` | ثابت |
| `كلينلاب_تلم_ينتيرنال_استثناء_هاندلينج_RAG_جينيرات_ريسبونس_TYPE` | `cleanlab_tlm.internal.exception_handling.RAG_GENERATE_RESPONSE_TYPE` | ثابت |
| `كلينلاب_تلم_ينتيرنال_استثناء_هاندلينج_TYPE_تشيكينج` | `cleanlab_tlm.internal.exception_handling.TYPE_CHECKING` | ثابت |
| `كلينلاب_تلم_ينتيرنال_راج_TYPE_تشيكينج` | `cleanlab_tlm.internal.rag.TYPE_CHECKING` | ثابت |
| `كلينلاب_تلم_ينتيرنال_فاليداتيون_SKIP_فاليدات_TLM_خيارات` | `cleanlab_tlm.internal.validation.SKIP_VALIDATE_TLM_OPTIONS` | ثابت |
| `كلينلاب_تلم_ينتيرنال_فاليداتيون_TYPE_تشيكينج` | `cleanlab_tlm.internal.validation.TYPE_CHECKING` | ثابت |
| `كلينلاب_تلم_ينتيرنال_كونكورينسي_HTTP_سيرفيك_ونافيلابل` | `cleanlab_tlm.internal.concurrency.HTTP_SERVICE_UNAVAILABLE` | ثابت |
| `كلينلاب_تلم_ينتيرنال_كونكورينسي_تلم_معدل_هاندلير_MAX_كونكورينت_ريكويستس` | `cleanlab_tlm.internal.concurrency.TlmRateHandler.MAX_CONCURRENT_REQUESTS` | ثابت |
| `كلينلاب_تلم_ينتيرنال_كونكورينسي_تلم_معدل_هاندلير_SLOW_START_ينكريس_عامل` | `cleanlab_tlm.internal.concurrency.TlmRateHandler.SLOW_START_INCREASE_FACTOR` | ثابت |
| `كلينلاب_تلم_ينتيرنال_كونكورينسي_تلم_معدل_هاندلير_اديتيف_ينكريمينت` | `cleanlab_tlm.internal.concurrency.TlmRateHandler.ADDITIVE_INCREMENT` | ثابت |
| `كلينلاب_تلم_ينتيرنال_كونكورينسي_تلم_معدل_هاندلير_افتراضي_SLOW_START_ثريشولد` | `cleanlab_tlm.internal.concurrency.TlmRateHandler.DEFAULT_SLOW_START_THRESHOLD` | ثابت |
| `كلينلاب_تلم_ينتيرنال_كونكورينسي_تلم_معدل_هاندلير_افتراضي_كونجيستيون_نافذة` | `cleanlab_tlm.internal.concurrency.TlmRateHandler.DEFAULT_CONGESTION_WINDOW` | ثابت |
| `كلينلاب_تلم_ينتيرنال_كونكورينسي_تلم_معدل_هاندلير_مولتيبليكاتيف_ديكريس_عامل` | `cleanlab_tlm.internal.concurrency.TlmRateHandler.MULTIPLICATIVE_DECREASE_FACTOR` | ثابت |
