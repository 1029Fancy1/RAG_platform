import { Typography, Collapse, Avatar, Space } from 'antd'
import { UserOutlined, RobotOutlined } from '@ant-design/icons'
import type { MessageResponse, Source } from '../types'
import dayjs from 'dayjs'

const { Text, Paragraph } = Typography

const { Panel } = Collapse

interface MessageBubbleProps {
  message: MessageResponse
}

function MessageBubble({ message }: MessageBubbleProps) {
  const isUser = message.role === 'user'
  const sources: Source[] = message.sources
    ? Array.isArray(message.sources)
      ? message.sources
      : []
    : []

  return (
    <div
      className="message-bubble"
      style={{
        display: 'flex',
        justifyContent: isUser ? 'flex-end' : 'flex-start',
        marginBottom: 20,
        padding: '0 4px',
      }}
    >
      <div
        style={{
          display: 'flex',
          flexDirection: isUser ? 'row-reverse' : 'row',
          maxWidth: '80%',
          gap: 10,
        }}
      >
        <Avatar
          icon={isUser ? <UserOutlined /> : <RobotOutlined />}
          style={{
            backgroundColor: isUser ? '#1677ff' : '#52c41a',
            flexShrink: 0,
          }}
        />
        <div
          style={{
            display: 'flex',
            flexDirection: 'column',
            alignItems: isUser ? 'flex-end' : 'flex-start',
          }}
        >
          <div
            style={{
              background: isUser ? '#1677ff' : '#f0f0f0',
              color: isUser ? '#fff' : 'rgba(0, 0, 0, 0.88)',
              padding: '10px 16px',
              borderRadius: isUser ? '16px 16px 4px 16px' : '16px 16px 16px 4px',
              lineHeight: 1.6,
              wordBreak: 'break-word',
              whiteSpace: 'pre-wrap',
            }}
          >
            {message.content}
          </div>

          {!isUser && sources.length > 0 && (
            <div style={{ marginTop: 8, width: '100%' }}>
              <Collapse
                size="small"
                ghost
                items={[
                  {
                    key: 'sources',
                    label: (
                      <Text type="secondary" style={{ fontSize: 12 }}>
                        参考来源 ({sources.length})
                      </Text>
                    ),
                    children: sources.map((source, idx) => (
                      <div
                        key={idx}
                        style={{
                          padding: '6px 8px',
                          marginBottom: 4,
                          background: '#fafafa',
                          borderRadius: 6,
                          fontSize: 12,
                        }}
                      >
                        <Paragraph
                          ellipsis={{ rows: 2, expandable: true, symbol: '展开' }}
                          style={{ margin: 0, fontSize: 12, color: '#666' }}
                        >
                          {source.content}
                        </Paragraph>
                        <Space size={4} style={{ marginTop: 4 }}>
                          <Text type="secondary" style={{ fontSize: 11 }}>
                            相关度: {(source.score * 100).toFixed(1)}%
                          </Text>
                          {source.metadata?.source && (
                            <Text type="secondary" style={{ fontSize: 11 }}>
                              | {source.metadata.source}
                            </Text>
                          )}
                        </Space>
                      </div>
                    )),
                  },
                ]}
                style={{ background: 'transparent' }}
              />
            </div>
          )}

          <Text
            type="secondary"
            style={{
              fontSize: 11,
              marginTop: 4,
              padding: '0 4px',
            }}
          >
            {dayjs(message.created_at).format('MM-DD HH:mm')}
          </Text>
        </div>
      </div>
    </div>
  )
}

export default MessageBubble
