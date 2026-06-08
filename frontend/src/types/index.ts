export interface ChatRequest {
  conversation_id?: string;
  message: string;
}

export interface ChatResponse {
  conversation_id: string;
  message_id: string;
  reply: string;
  sources?: Source[];
}

export interface Source {
  content: string;
  metadata: Record<string, any>;
  score: number;
}

export interface ConversationResponse {
  id: string;
  title?: string;
  status: string;
  created_at: string;
  updated_at: string;
}

export interface MessageResponse {
  id: string;
  role: string;
  content: string;
  sources?: any;
  metadata?: any;
  created_at: string;
}

export interface DocumentResponse {
  id: string;
  filename: string;
  file_type: string;
  file_size: number;
  chunk_count: number;
  status: string;
  created_at: string;
}

export interface TicketRequest {
  title: string;
  description: string;
  priority?: string;
}

export interface TicketResponse {
  id: string;
  title: string;
  description: string;
  priority: string;
  status: string;
  assignee?: string;
  created_at: string;
  updated_at: string;
}

export interface OrderResponse {
  order_number: string;
  customer_name: string;
  status: string;
  total_amount: number;
  items: OrderItem[];
  created_at: string;
}

export interface OrderItem {
  name: string;
  quantity: number;
  price: number;
}

export interface BenchmarkResultResponse {
  run_id: string;
  dataset_name: string;
  total_queries: number;
  avg_latency_ms: number;
  recall_at_5: number;
  recall_at_10: number;
  mrr: number;
  tool_accuracy?: number;
  intent_accuracy?: number;
}

export interface PaginatedResponse<T> {
  items: T[];
  total: number;
  page: number;
  page_size: number;
}
