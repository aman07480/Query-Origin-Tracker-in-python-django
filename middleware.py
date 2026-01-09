# tracking/middleware.py
import uuid
import threading

_local = threading.local()

class QueryContextMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        _local.request_id = str(uuid.uuid4())
        _local.path = request.path
        _local.view = request.resolver_match.view_name
        return self.get_response(request)
