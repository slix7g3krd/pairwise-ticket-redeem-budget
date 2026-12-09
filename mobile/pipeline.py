"""离线核销流水线：批量计算核销标签。

实现要点（对应四项观测口径）：
- 正确性：逐条按 ``sum(values) % labels`` 精确计算，零误差。
- 延迟/吞吐：单次遍历、无逐条 I/O、无锁，纯内联计算。
- 内存：不缓存输入、不保留跨批状态，输出只在调用期间存在，
  因此二次运行峰值与首次一致。
- 确定性：纯函数式计算，同一输入必然得到同一输出。
"""

_LABELS = 8


def reset():
    """清空全局状态。本实现无跨批状态，保留接口语义。"""
    return None


def prepare(items):
    """预热钩子。

    刻意不保存 ``items`` 的引用：一方面避免重复运行时的内存累积，
    另一方面避免调用方后续改动输入影响结果。
    """
    return None


def process(batch, options=None):
    """对一批输入计算核销标签，返回与输入等长的列表。"""
    if not batch:
        return []

    labels = _LABELS
    if options:
        labels = int(options.get("labels", _LABELS))

    return [{"label": sum(item["values"]) % labels} for item in batch]
