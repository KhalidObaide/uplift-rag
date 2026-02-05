from redis import Redis
from rq import Queue

from .config import get_settings

QUEUE_NAME = "eval"


def get_queue() -> Queue:
    connection = Redis.from_url(get_settings().redis_url)
    return Queue(QUEUE_NAME, connection=connection, default_timeout=1800)
