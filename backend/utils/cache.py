# utils/cache.py
import time
_cache = {}
TTL = 20

def get(k):
    v = _cache.get(k)
    if not v: return None
    if time.time() - v['t'] > TTL:
        _cache.pop(k, None)
        return None
    return v['v']

def set(k, v):
    _cache[k] = {'v': v, 't': time.time()}
