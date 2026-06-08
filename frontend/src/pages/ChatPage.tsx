import { useState, useEffect, useCallback } from 'react'
import { List, Button, Typography, Space, Spin, Empty } from 'antd'
import { PlusOutlined, MessageOutlined, DeleteOutlined } from '@ant-design/icons'
import ChatArea from '../components/ChatArea'
import { useChatStore } from '../stores/chatStore'
import dayjs from 'dayjs'

const { Text } = Typography

function ChatPage() {
  const {
    conversations,
    currentConversationId,
    messages,
    loading,
    conversationsLoading,
    sendMessage,
    loadConversations,
    loadMessages,
    setCurrentConversation,
    clearMessages,
  } = useChatStore()

  const [inputValue, setInputValue] = useState('')

  useEffect(() => {
    loadConversations()
  }, [loadConversations])

  const handleSelectConversation = useCallback(
    (conversationId: string) => {
      setCurrentConversation(conversationId)
      loadMessages(conversationId)
    },
    [setCurrentConversation, loadMessages],
  )

  const handleNewChat = useCallback(() => {
    clearMessages()
    setInputValue('')
  }, [clearMessages])

  const handleSend = useCallback(async () => {
    const content = inputValue.trim()
    if (!content) return

    setInputValue('')

    // Optimistically add user message
    const userMessage = {
      id: `temp-${Date.now()}`,
      role: 'user' as const,
      content,
      created_at: new Date().toISOString(),
    }

    useChatStore.getState().appendMessage(userMessage)

    await sendMessage({
      conversation_id: currentConversationId || undefined,
      message: content,
    })
  }, [inputValue, currentConversationId, sendMessage])

  const handleInputChange = useCallback((value: string) => {
    setInputValue(value)
  }, [])

  return (
    <div style={{ display: 'flex', height: '100%', gap: 16 }}>
      {/* Conversation Sidebar */}
      <div
        style={{
          width: 280,
          flexShrink: 0,
          background: '#fff',
          borderRadius: 8,
          display: 'flex',
          flexDirection: 'column',
          overflow: 'hidden',
        }}
      >
        <div style={{ padding: '12px 16px', borderBottom: '1px solid #f0f0f0' }}>
          <Button
            type="primary"
            icon={<PlusOutlined />}
            onClick={handleNewChat}
            block
            style={{ marginBottom: 8 }}
          >
            新建对话
          </Button>
          <Text type="secondary" style={{ fontSize: 12 }}>
            历史对话
          </Text>
        </div>
        <div style={{ flex: 1, overflowY: 'auto' }}>
          {conversationsLoading ? (
            <div style={{ textAlign: 'center', padding: 40 }}>
              <Spin />
            </div>
          ) : conversations.length === 0 ? (
            <Empty
              description="暂无对话"
              image={Empty.PRESENTED_IMAGE_SIMPLE}
              style={{ marginTop: 40 }}
            />
          ) : (
            <List
              dataSource={conversations}
              renderItem={(item) => (
                <div
                  onClick={() => handleSelectConversation(item.id)}
                  style={{
                    padding: '10px 16px',
                    cursor: 'pointer',
                    background:
                      currentConversationId === item.id ? '#e6f4ff' : 'transparent',
                    borderLeft:
                      currentConversationId === item.id
                        ? '3px solid #1677ff'
                        : '3px solid transparent',
                    transition: 'all 0.2s',
                  }}
                  onMouseEnter={(e) => {
                    if (currentConversationId !== item.id) {
                      (e.currentTarget as HTMLElement).style.background = '#fafafa'
                    }
                  }}
                  onMouseLeave={(e) => {
                    if (currentConversationId !== item.id) {
                      (e.currentTarget as HTMLElement).style.background =
                        'transparent'
                    }
                  }}
                >
                  <Space direction="vertical" size={2} style={{ width: '100%' }}>
                    <Text
                      ellipsis
                      style={{
                        fontSize: 13,
                        fontWeight:
                          currentConversationId === item.id ? 600 : 400,
                        color:
                          currentConversationId === item.id
                            ? '#1677ff'
                            : 'rgba(0, 0, 0, 0.88)',
                      }}
                    >
                      <MessageOutlined style={{ marginRight: 6 }} />
                      {item.title || '新对话'}
                    </Text>
                    <Text type="secondary" style={{ fontSize: 11 }}>
                      {dayjs(item.updated_at).format('MM-DD HH:mm')}
                    </Text>
                  </Space>
                </div>
              )}
            />
          )}
        </div>
      </div>

      {/* Chat Area */}
      <div style={{ flex: 1, minWidth: 0 }}>
        <ChatArea
          messages={messages}
          loading={loading}
          inputValue={inputValue}
          onInputChange={handleInputChange}
          onSend={handleSend}
        />
      </div>
    </div>
  )
}

export default ChatPage
