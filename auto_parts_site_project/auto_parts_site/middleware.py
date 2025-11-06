from django.http import HttpResponseForbidden

class SimpleWAFMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Пример простой фильтрации по заголовку User-Agent
        user_agent = request.META.get('HTTP_USER_AGENT', '')
        if 'BadBot' in user_agent:
            return HttpResponseForbidden("Access denied by WAF - BadBot detected.")
        
        # Можно добавить логику для фильтрации IP, паттернов URL и т.д.
        # Пример: блокировать запросы со странными параметрами
        if "<script>" in str(request.GET) or "<script>" in str(request.POST):
            return HttpResponseForbidden("Access denied by WAF - XSS attempt blocked.")
        
        response = self.get_response(request)
        # Добавим заголовок в ответ, чтобы показать, что WAF работает
        response['X-WAF-Status'] = 'Active'
        return response
