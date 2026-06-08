import { useState, useEffect } from 'react'
import {
  Card,
  Row,
  Col,
  Statistic,
  Typography,
  Space,
  Skeleton,
} from 'antd'
import {
  MessageOutlined,
  TagsOutlined,
  FileTextOutlined,
  ClockCircleOutlined,
} from '@ant-design/icons'
import ReactEChartsCore from 'echarts-for-react/lib/core'
import * as echarts from 'echarts/core'
import {
  LineChart,
  BarChart,
  PieChart,
} from 'echarts/charts'
import {
  GridComponent,
  TooltipComponent,
  LegendComponent,
} from 'echarts/components'
import { CanvasRenderer } from 'echarts/renderers'

echarts.use([
  LineChart,
  BarChart,
  PieChart,
  GridComponent,
  TooltipComponent,
  LegendComponent,
  CanvasRenderer,
])

const { Title } = Typography

// Placeholder data
const dailyConversationData = [
  { date: '06-01', count: 45 },
  { date: '06-02', count: 52 },
  { date: '06-03', count: 38 },
  { date: '06-04', count: 65 },
  { date: '06-05', count: 58 },
  { date: '06-06', count: 72 },
  { date: '06-07', count: 80 },
]

const ticketPriorityData = [
  { priority: '低', count: 12 },
  { priority: '中', count: 28 },
  { priority: '高', count: 15 },
  { priority: '紧急', count: 5 },
]

const ticketStatusData = [
  { name: '待处理', value: 18, color: '#1677ff' },
  { name: '处理中', value: 12, color: '#faad14' },
  { name: '已解决', value: 25, color: '#52c41a' },
  { name: '已关闭', value: 35, color: '#d9d9d9' },
]

