"""Chat with streaming. Run: OCTOWAY_API_KEY=sk-... python chat.py"""
from octoway import Octoway

client = Octoway()  # reads OCTOWAY_API_KEY

with client.chat.completions.create(
    model="claude-sonnet-5",
    messages=[{"role": "user", "content": "Count to five, one number per line."}],
    stream=True,
) as stream:
    for chunk in stream:
        print(chunk["choices"][0]["delta"].get("content") or "", end="", flush=True)
print()
