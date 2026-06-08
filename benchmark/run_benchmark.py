#!/usr/bin/env python3
"""
Benchmark Runner — 自动化评测脚本

============================================
⚠️  核心学习模块：评测逻辑需要你手敲
============================================

本脚本用于运行 RAG 和 Agent 的自动化评测：
- load_dataset: 加载 JSONL 测试集
- eval_retrieval: 检索评测
- eval_tool_calling: 工具调用评测
- calculate_recall_at_k: 计算 Recall@K
- calculate_mrr: 计算 MRR
- save_report: 保存评测报告

运行方式：
    cd benchmark
    python run_benchmark.py --dataset rag_qa --k 10
"""
import argparse
import json
import time
import sys
from pathlib import Path
from datetime import datetime, timezone

# 添加项目根目录到 path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "backend"))


def load_dataset(dataset_name: str) -> list[dict]:
    """
    TODO: 请你手敲实现测试集加载逻辑。

    实现目标：
    1. 根据 dataset_name 找到对应的 JSONL 文件
    2. 逐行读取并解析 JSON
    3. 返回测试用例列表

    输入：
    - dataset_name: "rag_qa" 或 "agent_tools"

    输出：
    - list[dict]: 每个 dict 是一个测试用例

    注意：
    - JSONL 文件每行是一个独立的 JSON 对象
    - 跳过空行和无效行
    - 路径相对于 benchmark/datasets/ 目录

    参考实现如下，请对照手敲，不要直接取消注释：

    # dataset_dir = Path(__file__).resolve().parent / "datasets"
    # file_path = dataset_dir / f"{dataset_name}.jsonl"
    # if not file_path.exists():
    #     raise FileNotFoundError(f"测试集文件不存在: {file_path}")
    # test_cases = []
    # with open(file_path, "r", encoding="utf-8") as f:
    #     for line in f:
    #         line = line.strip()
    #         if line:
    #             test_cases.append(json.loads(line))
    # print(f"已加载 {len(test_cases)} 条测试用例来自 {dataset_name}")
    # return test_cases
    """
    raise NotImplementedError("请根据 TODO 手敲 load_dataset 函数")


async def eval_retrieval(test_cases: list[dict], k: int = 10) -> dict:
    """
    TODO: 请你手敲实现检索评测逻辑。

    实现目标：
    1. 遍历每个测试用例
    2. 对每个 query 执行 RAG retrieve
    3. 计算 recall_at_k 和 mrr
    4. 记录每条用例的耗时
    5. 汇总统计结果

    输入：
    - test_cases: 测试用例列表
    - k: Top-K 参数

    输出：
    - dict: {
        "total": int,
        "avg_recall_at_k": float,
        "avg_mrr": float,
        "avg_latency_ms": float,
        "details": list[dict],  # 每条用例的详细结果
      }

    参考实现如下，请对照手敲，不要直接取消注释：

    # from app.ai.rag.pipeline import RAGPipeline
    # from app.ai.llms.deepseek import DeepSeekProvider
    # from app.ai.evaluation.metrics import calculate_recall_at_k, calculate_mrr
    #
    # llm = DeepSeekProvider()
    # rag = RAGPipeline(llm)
    #
    # results = []
    # total_recall = 0.0
    # total_mrr = 0.0
    # total_latency = 0.0
    #
    # for case in test_cases:
    #     start = time.time()
    #     try:
    #         chunks = await rag.retrieve(case["query"], top_k=k)
    #         retrieved_ids = [c.get("metadata", {}).get("chunk_id", "") for c in chunks]
    #         expected_ids = case.get("expected_chunks", [])
    #         recall = calculate_recall_at_k(retrieved_ids, expected_ids, k)
    #         mrr = calculate_mrr(retrieved_ids, expected_ids)
    #     except Exception as e:
    #         recall = 0.0
    #         mrr = 0.0
    #         print(f"评测失败 [{case['id']}]: {e}")
    #     elapsed = int((time.time() - start) * 1000)
    #     total_recall += recall
    #     total_mrr += mrr
    #     total_latency += elapsed
    #     results.append({...})
    #
    # n = len(test_cases)
    # return {
    #     "total": n,
    #     "avg_recall_at_k": total_recall / n if n > 0 else 0,
    #     "avg_mrr": total_mrr / n if n > 0 else 0,
    #     "avg_latency_ms": total_latency / n if n > 0 else 0,
    #     "details": results,
    # }
    """
    raise NotImplementedError("请根据 TODO 手敲 eval_retrieval 函数")


