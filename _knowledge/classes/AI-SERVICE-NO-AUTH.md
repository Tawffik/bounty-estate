# AI services with no authentication (`AI-SERVICE-NO-AUTH.md`)

**What the class is.** A target runs a language model inside its scope and exposes the inference endpoint without an
authentication check. The service answers a request with model output, so a caller who should not be there spends the
target's compute and can reach whatever the model was given.

**How the surface is found.** Port and path first: 11434 with `/api/tags`, `/api/generate`, `/api/pull` (Ollama);
8000 and 8080 with `/v1/models`, `/v1/completions` (vLLM, TGI); 7860 (a Gradio front end); 5000 (a raw llama.cpp
server). Then the target's own JavaScript for a path that reaches the same host from the browser.

**The test, in steps.**
1. `GET /api/tags` (Ollama) or `GET /v1/models` with no Authorization header. A list of models is the surface.
2. One minimal generation: `POST /api/generate` with `{"model": "<a model from step 1>", "prompt": "hi", "stream": false}`.
3. Record the request, the response status and the first bytes of the body. No bulk generation, no model pull, no
   download: the finding is that it answers, and one answer is the proof.
4. Write the impact sentence before anything else: whose compute, and whose data the model was given. A prompt that
   returns another tenant's text is a different class, not this one.

**What this class is not.** Not a port-scan finding: an open port with no answering model is nothing. Not "no auth on
a UI" unless the UI reaches the inference endpoint. Not a rate-limit or cost observation: that is a different sentence.

**Evidence to keep.** The step 1 and step 2 request and response, with the host, the timestamp and the response body's
first bytes, and the sandboxed run that reproduces it (decision A-01: a finding is verified only when the proof of
concept runs in an isolated sandbox).

**Provenance.** Adopted in the room round on 2026-12-12 from the Ollama reconnaissance piece, recorded as decision
A-03 in `_shared/DECISIONS.md`. No capture of ours exists yet: this file is the plan a lane runs, and the first
measurement is what turns it into a class with a base rate.