function DashboardPage() {
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const timer = setTimeout(() => setLoading(false), 600)
    return () => clearTimeout(timer)
  }, [])

  const lineOption = {
    tooltip: {
      trigger: 'axis',
    },
    grid: {
      left: '3%',
      right: '4%',
      bottom: '3%',
      containLabel: true,
    },
    xAxis: {
      type: 'category',
      data: dailyConversationData.map((d) => d.date),
      boundaryGap: false,
    },
    yAxis: {
      type: 'value',
      minInterval: 1,
    },
    series: [
      {
        name: '对话数',
        type: 'line',
        data: dailyConversationData.map((d) => d.count),
        smooth: true,
        lineStyle: { color: '#1677ff', width: 3 },
        itemStyle: { color: '#1677ff' },
        areaStyle: {
          color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
            { offset: 0, color: 'rgba(22, 119, 255, 0.25)' },
            { offset: 1, color: 'rgba(22, 119, 255, 0.02)' },
          ]),
        },
      },
    ],
  }

  const barOption = {
    tooltip: {
      trigger: 'axis',
      axisPointer: { type: 'shadow' },
    },
    grid: {
      left: '3%',
      right: '4%',
      bottom: '3%',
      containLabel: true,
    },
    xAxis: {
      type: 'category',
      data: ticketPriorityData.map((d) => d.priority),
    },
    yAxis: {
      type: 'value',
      minInterval: 1,
    },
    series: [
      {
        name: '工单数',
        type: 'bar',
        data: ticketPriorityData.map((d, idx) => ({
          value: d.count,
          itemStyle: {
            color: ['#1677ff', '#faad14', '#ff4d4f', '#ff7a45'][idx],
            borderRadius: [4, 4, 0, 0],
          },
        })),
        barWidth: '50%',
      },
    ],
  }

  const pieOption = {
    tooltip: {
      trigger: 'item',
      formatter: '{b}: {c} ({d}%)',
    },
    legend: {
      bottom: '0%',
      itemWidth: 10,
      itemHeight: 10,
    },
    series: [
      {
        name: '工单状态',
        type: 'pie',
        radius: ['45%', '70%'],
        center: ['50%', '45%'],
        avoidLabelOverlap: false,
        itemStyle: {
          borderRadius: 4,
          borderColor: '#fff',
          borderWidth: 3,
        },
        label: {
          show: false,
        },
        emphasis: {
          label: {
            show: true,
            fontWeight: 'bold',
          },
        },
        data: ticketStatusData.map((d) => ({
          name: d.name,
          value: d.value,
          itemStyle: { color: d.color },
        })),
      },
    ],
  }

  return (
    <div>
      {/* Statistics Cards */}
      <Row gutter={[16, 16]} style={{ marginBottom: 24 }}>
        <Col xs={12} sm={12} md={6}>
          <Card className="dashboard-stat-card">
            {loading ? (
              <Skeleton active paragraph={{ rows: 1 }} />
            ) : (
              <Statistic
                title="总对话数"
                value={1286}
                prefix={<MessageOutlined />}
                valueStyle={{ color: '#1677ff' }}
              />
            )}
          </Card>
        </Col>
        <Col xs={12} sm={12} md={6}>
          <Card className="dashboard-stat-card">
            {loading ? (
              <Skeleton active paragraph={{ rows: 1 }} />
            ) : (
              <Statistic
                title="总工单数"
                value={90}
                prefix={<TagsOutlined />}
                valueStyle={{ color: '#faad14' }}
              />
            )}
          </Card>
        </Col>
        <Col xs={12} sm={12} md={6}>
          <Card className="dashboard-stat-card">
            {loading ? (
              <Skeleton active paragraph={{ rows: 1 }} />
            ) : (
              <Statistic
                title="知识库文档"
                value={32}
                prefix={<FileTextOutlined />}
                valueStyle={{ color: '#52c41a' }}
              />
            )}
          </Card>
        </Col>
        <Col xs={12} sm={12} md={6}>
          <Card className="dashboard-stat-card">
            {loading ? (
              <Skeleton active paragraph={{ rows: 1 }} />
            ) : (
              <Statistic
                title="平均响应时间"
                value={1.2}
                suffix="s"
                prefix={<ClockCircleOutlined />}
                valueStyle={{ color: '#722ed1' }}
              />
            )}
          </Card>
        </Col>
      </Row>

      {/* Charts */}
      <Row gutter={[16, 16]}>
        <Col xs={24} md={14}>
          <Card title="每日对话数 (近7天)">
            {loading ? (
              <Skeleton active paragraph={{ rows: 8 }} />
            ) : (
              <ReactEChartsCore
                echarts={echarts}
                option={lineOption}
                style={{ height: 320 }}
                notMerge
              />
            )}
          </Card>
        </Col>
        <Col xs={24} md={10}>
          <Card title="工单状态分布">
            {loading ? (
              <Skeleton active paragraph={{ rows: 8 }} />
            ) : (
              <ReactEChartsCore
                echarts={echarts}
                option={pieOption}
                style={{ height: 320 }}
                notMerge
              />
            )}
          </Card>
        </Col>
      </Row>

      <Row gutter={[16, 16]} style={{ marginTop: 16 }}>
        <Col xs={24} md={14}>
          <Card title="工单按优先级分布">
            {loading ? (
              <Skeleton active paragraph={{ rows: 8 }} />
            ) : (
              <ReactEChartsCore
                echarts={echarts}
                option={barOption}
                style={{ height: 320 }}
                notMerge
              />
            )}
          </Card>
        </Col>
        <Col xs={24} md={10}>
          <Card title="系统概况">
            {loading ? (
              <Skeleton active paragraph={{ rows: 8 }} />
            ) : (
              <div style={{ padding: '16px 0' }}>
                <Space direction="vertical" size="large" style={{ width: '100%' }}>
                  <div>
                    <Typography.Text strong>ServicePilot v0.1.0</Typography.Text>
                    <br />
                    <Typography.Text type="secondary">
                      企业智能客服系统
                    </Typography.Text>
                  </div>
                  <div>
                    <Typography.Text strong>核心功能</Typography.Text>
                    <br />
                    <Typography.Text type="secondary">
                      RAG 智能问答 | 工单管理 | 模型评测 | 数据看板
                    </Typography.Text>
                  </div>
                  <div>
                    <Typography.Text strong>技术栈</Typography.Text>
                    <br />
                    <Typography.Text type="secondary">
                      React + Ant Design + ECharts | FastAPI + LangChain
                    </Typography.Text>
                  </div>
                  <div>
                    <Typography.Text strong>模型</Typography.Text>
                    <br />
                    <Typography.Text type="secondary">
                      deepseek-v4 (默认) | 支持多模型切换
                    </Typography.Text>
                  </div>
                </Space>
              </div>
            )}
          </Card>
        </Col>
      </Row>
    </div>
  )
}

export default DashboardPage
