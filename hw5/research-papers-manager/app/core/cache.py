import json
from app.config import redis_client

def get_cache(key: str):
    data = redis_client.get(key)
    return json.loads(data) if data else None

def set_cache(key: str, value: dict, expire: int = 300):
    redis_client.setex(key, expire, json.dumps(value))

def increment_view(paper_id: str):
    return redis_client.incr(f"paper_views:{paper_id}")

def get_view_count(paper_id: str):
    count = redis_client.get(f"paper_views:{paper_id}")
    return int(count) if count else 0