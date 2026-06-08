import { useState, useEffect, useCallback } from 'react'
import {
  Card,
  Descriptions,
  Tag,
  Button,
  Space,
  Spin,
  Typography,
  message as antMessage,
  Divider,
} from 'antd'
import {
  ArrowLeftOutlined,
  PlayCircleOutlined,
  CheckCircleOutlined,
  CloseCircleOutlined,
} from '@ant-design/icons'
import { useParams, useNavigate } from 'react-router-dom'
import * as ticketsApi from '../api/tickets'
import type { TicketResponse } from '../types'
import dayjs from 'dayjs'

const { Title, Paragraph } = Typography

const PRIORITY_MAP: Record<string, { color: string; label: string }> = {
  low: { color: 'blue', label: '低' },
  medium: { color: 'orange', label: '中' },
  high: { color: 'red', label: '高' },
  urgent: { color: 'volcano', label: '紧急' },
}

const STATUS_MAP: Record<string, { color: string; label: string }> = {
  open: { color: 'blue', label: '待处理' },
  in_progress: { color: 'processing', label: '处理中' },
  resolved: { color: 'green', label: '已解决' },
  closed: { color: 'default', label: '已关闭' },
}

function TicketDetailPage() {
  const { id } = useParams<{ id: string }>()
  const navigate = useNavigate()
  const [ticket, setTicket] = useState<TicketResponse | null>(null)
  const [loading, setLoading] = useState(true)
  const [updating, setUpdating] = useState(false)

  const fetchTicket = useCallback(async () => {
    if (!id) return
    setLoading(true)
    try {
      const data = await ticketsApi.getTicket(id)
      setTicket(data)
    } catch {
      antMessage.error('获取工单详情失败')
    } finally {
      setLoading(false)
    }
  }, [id])

  useEffect(() => {
    fetchTicket()
  }, [fetchTicket])

  const handleUpdateStatus = useCallback(
    async (newStatus: string) => {
      if (!id || !ticket) return
      setUpdating(true)
      try {
        const updated = await ticketsApi.updateTicket(id, { status: newStatus })
        setTicket(updated)
        antMessage.success(
          `工单状态已更新为 "${STATUS_MAP[newStatus]?.label || newStatus}"`,
        )
      } catch {
        antMessage.error('更新状态失败')
      } finally {
        setUpdating(false)
      }
    },
    [id, ticket],
  )

  if (loading) {
    return (
      <div style={{ textAlign: 'center', padding: 80 }}>
        <Spin size="large" tip="加载中..." />
      </div>
    )
  }

  if (!ticket) {
    return (
      <div style={{ textAlign: 'center', padding: 80 }}>
        <Title level={4} type="secondary">
          工单未找到
        </Title>
        <Button
          type="primary"
          icon={<ArrowLeftOutlined />}
          onClick={() => navigate('/tickets')}
        >
          返回工单列表
        </Button>
      </div>
    )
  }

  const priorityConfig = PRIORITY_MAP[ticket.priority] || {
    color: 'default',
    label: ticket.priority,
  }
  const statusConfig = STATUS_MAP[ticket.status] || {
    color: 'default',
    label: ticket.status,
  }

  const isClosed = ticket.status === 'closed'

  return (
    <div>
      <Button
        type="text"
        icon={<ArrowLeftOutlined />}
        onClick={() => navigate('/tickets')}
        style={{ marginBottom: 16, paddingLeft: 0 }}
      >
        返回工单列表
      </Button>

      <Card>
        <Title level={4} style={{ marginBottom: 24 }}>
          {ticket.title}
        </Title>

        <Descriptions
          column={{ xs: 1, sm: 2, md: 3 }}
          bordered
          size="middle"
        >
          <Descriptions.Item label="工单 ID">{ticket.id}</Descriptions.Item>
          <Descriptions.Item label="优先级">
            <Tag color={priorityConfig.color}>{priorityConfig.label}</Tag>
          </Descriptions.Item>
          <Descriptions.Item label="状态">
            <Tag color={statusConfig.color}>{statusConfig.label}</Tag>
          </Descriptions.Item>
          <Descriptions.Item label="处理人">
            {ticket.assignee || '-'}
          </Descriptions.Item>
          <Descriptions.Item label="创建时间">
            {dayjs(ticket.created_at).format('YYYY-MM-DD HH:mm:ss')}
          </Descriptions.Item>
          <Descriptions.Item label="更新时间">
            {dayjs(ticket.updated_at).format('YYYY-MM-DD HH:mm:ss')}
          </Descriptions.Item>
        </Descriptions>

        <Divider orientation="left" plain>
          问题描述
        </Divider>
        <Paragraph
          style={{
            whiteSpace: 'pre-wrap',
            background: '#fafafa',
            padding: 16,
            borderRadius: 8,
            lineHeight: 1.8,
          }}
        >
          {ticket.description}
        </Paragraph>

        {!isClosed && (
          <>
            <Divider orientation="left" plain>
              操作
            </Divider>
            <Space size="middle">
              {ticket.status === 'open' && (
                <Button
                  icon={<PlayCircleOutlined />}
                  onClick={() => handleUpdateStatus('in_progress')}
                  loading={updating}
                >
                  标记为处理中
                </Button>
              )}
              {(ticket.status === 'open' || ticket.status === 'in_progress') && (
                <Button
                  type="primary"
                  icon={<CheckCircleOutlined />}
                  onClick={() => handleUpdateStatus('resolved')}
                  loading={updating}
                >
                  标记为已解决
                </Button>
              )}
              <Button
                danger
                icon={<CloseCircleOutlined />}
                onClick={() => handleUpdateStatus('closed')}
                loading={updating}
              >
                关闭工单
              </Button>
            </Space>
          </>
        )}
      </Card>
    </div>
  )
}

export default TicketDetailPage
