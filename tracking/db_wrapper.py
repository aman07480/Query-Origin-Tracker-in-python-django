# tracking/db_wrapper.py
import traceback
from django.db import connection
from tracking.middleware import _local
from tracking.models import QueryLog

def track_queries():
    original = connection.execute_wrapper

    def wrapper(execute, sql, params, many, context):
        QueryLog.objects.create(
            sql=sql,
            request_id=_local.request_id,
            api_path=_local.path,
            view=_local.view,
            stack="".join(traceback.format_stack(limit=10))
        )
        return execute(sql, params, many, context)

    connection.execute_wrapper(wrapper)
