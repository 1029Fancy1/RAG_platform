import { useState } from 'react'
import { Upload, message as antMessage, Progress, Typography, Space } from 'antd'
import { InboxOutlined, FileTextOutlined } from '@ant-design/icons'
import type { UploadProps } from 'antd'
import { useDocumentStore } from '../stores/documentStore'

const { Dragger } = Upload
const { Text } = Typography

const ALLOWED_TYPES = [
  'application/pdf',
  'text/plain',
  'text/markdown',
  'text/x-markdown',
  'application/msword',
  'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
]

const ALLOWED_EXTENSIONS = '.pdf,.txt,.md,.markdown,.doc,.docx'

function DocumentUpload() {
  const [uploading, setUploading] = useState(false)
  const { uploadDocument } = useDocumentStore()

  const handleUpload: UploadProps['customRequest'] = async (options) => {
    const { file, onSuccess, onError } = options
    const uploadFile = file as File

    setUploading(true)
    try {
      const result = await uploadDocument(uploadFile)
      if (result) {
        antMessage.success(`${uploadFile.name} 上传成功`)
        onSuccess?.(result, undefined as any)
      } else {
        onError?.(new Error('上传失败'))
      }
    } catch {
      antMessage.error(`${uploadFile.name} 上传失败`)
      onError?.(new Error('上传失败'))
    } finally {
      setUploading(false)
    }
  }

  const beforeUpload = (file: File) => {
    const isAllowedType = ALLOWED_TYPES.includes(file.type) ||
      ALLOWED_EXTENSIONS.split(',').some((ext) =>
        file.name.toLowerCase().endsWith(ext.replace('.', '')),
      )

    if (!isAllowedType) {
      antMessage.error('仅支持 PDF、TXT、Markdown、Word 文件')
      return Upload.LIST_IGNORE
    }

    const maxSize = 50 * 1024 * 1024 // 50MB
    if (file.size > maxSize) {
      antMessage.error('文件大小不能超过 50MB')
      return Upload.LIST_IGNORE
    }

    return true
  }

  return (
    <div>
      <Dragger
        name="file"
        multiple={false}
        customRequest={handleUpload}
        beforeUpload={beforeUpload}
        accept={ALLOWED_EXTENSIONS}
        showUploadList={false}
        disabled={uploading}
        style={{ marginBottom: 8 }}
      >
        <p className="ant-upload-drag-icon">
          <InboxOutlined />
        </p>
        <p className="ant-upload-text">点击或拖拽文件到此区域上传</p>
        <p className="ant-upload-hint">
          支持 PDF、TXT、Markdown、Word 文件，单个文件不超过 50MB
        </p>
      </Dragger>

      {uploading && (
        <div style={{ textAlign: 'center', marginTop: 12 }}>
          <Space direction="vertical" size={4}>
            <Text type="secondary">正在上传并处理文件...</Text>
            <Progress percent={99} status="active" strokeColor="#1677ff" style={{ width: 300 }} />
          </Space>
        </div>
      )}
    </div>
  )
}

export default DocumentUpload
