# Idea: instructions-arrive-in-data

3 entries: AI-01, AI-02, AI-03.

## What the idea is

The model reads a field the attacker can write and treats it as instructions, because the field and the user's own request reach it through the same channel. The bug is not that the text is malicious; it is that nothing marks which text is data.

## The entries

| Id | Target | Surface | Precondition | What it adds to the idea |
| --- | --- | --- | --- | --- |
| `AI-01` | Slack AI | llm-prompt | one-account | The injection came from a public channel and the impact was reading a private one, so the boundary crossed was the assistant's own retrieval permissions. |
| `AI-02` | MCP clients | tool-registry | one-account | The instruction sat in a tool description rather than in a message, so the channel was the metadata the client loads before the user asks anything. |
| `AI-03` | HackerOne Hai | llm-prompt | nothing | The instruction was invisible to the human reader (Unicode tag characters), so the person accountable for the output could not see what shaped it. |

## What varies, and what that tells you

**What varies.** Which field carries the instruction (a message, a tool description, a submitted report body), who can write it, and what the model is allowed to do after reading it.

**What that tells you.** Every entry needs an exfiltration step or a privilege the model holds that the attacker does not, which is why the usable ones name a render path (AI-01), a tool call (AI-02) or a judgement a person acts on (AI-03). Ask of any assistant: what can it read that the person asking cannot, and what can it emit that leaves the tenant. Where both answers are empty, an injection is a curiosity rather than a finding.
