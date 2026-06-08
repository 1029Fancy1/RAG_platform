"""评测指标计算工具。"""
import logging

logger = logging.getLogger(__name__)


def calculate_recall_at_k(retrieved_ids: list[str], golden_ids: list[str], k: int) -> float:
    """
    TODO: 请你手敲实现 Recall@K 计算逻辑。

    实现目标：
    1. 从 retrieved_ids 中取前 k 个结果
    2. 计算 golden_ids 中出现在前 k 个结果中的比例
    3. 返回 Recall@K 值 (0.0 ~ 1.0)

    注意：
    - retrieved_ids 是检索返回的 ID 列表（按相关性排序）
    - golden_ids 是标准答案 ID 列表
    - 如果 golden_ids 为空，返回 0.0

    参考实现如下，请对照手敲，不要直接取消注释：

    # if not golden_ids:
    #     return 0.0
    # top_k_ids = set(retrieved_ids[:k])
    # hits = sum(1 for gid in golden_ids if gid in top_k_ids)
    # return hits / len(golden_ids)
    """
    raise NotImplementedError("请根据 TODO 手敲 calculate_recall_at_k")


def calculate_mrr(retrieved_ids: list[str], golden_ids: list[str]) -> float:
    """
    TODO: 请你手敲实现 MRR 计算逻辑。

    MRR (Mean Reciprocal Rank): 第一个正确答案的排名的倒数的平均值。

    实现目标：
    1. 找到第一个出现在 retrieved_ids 中的 golden_id 的排名位置
    2. 返回 1/rank（如果找到），否则返回 0.0

    参考实现如下，请对照手敲，不要直接取消注释：

    # for rank, rid in enumerate(retrieved_ids, start=1):
    #     if rid in golden_ids:
    #         return 1.0 / rank
    # return 0.0
    """
    raise NotImplementedError("请根据 TODO 手敲 calculate_mrr")
