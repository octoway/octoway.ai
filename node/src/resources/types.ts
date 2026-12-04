// The chat-protocol types are deliberately loose: the gateway passes fields through per protocol and they vary by
// model, so only the required fields are constrained and `[key: string]: unknown` is kept.
// If you need the full OpenAI / Anthropic types, point their official SDKs at this gateway (see the README).

export interface ChatMessage {
  role: 'system' | 'user' | 'assistant' | 'tool' | (string & {});
  content: string | unknown[] | null;
  name?: string;
  tool_calls?: unknown[];
  tool_call_id?: string;
  [key: string]: unknown;
}

export interface ChatCompletionCreateParams {
  model: string;
  messages: ChatMessage[];
  stream?: boolean;
  max_tokens?: number;
  temperature?: number;
  top_p?: number;
  stop?: string | string[];
  tools?: unknown[];
  tool_choice?: unknown;
  response_format?: unknown;
  [key: string]: unknown;
}

export interface Usage {
  prompt_tokens?: number;
  completion_tokens?: number;
  total_tokens?: number;
  [key: string]: unknown;
}

export interface ChatCompletion {
  id: string;
  object: string;
  created: number;
  model: string;
  choices: Array<{
    index: number;
    message: { role: string; content: string | null; tool_calls?: unknown[]; [key: string]: unknown };
    finish_reason: string | null;
    [key: string]: unknown;
  }>;
  usage?: Usage;
  [key: string]: unknown;
}

export interface ChatCompletionChunk {
  id: string;
  object: string;
  created?: number;
  model?: string;
  choices: Array<{
    index: number;
    delta: { role?: string; content?: string | null; tool_calls?: unknown[]; [key: string]: unknown };
    finish_reason: string | null;
    [key: string]: unknown;
  }>;
  usage?: Usage | null;
  [key: string]: unknown;
}

export interface MessageCreateParams {
  model: string;
  max_tokens: number;
  messages: Array<{ role: 'user' | 'assistant' | (string & {}); content: string | unknown[]; [key: string]: unknown }>;
  system?: string | unknown[];
  stream?: boolean;
  [key: string]: unknown;
}

export interface Message {
  id: string;
  type: 'message' | (string & {});
  role: string;
  model: string;
  content: Array<{ type: string; text?: string; [key: string]: unknown }>;
  stop_reason: string | null;
  usage: { input_tokens?: number; output_tokens?: number; [key: string]: unknown };
  [key: string]: unknown;
}

/** Anthropic stream event: `type` is message_start / content_block_delta / message_stop ... */
export interface MessageStreamEvent {
  type: string;
  [key: string]: unknown;
}

export interface ResponseCreateParams {
  model: string;
  input?: unknown;
  stream?: boolean;
  [key: string]: unknown;
}

export interface ModelInfo {
  id: string;
  name?: string;
  description?: string;
  category?: string;
  /** `offline` = temporarily offline (calls answer 503); absent = available. */
  status?: string;
  /** Prices are whatever the API returns (1 USD = 100 credits); the SDK embeds no prices. */
  pricing?: Record<string, unknown>;
  [key: string]: unknown;
}

export interface ModelList {
  object: string;
  data: ModelInfo[];
}
