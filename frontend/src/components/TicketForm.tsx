import { Form, Input, Select } from 'antd'
import type { TicketRequest } from '../types'

const { TextArea } = Input

interface TicketFormProps {
  form: any
  onSubmit: (values: TicketRequest) => void
  onCancel?: () => void
}

const PRIORITY_OPTIONS = [
  { label: '低', value: 'low' },
  { label: '中', value: 'medium' },
  { label: '高', value: 'high' },
  { label: '紧急', value: 'urgent' },
]

function TicketFormContent({ form, onSubmit, onCancel }: TicketFormProps) {
  return (
    <Form
      form={form}
      layout="vertical"
      onFinish={onSubmit}
      autoComplete="off"
    >
      <Form.Item
        name="title"
        label="工单标题"
        rules={[
          { required: true, message: '请输入工单标题' },
          { min: 2, message: '标题至少 2 个字符' },
          { max: 200, message: '标题最多 200 个字符' },
        ]}
      >
        <Input placeholder="请输入工单标题" maxLength={200} />
      </Form.Item>

      <Form.Item
        name="description"
        label="问题描述"
        rules={[
          { required: true, message: '请输入问题描述' },
          { min: 10, message: '描述至少 10 个字符' },
          { max: 5000, message: '描述最多 5000 个字符' },
        ]}
      >
        <TextArea
          placeholder="请详细描述您遇到的问题"
          rows={5}
          maxLength={5000}
          showCount
        />
      </Form.Item>

      <Form.Item
        name="priority"
        label="优先级"
        initialValue="medium"
        rules={[{ required: true, message: '请选择优先级' }]}
      >
        <Select options={PRIORITY_OPTIONS} placeholder="请选择优先级" />
      </Form.Item>
    </Form>
  )
}

export default TicketFormContent

export { PRIORITY_OPTIONS }
