"""
提供网络代理环境变量处理工具。
"""

import os
from collections.abc import MutableMapping


def normalize_no_proxy(environ: MutableMapping[str, str] | None = None) -> None:
    """
    去掉 NO_PROXY 中 IPv6 地址两侧的方括号并去重。

    部分代理软件会生成 ``NO_PROXY=...,[::1]`` 这样的条目，httpx 0.28/0.29
    在创建客户端时无法解析带方括号的主机名，会抛出
    ``httpx.InvalidURL: Invalid port``。去掉方括号不改变直连/代理语义。
    """

    env = os.environ if environ is None else environ
    keys = [key for key in list(env) if key.lower() == "no_proxy"]
    if not keys:
        return

    raw = ""
    for key in keys:
        value = env.get(key, "")
        if value:
            raw = f"{raw},{value}" if raw else value

    cleaned: list[str] = []
    for item in raw.split(","):
        host = item.strip()
        if host.startswith("[") and host.endswith("]"):
            host = host[1:-1]
        if host and host not in cleaned:
            cleaned.append(host)

    value = ",".join(cleaned)
    for key in keys:
        env[key] = value
