# Playbook: AI and agents

**Researched 2026-12-06.** Stale when the MCP benchmarks consolidate into a standard, or when context engineering gets a measurement standard.

## 1. State of the art, December 2026

### Numbers we work from

| Metric | Number | Grade | Source |
| --- | --- | --- | --- |
| The gap between one success and reliability | pass@1 is not pass^k: benchmarks now report both because a single success overstates | [V] | https://arxiv.org/pdf/2608.19741 |
| What benchmarks now score | the effect on state, not the final answer | [V] | https://arxiv.org/html/2607.20531v2 |
| Context as the failure locus | agents fail because the context fails, and context engineering is largely unmeasured | [V] | https://arxiv.org/html/2607.14275v1 |

The number that matters for us is the one we do not have: our own eval pass rate. Every claim about our agents is [J]
until that exists. [J]


**What moved: evaluation moved from the answer to the trace, and context became the thing being engineered.**

- **Context is now the measured variable**: agents do not fail alone, the context fails first, and context engineering is
  central but largely unmeasured. https://arxiv.org/html/2607.14275v1
- **MCP benchmarks score effects, not answers**: DynamicMCPBench scores what changed in the world over live MCP servers,
  because scoring a final answer or a fixed tool list is fragile. https://arxiv.org/html/2607.20531v2
- **The benchmark set to know**: LiveMCPBench (KDD 2026) on navigating 10,000+ servers, MCP-Atlas, and MCP-AgentBench.
  https://dl.acm.org/doi/10.1145/3770855.3817478 and https://arxiv.org/abs/2602.00933v1
- **MCP is the interface standard** for exposing tools, which makes tool schemas a design surface with published
  evaluation. https://modelcontextprotocol.io/specification

**The trade-off.** A bigger model with no evals is a guess; a smaller model with a real eval set is a system. Spend the effort on the eval set first, because it is the only thing that makes a model change measurable.

**Now outdated.** Judging a prompt change by reading one output. Scoring the model's prose instead of the state it
changed. Unbounded tool lists.

**What this means for us.** No eval harness exists anywhere in the account, and the honest gap is measurement, not model
choice.

## 2. What excellent looks like

- **The eval comes before the prompt.** A fixed set of inputs with expected behaviour, run on every change, so a prompt
  edit is a measured change and not a vibe.
- **Tool definitions are a contract.** Typed inputs, typed errors, and a model that cannot call what it should not.
- **Grounding is explicit.** Every claim the model makes is either quoted from a source in context or labelled as its
  own reasoning.
- **Cost and latency are known per call.** Tokens in, tokens out, seconds, and the ceiling per request.
- **Failure is graceful.** Timeout, refusal, malformed output, tool error: each has a defined fallback.
- **Secrets stay out of prompts.** No key, token or personal datum in a prompt or a log.

## 3. Tools, compared

**The rule for this section.** Which tool, what it costs, what it finds that the others miss, and on what evidence. A cost is the vendor's own page or the project's own licence, read on the date shown. A comparison that is our reasoning rather than a documented difference carries [J].

| Tool | Cost | What it finds that the others miss | Evidence | Where it loses |
| --- | --- | --- | --- | --- |
| Pydantic AI | free, MIT (tip 2026-12-05) | typed, validated outputs, so a model call either produces our row format or fails loudly | https://github.com/pydantic/pydantic-ai; `_shared/CAPABILITIES.md` section 3 | it validates shape, not truth |
| Inspect AI | free, MIT (tip 2026-12-05) | eval logs you can diff, datasets and scorers, which is the only way to know whether a change helped | https://github.com/UKGovernmentBEIS/inspect_ai | a rig to build before it answers anything |
| promptfoo | free, MIT | prompt regression as YAML cases, so a prompt change is tested like code | https://github.com/promptfoo/promptfoo | it tests prompts, not the pipeline around them |
| LiteLLM | free, MIT plus paid enterprise files | one interface across providers with spend tracking, so cost per candidate is a number rather than a guess | https://github.com/BerriAI/litellm | another hop in the path |
| Langfuse | Hobby free; Core $29/mo; Pro $199/mo; Enterprise $2,499/mo; self-host free | traces and per-request cost, so a judge's decisions can be audited later | https://langfuse.com/pricing, read 2026-12-06 [V] | the paid tiers buy retention, not capability; self-hosting needs a server |
| fastembed / model2vec | free, Apache-2.0 / MIT | small CPU embeddings, so semantic duplicate detection runs here with no GPU and no tokens | https://github.com/qdrant/fastembed; `_shared/CAPABILITIES.md` section 3 names this as the one AI capability that fits the box | embeddings compare meaning, not correctness |
| Hosted models | tokens: about $0.10/$0.50 to $2.00/$10.00 per million input/output, from OpenAI's price page read 2026-12-06 in `_shared/CAPABILITIES.md` section 3 | the only way to run a model on this box, which has 1 GB and no GPU | `_shared/CAPABILITIES.md` section 3 [R] | cents per call still add up across a grid, and the price is not the only cost: the output has to be checked |

**The winner, by job.** Pydantic AI for any model call inside the pipeline, Inspect AI or promptfoo to prove the call helps, and fastembed or model2vec first for duplicate detection because they are free, local and deterministic. Langfuse self-hosted if traces are needed; the $29/mo tier buys retention, not capability.

**The discriminator.** Is the question "can a model do this at all" (Inspect AI or promptfoo, an eval) or "is this model's answer trustworthy enough to act on" (a deterministic check after the call, which is code, not a tool)? Buying a tracing plan before either exists is paying for observability of nothing.

**Held, not named.** Nothing in the pipeline: no model runs in the harness, and `playbooks/ai.md` names eight tools none of which has run. On 1 GB, every model call is an API call.

**Unsourced.** No measurement of any judge's accuracy against a labelled set, because there is no labelled set. `_shared/CAPABILITIES.md` section 3 says the same thing and calls the missing labels the gap no tool closes.

## 4. References to read before working

- Anthropic prompt engineering docs: https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview
- OpenAI cookbook, the working examples: https://github.com/openai/openai-cookbook
- Model Context Protocol specification: https://modelcontextprotocol.io/specification
- OWASP Top 10 for LLM applications: https://owasp.org/www-project-top-10-for-large-language-model-applications/
- NIST AI Risk Management Framework: https://www.nist.gov/itl/ai-risk-management-framework
- Pydantic AI docs: https://ai.pydantic.dev/

## 5. Checklist before delivering

1. An eval set exists with at least the failures you already know about.
2. Tool inputs and outputs typed and validated; invalid calls rejected.
3. Every factual claim traceable to context, or labelled as unverified.
4. Token and latency measured; a per-request ceiling set.
5. Timeout, refusal, malformed output and tool error each handled.
6. No secrets or personal data in prompts or logs.
7. Model and version pinned, with the date it was pinned.
8. Cost per run written down.
9. Human review point defined for anything that leaves the system.

## 6. Where our own work has fallen short

- **security-research-agent** is a declared FastAPI dependency with no application, so the field's flagship repo is a
  name and a plan.
- **globalhackmap's MCP server** is our only working example of exposing tools to a model with typed schemas. It is the
  pattern to copy.
- **No eval harness anywhere.** Every prompt change to date has been judged by reading output, which is exactly the
  problem an eval set fixes.

