import { useState } from 'react'
import { Outlet, useNavigate, useLocation } from 'react-router-dom'
import { Layout, Menu, Typography, Tag, theme } from 'antd'
import {
  MessageOutlined,
  FileTextOutlined,
  TagsOutlined,
  ExperimentOutlined,
  DashboardOutlined,
  MenuFoldOutlined,
  MenuUnfoldOutlined,
} from '@ant-design/icons'

const { Header, Sider, Content } = Layout
const { Text } = Typography

const menuItems = [
  {
    key: '/',
    icon: <MessageOutlined />,
    label: '智能客服',
  },
  {
    key: '/documents',
    icon: <FileTextOutlined />,
    label: '知识库',
  },
  {
    key: '/tickets',
    icon: <TagsOutlined />,
    label: '工单管理',
  },
  {
    key: '/benchmark',
    icon: <ExperimentOutlined />,
    label: '模型评测',
  },
  {
    key: '/dashboard',
    icon: <DashboardOutlined />,
    label: '数据看板',
  },
]

function MainLayout() {
  const [collapsed, setCollapsed] = useState(false)
  const navigate = useNavigate()
  const location = useLocation()
  const { token } = theme.useToken()

  const selectedKey = menuItems.find((item) => {
    if (item.key === '/') return location.pathname === '/'
    return location.pathname.startsWith(item.key)
  })?.key || '/'

  const handleMenuClick = (info: { key: string }) => {
    navigate(info.key)
  }

  return (
    <Layout style={{ height: '100vh' }}>
      <Sider
        trigger={null}
        collapsible
        collapsed={collapsed}
        theme="light"
        width={220}
        style={{
          borderRight: `1px solid ${token.colorBorderSecondary}`,
          boxShadow: '0 1px 4px rgba(0, 0, 0, 0.04)',
        }}
      >
        <div
          style={{
            height: 64,
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            borderBottom: `1px solid ${token.colorBorderSecondary}`,
          }}
        >
          {collapsed ? (
            <MessageOutlined style={{ fontSize: 22, color: token.colorPrimary }} />
          ) : (
            <Text strong style={{ fontSize: 18, color: token.colorPrimary }}>
              ServicePilot
            </Text>
          )}
        </div>
        <Menu
          mode="inline"
          selectedKeys={[selectedKey]}
          items={menuItems}
          onClick={handleMenuClick}
          style={{ borderRight: 0, marginTop: 8 }}
        />
      </Sider>
      <Layout>
        <Header
          style={{
            padding: '0 24px',
            background: token.colorBgContainer,
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
            borderBottom: `1px solid ${token.colorBorderSecondary}`,
            height: 64,
            lineHeight: '64px',
          }}
        >
          <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
            <span
              onClick={() => setCollapsed(!collapsed)}
              style={{ cursor: 'pointer', fontSize: 18, color: token.colorTextSecondary }}
            >
              {collapsed ? <MenuUnfoldOutlined /> : <MenuFoldOutlined />}
            </span>
            <Text strong style={{ fontSize: 18 }}>
              ServicePilot
            </Text>
            <Tag color="blue" style={{ marginLeft: 4 }}>
              v0.1.0
            </Tag>
          </div>
          <div>
            <Tag color="green">企业智能客服</Tag>
          </div>
        </Header>
        <Content
          style={{
            padding: 24,
            background: token.colorBgLayout,
            overflow: 'auto',
            height: 'calc(100vh - 64px)',
          }}
        >
          <div className="page-container">
            <Outlet />
          </div>
        </Content>
      </Layout>
    </Layout>
  )
}

export default MainLayout
