import { useRef, useEffect, useCallback } from 'react'
import { Input, Button, Space, Spin, Typography } from 'antd'
import { SendOutlined } from '@ant-design/icons'
import MessageBubble from './MessageBubble'
import type { MessageResponse } from '../types'

const { TextArea } = Input
const { Text } = Typography

interface ChatAreaProps {
  messages: MessageResponse[]
  loading: boolean
  inputValue: string
  onInputChange: (value: string) => void
  onSend: () => void
  placeholder?: string
}

function ChatArea({
  messages,
  loading,
  inputValue,
  onInputChange,
  onSend,
  placeholder = '输入您的问题，Enter 发送，Shift+Enter 换行',
}: ChatAreaProps) {
  const messagesEndRef = useRef<HTMLDivElement>(null)
  const inputRef = useRef<any>(null)

  const scrollToBottom = useCallback(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [])

  useEffect(() => {
    scrollToBottom()
  }, [messages, scrollToBottom])

  useEffect(() => {
    if (!loading && inputRef.current) {
      inputRef.current.focus()
    }
  }, [loading])

  const handleKeyDown = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      if (inputValue.trim() && !loading) {
        onSend()
      }
    }
  }

  const handleSend = () => {
    if (inputValue.trim() && !loading) {
      onSend()
    }
  }

  return (
    <div
      style={{
        display: 'flex',
        flexDirection: 'column',
        height: '100%',
        background: '#fff',
        borderRadius: 8,
        overflow: 'hidden',
      }}
    >
      {/* Messages Area */}
      <div
        className="chat-messages"
        style={{
          flex: 1,
          overflowY: 'auto',
          padding: '20px 24px',
          minHeight: 0,
        }}
      >
        {messages.length === 0 ? (
          <div
            style={{
              display: 'flex',
              flexDirection: 'column',
              alignItems: 'center',
              justifyContent: 'center',
              height: '100%',
              color: '#999',
            }}
          >
            <Text
              type="secondary"
              style={{ fontSize: 16, marginBottom: 8 }}
            >
              欢迎使用 ServicePilot 智能客服
            </Text>
            <Text type="secondary" style={{ fontSize: 14 }}>
              请输入您的问题
            </Text>
          </div>
        ) : (
          messages.map((msg) => (
            <MessageBubble key={msg.id} message={msg} />
          ))
        )}

        {loading && (
          <div style={{ textAlign: 'center', padding: 12 }}>
            <Spin size="small" />
            <Text type="secondary" style={{ marginLeft: 8, fontSize: 13 }}>
              AI 正在思考中...
            </Text>
          </div>
        )}

        <div ref={messagesEndRef} />
      </div>

      {/* Input Area */}
      <div
        style={{
          borderTop: '1px solid #f0f0f0',
          padding: '12px 20px',
          background: '#fafafa',
        }}
      >
        <Space.Compact style={{ width: '100%' }}>
          <TextArea
            ref={inputRef}
            value={inputValue}
            onChange={(e) => onInputChange(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder={placeholder}
            autoSize={{ minRows: 1, maxRows: 4 }}
            disabled={loading}
            style={{ borderRadius: '6px 0 0 6px' }}
          />
          <Button
            type="primary"
            icon={<SendOutlined />}
            onClick={handleSend}
            loading={loading}
            disabled={!inputValue.trim() || loading}
            style={{
              height: 'auto',
              borderRadius: '0 6px 6px 0',
              minWidth: 48,
            }}
          />
        </Space.Compact>
      </div>
    </div>
  )
}

export default ChatArea
