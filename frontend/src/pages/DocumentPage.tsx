import { useEffect, useCallback } from 'react'
import {
  Table,
  Tag,
  Button,
  Space,
  Popconfirm,
  Typography,
  message as antMessage,
  Card,
  Tooltip,
} from 'antd'
import {
  DeleteOutlined,
  ReloadOutlined,
  FileTextOutlined,
  FilePdfOutlined,
  FileMarkdownOutlined,
  FileOutlined,
  SyncOutlined,
} from '@ant-design/icons'
import type { ColumnsType } from 'antd/es/table'
import DocumentUpload from '../components/DocumentUpload'
import { useDocumentStore } from '../stores/documentStore'
import type { DocumentResponse } from '../types'
import dayjs from 'dayjs'

const { Text } = Typography

function formatFileSize(bytes: number): string {
  if (bytes < 1024) return `${bytes} B`
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`
  return `${(bytes / (1024 * 1024)).toFixed(1)} MB`
}

function getFileIcon(fileType: string) {
  switch (fileType) {
    case 'pdf':
      return <FilePdfOutlined style={{ color: '#ff4d4f', fontSize: 18 }} />
    case 'md':
    case 'markdown':
      return <FileMarkdownOutlined style={{ color: '#1677ff', fontSize: 18 }} />
    case 'txt':
      return <FileTextOutlined style={{ color: '#52c41a', fontSize: 18 }} />
    default:
      return <FileOutlined style={{ color: '#666', fontSize: 18 }} />
  }
}

const STATUS_MAP: Record<string, { color: string; label: string; icon?: React.ReactNode }> = {
  ready: { color: 'green', label: '就绪' },
  processing: { color: 'blue', label: '处理中', icon: <SyncOutlined spin /> },
  uploading: { color: 'orange', label: '上传中' },
  error: { color: 'red', label: '失败' },
  pending: { color: 'default', label: '等待中' },
}

function DocumentPage() {
  const {
    documents,
    loading,
    deleteDocument,
    reprocessDocument,
    loadDocuments,
  } = useDocumentStore()

  useEffect(() => {
    loadDocuments()
  }, [loadDocuments])

  const handleDelete = useCallback(
    async (id: string, filename: string) => {
      try {
        await deleteDocument(id)
        antMessage.success(`"${filename}" 已删除`)
      } catch {
        antMessage.error('删除失败')
      }
    },
    [deleteDocument],
  )

  const handleReprocess = useCallback(
    async (id: string, filename: string) => {
      try {
        await reprocessDocument(id)
        antMessage.success(`"${filename}" 正在重新处理`)
      } catch {
        antMessage.error('重新处理失败')
      }
    },
    [reprocessDocument],
  )

  const handleRefresh = useCallback(() => {
    loadDocuments()
  }, [loadDocuments])

  const columns: ColumnsType<DocumentResponse> = [
    {
      title: '文件名',
      dataIndex: 'filename',
      key: 'filename',
      width: 280,
      render: (filename: string, record) => (
        <Space>
          {getFileIcon(record.file_type)}
          <Text ellipsis style={{ maxWidth: 220 }}>
            {filename}
          </Text>
        </Space>
      ),
    },
    {
      title: '类型',
      dataIndex: 'file_type',
      key: 'file_type',
      width: 80,
      render: (type: string) => (
        <Tag>{type?.toUpperCase() || '-'}</Tag>
      ),
    },
    {
      title: '大小',
      dataIndex: 'file_size',
      key: 'file_size',
      width: 100,
      render: (size: number) => formatFileSize(size),
    },
    {
      title: '分块数',
      dataIndex: 'chunk_count',
      key: 'chunk_count',
      width: 80,
      align: 'center',
      render: (count: number) => count ?? '-',
    },
    {
      title: '状态',
      dataIndex: 'status',
      key: 'status',
      width: 110,
      render: (status: string) => {
        const config = STATUS_MAP[status] || { color: 'default', label: status }
        return (
          <Tag color={config.color} icon={config.icon}>
            {config.label}
          </Tag>
        )
      },
    },
    {
      title: '上传时间',
      dataIndex: 'created_at',
      key: 'created_at',
      width: 160,
      render: (date: string) => dayjs(date).format('YYYY-MM-DD HH:mm'),
    },
    {
      title: '操作',
      key: 'actions',
      width: 140,
      render: (_: any, record: DocumentResponse) => (
        <Space size="small">
          <Tooltip title="重新处理">
            <Button
              type="text"
              size="small"
              icon={<SyncOutlined />}
              onClick={() => handleReprocess(record.id, record.filename)}
              disabled={record.status === 'processing' || record.status === 'uploading'}
            />
          </Tooltip>
          <Popconfirm
            title="确认删除"
            description={`确定要删除 "${record.filename}" 吗？`}
            onConfirm={() => handleDelete(record.id, record.filename)}
            okText="删除"
            cancelText="取消"
            okButtonProps={{ danger: true }}
          >
            <Button
              type="text"
              size="small"
              danger
              icon={<DeleteOutlined />}
            />
          </Popconfirm>
        </Space>
      ),
    },
  ]

  return (
    <div>
      <Card style={{ marginBottom: 16 }}>
        <DocumentUpload />
      </Card>

      <Card
        title={
          <Space>
            <FileTextOutlined />
            <span>知识库文档</span>
            <Tag>{documents.length} 个文件</Tag>
          </Space>
        }
        extra={
          <Button
            icon={<ReloadOutlined />}
            onClick={handleRefresh}
            loading={loading}
          >
            刷新
          </Button>
        }
      >
        <Table
          columns={columns}
          dataSource={documents}
          rowKey="id"
          loading={loading}
          pagination={{
            pageSize: 20,
            showSizeChanger: true,
            showTotal: (total) => `共 ${total} 个文档`,
          }}
          locale={{
            emptyText: '暂无上传的文档，请在上方上传文件',
          }}
          scroll={{ x: 960 }}
        />
      </Card>
    </div>
  )
}

export default DocumentPage
