import { useState, useEffect, useCallback } from 'react'
import {
  Table,
  Tag,
  Button,
  Space,
  Modal,
  Form,
  Card,
  Typography,
  Tabs,
  message as antMessage,
} from 'antd'
import { PlusOutlined, ReloadOutlined } from '@ant-design/icons'
import { useNavigate } from 'react-router-dom'
import type { ColumnsType } from 'antd/es/table'
import TicketFormContent from '../components/TicketForm'
import { useTicketStore } from '../stores/ticketStore'
import type { TicketRequest, TicketResponse } from '../types'
import dayjs from 'dayjs'

const { Text } = Typography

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

const STATUS_FILTER_TABS = [
  { key: '', label: '全部' },
  { key: 'open', label: '待处理' },
  { key: 'in_progress', label: '处理中' },
  { key: 'resolved', label: '已解决' },
  { key: 'closed', label: '已关闭' },
]

function TicketPage() {
  const navigate = useNavigate()
  const {
    tickets,
    loading,
    currentStatusFilter,
    createTicket,
    loadTickets,
    setStatusFilter,
  } = useTicketStore()
  const [modalOpen, setModalOpen] = useState(false)
  const [submitting, setSubmitting] = useState(false)
  const [form] = Form.useForm<TicketRequest>()

  useEffect(() => {
    loadTickets({ status: currentStatusFilter || undefined })
  }, [loadTickets, currentStatusFilter])

  const handleCreate = useCallback(async () => {
    try {
      const values = await form.validateFields()
      setSubmitting(true)
      const result = await createTicket(values)
      if (result) {
        antMessage.success('工单创建成功')
        setModalOpen(false)
        form.resetFields()
      }
    } catch (err: any) {
      if (err?.errorFields) {
        // Form validation error, do nothing
        return
      }
      antMessage.error('创建工单失败')
    } finally {
      setSubmitting(false)
    }
  }, [form, createTicket])

  const handleStatusFilterChange = useCallback(
    (key: string) => {
      setStatusFilter(key || undefined)
    },
    [setStatusFilter],
  )

  const handleRefresh = useCallback(() => {
    loadTickets({ status: currentStatusFilter || undefined })
  }, [loadTickets, currentStatusFilter])

  const columns: ColumnsType<TicketResponse> = [
    {
      title: '工单标题',
      dataIndex: 'title',
      key: 'title',
      width: 280,
      render: (title: string) => (
        <Text ellipsis style={{ maxWidth: 260, fontWeight: 500 }}>
          {title}
        </Text>
      ),
    },
    {
      title: '优先级',
      dataIndex: 'priority',
      key: 'priority',
      width: 80,
      render: (priority: string) => {
        const config = PRIORITY_MAP[priority] || { color: 'default', label: priority }
        return <Tag color={config.color}>{config.label}</Tag>
      },
    },
    {
      title: '状态',
      dataIndex: 'status',
      key: 'status',
      width: 110,
      render: (status: string) => {
        const config = STATUS_MAP[status] || { color: 'default', label: status }
        return <Tag color={config.color}>{config.label}</Tag>
      },
    },
    {
      title: '处理人',
      dataIndex: 'assignee',
      key: 'assignee',
      width: 100,
      render: (assignee: string | undefined) => assignee || '-',
    },
    {
      title: '创建时间',
      dataIndex: 'created_at',
      key: 'created_at',
      width: 160,
      render: (date: string) => dayjs(date).format('YYYY-MM-DD HH:mm'),
    },
  ]

  return (
    <div>
      <Card
        title={
          <Space>
            <span>工单管理</span>
            <Tag>{tickets.length} 个工单</Tag>
          </Space>
        }
        extra={
          <Space>
            <Button
              icon={<ReloadOutlined />}
              onClick={handleRefresh}
              loading={loading}
            >
              刷新
            </Button>
            <Button
              type="primary"
              icon={<PlusOutlined />}
              onClick={() => setModalOpen(true)}
            >
              创建工单
            </Button>
          </Space>
        }
      >
        <Tabs
          activeKey={currentStatusFilter || ''}
          onChange={handleStatusFilterChange}
          items={STATUS_FILTER_TABS.map((tab) => ({
            key: tab.key,
            label: tab.label,
          }))}
          style={{ marginBottom: 16 }}
        />

        <Table
          columns={columns}
          dataSource={tickets}
          rowKey="id"
          loading={loading}
          onRow={(record) => ({
            onClick: () => navigate(`/tickets/${record.id}`),
            style: { cursor: 'pointer' },
          })}
          pagination={{
            pageSize: 20,
            showSizeChanger: true,
            showTotal: (total) => `共 ${total} 个工单`,
          }}
          locale={{
            emptyText: '暂无工单',
          }}
        />
      </Card>

      <Modal
        title="创建工单"
        open={modalOpen}
        onCancel={() => {
          setModalOpen(false)
          form.resetFields()
        }}
        onOk={handleCreate}
        confirmLoading={submitting}
        okText="创建"
        cancelText="取消"
        width={560}
        destroyOnClose
      >
        <div style={{ paddingTop: 16 }}>
          <TicketFormContent
            form={form}
            onSubmit={() => {}}
          />
        </div>
      </Modal>
    </div>
  )
}

export default TicketPage
