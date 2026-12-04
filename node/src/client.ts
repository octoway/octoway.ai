import { HttpClient, type ClientOptions } from './core/http.js';
import { buildCapabilities, type CapabilityTree } from './generated/capabilities.js';
import { Chat, Messages, Models, Responses, Tasks } from './resources/index.js';

/**
 * The Octoway client.
 *
 * ```ts
 * const client = new Octoway({ apiKey: process.env.OCTOWAY_API_KEY });
 * const r = await client.chat.completions.create({ model: 'gpt-4o', messages: [{ role: 'user', content: 'Hi' }] });
 * const video = await client.video.kling.textToVideo.run({ model: 'kling-2.6', prompt: '…' });
 * ```
 */
export class Octoway {
  readonly chat: Chat;
  readonly messages: Messages;
  readonly responses: Responses;
  readonly models: Models;
  readonly tasks: Tasks;

  /** The underlying HTTP client (baseURL / timeout / retry settings). */
  readonly http: HttpClient;

  constructor(options: ClientOptions = {}) {
    this.http = new HttpClient(options);
    this.chat = new Chat(this.http);
    this.messages = new Messages(this.http);
    this.responses = new Responses(this.http);
    this.models = new Models(this.http);
    this.tasks = new Tasks(this.http);
    // client.image / video / music / asr / ffmpeg / tts: generated from the spec
    Object.assign(this, buildCapabilities(this.http));
  }
}

// Declaration merging: adds the generated namespace types to the class
export interface Octoway extends CapabilityTree {}
