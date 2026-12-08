"""مولّد تلقائياً — مكتبة nacos_maintainer_sdk_python لـ APL.

مكتبة maintainer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية maintainer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NACOS_MAINTAINER_SDK_PYTHON_FUNCS = {
    "مينتينير_ترانسبورت_اوث_كلينت_اوث_كلينت": "maintainer.transport.auth_client.AuthClient",
    "مينتينير_ترانسبورت_اوث_كلينت_اوث_كلينت_جلب_اكسيس_توكين": "maintainer.transport.auth_client.AuthClient.get_access_token",
    "مينتينير_ترانسبورت_كلينت_هتب_بروكسي_كلينت_هتب_بروكسي": "maintainer.transport.client_http_proxy.ClientHttpProxy",
    "مينتينير_ترانسبورت_كلينت_هتب_بروكسي_كلينت_هتب_بروكسي_جلب_التالي_سيرفير": "maintainer.transport.client_http_proxy.ClientHttpProxy.get_next_server",
    "مينتينير_ترانسبورت_كلينت_هتب_بروكسي_كلينت_هتب_بروكسي_جلب_سيرفير_قائمة": "maintainer.transport.client_http_proxy.ClientHttpProxy.get_server_list",
    "مينتينير_ترانسبورت_كلينت_هتب_بروكسي_كلينت_هتب_بروكسي_ريكويست": "maintainer.transport.client_http_proxy.ClientHttpProxy.request",
    "مينتينير_ترانسبورت_كلينت_هتب_بروكسي_هتب_ريكويست": "maintainer.transport.client_http_proxy.HttpRequest",
    "مينتينير_ترانسبورت_هتب_اجينت_هتب_اجينت": "maintainer.transport.http_agent.HttpAgent",
    "مينتينير_ترانسبورت_هتب_اجينت_هتب_اجينت_ريكويست": "maintainer.transport.http_agent.HttpAgent.request",
    "مينتينير_كومون_اوث_ريكويست_ريساورك": "maintainer.common.auth.RequestResource",
    "مينتينير_كومون_اوث_ريكويست_ريساورك_جلب_جمّع": "maintainer.common.auth.RequestResource.get_group",
    "مينتينير_كومون_اوث_ريكويست_ريساورك_جلب_ريساورك": "maintainer.common.auth.RequestResource.get_resource",
    "مينتينير_كومون_اوث_ريكويست_ريساورك_جلب_ناميسباك": "maintainer.common.auth.RequestResource.get_namespace",
    "مينتينير_كومون_اوث_ريكويست_ريساورك_جلب_نوع": "maintainer.common.auth.RequestResource.get_type",
    "مينتينير_كومون_وتيلس_جلب_كورينت_وقت_ميليس": "maintainer.common.utils.get_current_time_millis",
    "مينتينير_ناكوس_مينتينير_كلينت_ناكوس_مينتينير_كلينت": "maintainer.nacos_maintainer_client.NacosMaintainerClient",
    "مينتينير_ناكوس_مينتينير_كلينت_ناكوس_مينتينير_كلينت_ينيت_سجل": "maintainer.nacos_maintainer_client.NacosMaintainerClient.init_log",
    "مينتينير_ي_موديل_ا_2_ا_اجينت_فيرسيون_ديتيل": "maintainer.ai.model.a2a.AgentVersionDetail",
    "مينتينير_ي_موديل_ا_2_ا_اجينت_كارد_فيرسيون_معلومات": "maintainer.ai.model.a2a.AgentCardVersionInfo",
    "مينتينير_ي_ناكوس_ي_مينتينير_سيرفيك_ناكوس_AI_مينتينير_سيرفيك": "maintainer.ai.nacos_ai_maintainer_service.NacosAIMaintainerService",
    "مينتينير_ي_ناكوس_ي_مينتينير_سيرفيك_ناكوس_AI_مينتينير_سيرفيك_إنشاء_مكب_سيرفير": "maintainer.ai.nacos_ai_maintainer_service.NacosAIMaintainerService.create_mcp_server",
    "مينتينير_ي_ناكوس_ي_مينتينير_سيرفيك_ناكوس_AI_مينتينير_سيرفيك_إنشاء_مكب_سيرفيك": "maintainer.ai.nacos_ai_maintainer_service.NacosAIMaintainerService.create_mcp_service",
    "مينتينير_ي_ناكوس_ي_مينتينير_سيرفيك_ناكوس_AI_مينتينير_سيرفيك_إنشاء_ي_سيرفيك": "maintainer.ai.nacos_ai_maintainer_service.NacosAIMaintainerService.create_ai_service",
    "مينتينير_ي_ناكوس_ي_مينتينير_سيرفيك_ناكوس_AI_مينتينير_سيرفيك_احذف_اجينت": "maintainer.ai.nacos_ai_maintainer_service.NacosAIMaintainerService.delete_agent",
    "مينتينير_ي_ناكوس_ي_مينتينير_سيرفيك_ناكوس_AI_مينتينير_سيرفيك_احذف_مكب_سيرفير": "maintainer.ai.nacos_ai_maintainer_service.NacosAIMaintainerService.delete_mcp_server",
    "مينتينير_ي_ناكوس_ي_مينتينير_سيرفيك_ناكوس_AI_مينتينير_سيرفيك_جلب_اجينت_كارد": "maintainer.ai.nacos_ai_maintainer_service.NacosAIMaintainerService.get_agent_card",
    "مينتينير_ي_ناكوس_ي_مينتينير_سيرفيك_ناكوس_AI_مينتينير_سيرفيك_جلب_مكب_سيرفير_ديتيل": "maintainer.ai.nacos_ai_maintainer_service.NacosAIMaintainerService.get_mcp_server_detail",
    "مينتينير_ي_ناكوس_ي_مينتينير_سيرفيك_ناكوس_AI_مينتينير_سيرفيك_حدّث_اجينت_كارد": "maintainer.ai.nacos_ai_maintainer_service.NacosAIMaintainerService.update_agent_card",
    "مينتينير_ي_ناكوس_ي_مينتينير_سيرفيك_ناكوس_AI_مينتينير_سيرفيك_حدّث_مكب_سيرفير": "maintainer.ai.nacos_ai_maintainer_service.NacosAIMaintainerService.update_mcp_server",
    "مينتينير_ي_ناكوس_ي_مينتينير_سيرفيك_ناكوس_AI_مينتينير_سيرفيك_ريجيستير_اجينت": "maintainer.ai.nacos_ai_maintainer_service.NacosAIMaintainerService.register_agent",
    "مينتينير_ي_ناكوس_ي_مينتينير_سيرفيك_ناكوس_AI_مينتينير_سيرفيك_سيرتش_اجينت_كاردس_حسب_اسم": "maintainer.ai.nacos_ai_maintainer_service.NacosAIMaintainerService.search_agent_cards_by_name",
    "مينتينير_ي_ناكوس_ي_مينتينير_سيرفيك_ناكوس_AI_مينتينير_سيرفيك_سيرتش_مكب_سيرفير": "maintainer.ai.nacos_ai_maintainer_service.NacosAIMaintainerService.search_mcp_server",
    "مينتينير_ي_ناكوس_ي_مينتينير_سيرفيك_ناكوس_AI_مينتينير_سيرفيك_قائمة_اجينت_كاردس_حسب_اسم": "maintainer.ai.nacos_ai_maintainer_service.NacosAIMaintainerService.list_agent_cards_by_name",
    "مينتينير_ي_ناكوس_ي_مينتينير_سيرفيك_ناكوس_AI_مينتينير_سيرفيك_قائمة_كل_فيرسيون_من_اجينت": "maintainer.ai.nacos_ai_maintainer_service.NacosAIMaintainerService.list_all_version_of_agent",
    "مينتينير_ي_ناكوس_ي_مينتينير_سيرفيك_ناكوس_AI_مينتينير_سيرفيك_قائمة_مكب_سيرفيرس": "maintainer.ai.nacos_ai_maintainer_service.NacosAIMaintainerService.list_mcp_servers",
}

NACOS_MAINTAINER_SDK_PYTHON_CONSTS = {
    "مينتينير_ترانسبورت_كلينت_هتب_بروكسي_سيرفير_ERROR": "maintainer.transport.client_http_proxy.SERVER_ERROR",
    "مينتينير_ترانسبورت_كلينت_هتب_بروكسي_ينفاليد_PARAM": "maintainer.transport.client_http_proxy.INVALID_PARAM",
    "مينتينير_ترانسبورت_كلينت_هتب_بروكسي_ينفاليد_سيرفير_ستاتوس": "maintainer.transport.client_http_proxy.INVALID_SERVER_STATUS",
    "مينتينير_ترانسبورت_هتب_اجينت_HTTP_ستاتوس_سوكسيس": "maintainer.transport.http_agent.HTTP_STATUS_SUCCESS",
    "مينتينير_ترانسبورت_هتب_اجينت_HTTP_كلينت_ERROR_CODE": "maintainer.transport.http_agent.HTTP_CLIENT_ERROR_CODE",
    "مينتينير_ناكوس_مينتينير_كلينت_ينفاليد_PARAM": "maintainer.nacos_maintainer_client.INVALID_PARAM",
    "مينتينير_ي_ناكوس_ي_مينتينير_سيرفيك_افتراضي_ناميسباك_ID": "maintainer.ai.nacos_ai_maintainer_service.DEFAULT_NAMESPACE_ID",
}

IMPORT_MODULES = ['maintainer', 'maintainer.ai.model.a2a', 'maintainer.ai.nacos_ai_maintainer_service', 'maintainer.common.auth', 'maintainer.common.utils', 'maintainer.nacos_maintainer_client', 'maintainer.transport.auth_client', 'maintainer.transport.client_http_proxy', 'maintainer.transport.http_agent']
IMPORT_CHECK = r"(?<![\w.])(?:maintainer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NACOS_MAINTAINER_SDK_PYTHON_HELP = [
    "# nacos_maintainer_sdk_python - مكتبة maintainer للغة APL",
]

_NACOS_MAINTAINER_SDK_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nacos_maintainer_sdk_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NACOS_MAINTAINER_SDK_PYTHON_CONSTS:
        return NACOS_MAINTAINER_SDK_PYTHON_CONSTS[word]
    if word in NACOS_MAINTAINER_SDK_PYTHON_FUNCS:
        return NACOS_MAINTAINER_SDK_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NACOS_MAINTAINER_SDK_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NACOS_MAINTAINER_SDK_PYTHON_TOKEN.sub(_nacos_maintainer_sdk_python_replace, text)
