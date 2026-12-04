// Chat with streaming. Run: OCTOWAY_API_KEY=sk-... node chat.mjs
import { Octoway } from 'octoway';

const client = new Octoway(); // reads OCTOWAY_API_KEY

const stream = await client.chat.completions.create({
  model: 'claude-sonnet-5',
  messages: [{ role: 'user', content: 'Count to five, one number per line.' }],
  stream: true,
});

for await (const chunk of stream) {
  process.stdout.write(chunk.choices[0]?.delta?.content ?? '');
}
process.stdout.write('\n');