async def eval_tool_calling(test_cases: list[dict]) -> dict:
    """
    TODO: 请你手敲实现工具调用评测逻辑。

    实现目标：
    1. 遍历每个测试用例
    2. 对每个 query 执行意图分类和工具选择
    3. 判断意图和工具是否与 expected 一致
    4. 计算准确率

    输入：test_cases
    输出：{"total": int, "intent_accuracy": float, "tool_accuracy": float, "details": list[dict]}

    参考实现见注释。

    # from app.ai.agents.workflow import AgentWorkflow
    # from app.ai.llms.deepseek import DeepSeekProvider
    #
    # llm = DeepSeekProvider()
    # workflow = AgentWorkflow(llm)
    #
    # correct_intent = 0
    # correct_tool = 0
    # results = []
    #
    # for case in test_cases:
    #     intent_result = await workflow.classify_intent(case["query"])
    #     predicted_intent = intent_result["intent"]
    #     route = workflow.route_by_intent(predicted_intent)
    #     predicted_tool = route.split(":", 1)[1] if route.startswith("tool:") else route
    #
    #     intent_match = predicted_intent == case.get("expected_intent")
    #     tool_match = predicted_tool == case.get("expected_tool")
    #
    #     if intent_match: correct_intent += 1
    #     if tool_match: correct_tool += 1
    #     results.append({...})
    #
    # n = len(test_cases)
    # return {
    #     "total": n,
    #     "intent_accuracy": correct_intent / n if n > 0 else 0,
    #     "tool_accuracy": correct_tool / n if n > 0 else 0,
    #     "details": results,
    # }
    """
    raise NotImplementedError("请根据 TODO 手敲 eval_tool_calling 函数")


def calculate_recall_at_k(retrieved_ids: list[str], golden_ids: list[str], k: int) -> float:
    """代理到 app.ai.evaluation.metrics"""
    from app.ai.evaluation.metrics import calculate_recall_at_k as _fn
    return _fn(retrieved_ids, golden_ids, k)


def calculate_mrr(retrieved_ids: list[str], golden_ids: list[str]) -> float:
    """代理到 app.ai.evaluation.metrics"""
    from app.ai.evaluation.metrics import calculate_mrr as _fn
    return _fn(retrieved_ids, golden_ids)


def save_report(results: dict, dataset_name: str) -> str:
    """
    TODO: 请你手敲实现评测报告保存逻辑。

    实现目标：
    1. 将评测结果格式化为 Markdown 报告
    2. 保存到 benchmark/reports/ 目录
    3. 文件名包含时间戳：{dataset_name}_{YYYYMMDD_HHMMSS}.md
    4. 返回报告文件路径

    参考实现：
    # reports_dir = Path(__file__).resolve().parent / "reports"
    # reports_dir.mkdir(exist_ok=True)
    # timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    # report_path = reports_dir / f"{dataset_name}_{timestamp}.md"
    # with open(report_path, "w", encoding="utf-8") as f:
    #     f.write(f"# Benchmark Report: {dataset_name}\n\n")
    #     ...
    # return str(report_path)
    """
    raise NotImplementedError("请根据 TODO 手敲 save_report 函数")


async def main():
    parser = argparse.ArgumentParser(description="Run ServicePilot benchmarks")
    parser.add_argument("--dataset", type=str, default="rag_qa", choices=["rag_qa", "agent_tools"], help="Dataset name")
    parser.add_argument("--k", type=int, default=10, help="Top-K for recall calculation")
    args = parser.parse_args()

    print(f"加载测试集: {args.dataset}")
    test_cases = load_dataset(args.dataset)

    if args.dataset == "rag_qa":
        results = await eval_retrieval(test_cases, k=args.k)
        print(f"\n检索评测结果:")
        print(f"  - 总用例数: {results['total']}")
        print(f"  - 平均 Recall@{args.k}: {results['avg_recall_at_k']:.4f}")
        print(f"  - 平均 MRR: {results['avg_mrr']:.4f}")
        print(f"  - 平均延迟: {results['avg_latency_ms']}ms")
    else:
        results = await eval_tool_calling(test_cases)
        print(f"\n工具调用评测结果:")
        print(f"  - 总用例数: {results['total']}")
        print(f"  - 意图准确率: {results['intent_accuracy']:.4f}")
        print(f"  - 工具准确率: {results['tool_accuracy']:.4f}")

    report_path = save_report(results, args.dataset)
    print(f"\n评测报告已保存: {report_path}")


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
