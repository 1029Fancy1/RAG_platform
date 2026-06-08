import { useState, useEffect, useCallback } from 'react'
import {
  Card,
  Table,
  Button,
  Select,
  Space,
  message as antMessage,
  Typography,
  Spin,
  Empty,
  Tooltip,
} from 'antd'
import { ExperimentOutlined, ReloadOutlined, PlayCircleOutlined } from '@ant-design/icons'
import type { ColumnsType } from 'antd/es/table'
import * as benchmarkApi from '../api/benchmark'
import type { BenchmarkResultResponse } from '../types'

const { Text, Title } = Typography

const DATASET_OPTIONS = [
  { label: '通用问答 (50题)', value: 'general_qa_50' },
  { label: '通用问答 (100题)', value: 'general_qa_100' },
  { label: '客服场景 (50题)', value: 'customer_service_50' },
  { label: '客服场景 (100题)', value: 'customer_service_100' },
]

function formatLatency(ms: number): string {
  if (ms < 1000) return `${ms.toFixed(1)} ms`
  return `${(ms / 1000).toFixed(2)} s`
}

function formatPercent(value: number): string {
  return `${(value * 100).toFixed(2)}%`
}

function BenchmarkPage() {
  const [results, setResults] = useState<BenchmarkResultResponse[]>([])
  const [loading, setLoading] = useState(false)
  const [running, setRunning] = useState(false)
  const [selectedDataset, setSelectedDataset] = useState<string>('general_qa_50')

  const loadResults = useCallback(async () => {
    setLoading(true)
    try {
      const response = await benchmarkApi.getBenchmarkResults({ page_size: 50 })
      setResults(response.items)
    } catch {
      antMessage.error('获取评测结果失败')
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => {
    loadResults()
  }, [loadResults])

  const handleRunBenchmark = useCallback(async () => {
    setRunning(true)
    try {
      const result = await benchmarkApi.runBenchmark(selectedDataset)
      setResults((prev) => [result, ...prev])
      antMessage.success('评测完成')
    } catch {
      antMessage.error('评测执行失败')
    } finally {
      setRunning(false)
    }
  }, [selectedDataset])

  const columns: ColumnsType<BenchmarkResultResponse> = [
    {
      title: '数据集',
      dataIndex: 'dataset_name',
      key: 'dataset_name',
      width: 180,
      render: (name: string) => (
        <Text strong>{DATASET_OPTIONS.find((d) => d.value === name)?.label || name}</Text>
      ),
    },
    {
      title: '查询数',
      dataIndex: 'total_queries',
      key: 'total_queries',
      width: 80,
      align: 'center',
    },
    {
      title: '平均延迟',
      dataIndex: 'avg_latency_ms',
      key: 'avg_latency_ms',
      width: 120,
      render: (ms: number) => formatLatency(ms),
    },
    {
      title: 'Recall@5',
      dataIndex: 'recall_at_5',
      key: 'recall_at_5',
      width: 110,
      render: (val: number) => (
        <Tooltip title={formatPercent(val)}>
          <Text style={{ color: val >= 0.8 ? '#52c41a' : val >= 0.6 ? '#faad14' : '#ff4d4f' }}>
            {formatPercent(val)}
          </Text>
        </Tooltip>
      ),
    },
    {
      title: 'Recall@10',
      dataIndex: 'recall_at_10',
      key: 'recall_at_10',
      width: 110,
      render: (val: number) => (
        <Tooltip title={formatPercent(val)}>
          <Text
            style={{ color: val >= 0.85 ? '#52c41a' : val >= 0.7 ? '#faad14' : '#ff4d4f' }}
          >
            {formatPercent(val)}
          </Text>
        </Tooltip>
      ),
    },
    {
      title: 'MRR',
      dataIndex: 'mrr',
      key: 'mrr',
      width: 100,
      render: (val: number) => (
        <Tooltip title={formatPercent(val)}>
          <Text
            style={{ color: val >= 0.8 ? '#52c41a' : val >= 0.6 ? '#faad14' : '#ff4d4f' }}
          >
            {formatPercent(val)}
          </Text>
        </Tooltip>
      ),
    },
    {
      title: '工具准确率',
      dataIndex: 'tool_accuracy',
      key: 'tool_accuracy',
      width: 110,
      render: (val: number | undefined) =>
        val != null ? (
          <Tooltip title={formatPercent(val)}>
            <Text
              style={{
                color: val >= 0.8 ? '#52c41a' : val >= 0.6 ? '#faad14' : '#ff4d4f',
              }}
            >
              {formatPercent(val)}
            </Text>
          </Tooltip>
        ) : (
          '-'
        ),
    },
    {
      title: '意图准确率',
      dataIndex: 'intent_accuracy',
      key: 'intent_accuracy',
      width: 110,
      render: (val: number | undefined) =>
        val != null ? (
          <Tooltip title={formatPercent(val)}>
            <Text
              style={{
                color: val >= 0.8 ? '#52c41a' : val >= 0.6 ? '#faad14' : '#ff4d4f',
              }}
            >
              {formatPercent(val)}
            </Text>
          </Tooltip>
        ) : (
          '-'
        ),
    },
  ]

  return (
    <div>
      <Card style={{ marginBottom: 16 }}>
        <Space size="middle" wrap>
          <Text strong>选择数据集：</Text>
          <Select
            value={selectedDataset}
            onChange={setSelectedDataset}
            options={DATASET_OPTIONS}
            style={{ width: 240 }}
            disabled={running}
          />
          <Button
            type="primary"
            icon={<PlayCircleOutlined />}
            onClick={handleRunBenchmark}
            loading={running}
          >
            {running ? '评测中...' : '运行评测'}
          </Button>
        </Space>
      </Card>

      <Card
        title={
          <Space>
            <ExperimentOutlined />
            <span>评测结果</span>
          </Space>
        }
        extra={
          <Button
            icon={<ReloadOutlined />}
            onClick={loadResults}
            loading={loading}
          >
            刷新
          </Button>
        }
      >
        <Table
          columns={columns}
          dataSource={results}
          rowKey="run_id"
          loading={loading}
          pagination={{
            pageSize: 20,
            showSizeChanger: true,
            showTotal: (total) => `共 ${total} 次评测`,
          }}
          locale={{
            emptyText: (
              <Empty description="暂无评测结果，请选择一个数据集并点击运行评测" />
            ),
          }}
          scroll={{ x: 1000 }}
        />
      </Card>
    </div>
  )
}

export default BenchmarkPage
