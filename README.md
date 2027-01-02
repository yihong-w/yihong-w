<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg" />
    <img src="./assets/header-light.svg" width="100%" alt="Yihong Wang — AI infrastructure, LLM serving and real-time voice. SGLang scheduling, KV cache reuse, and streaming inference." />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/activity-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/activity-light.svg" />
    <img src="./assets/activity-light.svg" width="100%" alt="AI infrastructure contributions: 10 merged upstream PRs and 6 open PRs across 6 repositories. Status checked 2027-01-02." />
  </picture>
</p>

I work on LLM inference systems: scheduling and KV cache reuse, model-state correctness, streaming voice inference, and benchmark reliability. My upstream contributions span **SGLang**, **SGLang-Omni**, **SGLang-Neuron**, **vLLM**, **LMCache**, and **OpenRSI**.

<p align="center">
  <a href="https://github.com/sgl-project/sglang/pull/63965"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/serving-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/serving-light.svg" />
    <img src="./assets/serving-light.svg" width="49%" alt="LLM serving — open SGLang PRs for duplicate-prompt KV reuse #49147 and nonblocking live NGRAM preparation #63965." />
  </picture></a>&nbsp;<a href="https://github.com/sgl-project/sglang-omni/pull/3428"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/voice-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/voice-light.svg" />
    <img src="./assets/voice-light.svg" width="49%" alt="Real-time voice — merged MiniCPM-o natural finish #3428 and Haru voice-reference cache #5462 in SGLang-Omni." />
  </picture></a>
</p>

<p align="center">
  <a href="https://github.com/vllm-project/vllm/pull/75949"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/benchmarks-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/benchmarks-light.svg" />
    <img src="./assets/benchmarks-light.svg" width="49%" alt="Benchmark correctness — vLLM vocabulary bounds #75949 is open; SGLang LoRA random sampling isolation #59232 is merged." />
  </picture></a>&nbsp;<a href="https://github.com/sgl-project/sglang-neuron/pull/36"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/runtime-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/runtime-light.svg" />
    <img src="./assets/runtime-light.svg" width="49%" alt="Runtime reliability — SGLang-Neuron streaming cancellation cleanup #36 and PD balancer regression tests #35. Both open." />
  </picture></a>
</p>

<p align="center">
  <a href="https://github.com/sgl-project/sglang/pull/63777"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/correctness-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/correctness-light.svg" />
    <img src="./assets/correctness-light.svg" width="49%" alt="Model correctness — merged SGLang FoPE cache refresh after direct weight updates, including CUDA graph replay. PR #63777." />
  </picture></a>&nbsp;<a href="https://github.com/LMCache/LMCache/pull/7970"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/cache-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/cache-light.svg" />
    <img src="./assets/cache-light.svg" width="49%" alt="KV cache integration — open LMCache PR #7970 inherits compiler settings from the selected Mooncake SDK." />
  </picture></a>
</p>

<p align="center">
  <a href="https://github.com/pulls?q=is%3Apr+author%3Ayihong-w+repo%3Asgl-project%2Fsglang+repo%3Asgl-project%2Fsglang-omni+repo%3Asgl-project%2Fsglang-neuron+repo%3Avllm-project%2Fvllm+repo%3AOpenRSI-Foundation%2FOpenRSI-Index+repo%3ALMCache%2FLMCache"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/upstream-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/upstream-light.svg" />
    <img src="./assets/upstream-light.svg" width="100%" alt="Open source — small changes, careful validation, upstream contributions. Explore my pull requests." />
  </picture></a>
</p>

<!-- contributions:start -->

### In progress · 6 open PRs

| Repository | Contribution | Status |
| :--- | :--- | :--- |
| **LMCache** | [#7970 · Inherit compiler settings from the selected Mooncake SDK](https://github.com/LMCache/LMCache/pull/7970) | Open |
| **sglang** | [#63965 · ngram: Prepare live corpora without blocking the tokenizer event loop](https://github.com/sgl-project/sglang/pull/63965) | Open |
| **vllm** | [#75949 · Bound latency prompts by model vocabulary](https://github.com/vllm-project/vllm/pull/75949) | Open |
| **sglang** | [#49147 · scheduler: Defer duplicate prompts until KV checkpoint](https://github.com/sgl-project/sglang/pull/49147) | Open |
| **sglang-neuron** | [#36 · fix: clean up streaming requests cancelled before response headers](https://github.com/sgl-project/sglang-neuron/pull/36) | Open |
| **sglang-neuron** | [#35 · test: add hardware-independent PD balancer regression tests](https://github.com/sgl-project/sglang-neuron/pull/35) | Open |

### Merged upstream · 10 PRs

| Repository | Contribution | Merged |
| :--- | :--- | :--- |
| **sglang** | [#63777 · rotary: Refresh FoPE cache after direct weight updates](https://github.com/sgl-project/sglang/pull/63777) | 2027-01-01 |
| **sglang** | [#59232 · benchmark: Isolate LoRA sampling from dataset and timing RNGs](https://github.com/sgl-project/sglang/pull/59232) | 2026-12-29 |
| **sglang-omni** | [#5462 · Cache voice-reference codec encodings by WAV hash](https://github.com/sgl-project/sglang-omni/pull/5462) | 2026-12-28 |
| **OpenRSI-Index** | [#471 · Harness: make the shared Docker test client usable on macOS](https://github.com/OpenRSI-Foundation/OpenRSI-Index/pull/471) | 2026-12-16 |
| **OpenRSI-Index** | [#470 · Harness: validate finite non-negative task time budgets](https://github.com/OpenRSI-Foundation/OpenRSI-Index/pull/470) | 2026-12-16 |
| **OpenRSI-Index** | [#469 · Harness: accept ZIP entries without Unix file-type bits](https://github.com/OpenRSI-Foundation/OpenRSI-Index/pull/469) | 2026-12-16 |
| **OpenRSI-Index** | [#468 · Harness: report invalid UTF-8 reward files as verifier errors](https://github.com/OpenRSI-Foundation/OpenRSI-Index/pull/468) | 2026-12-16 |
| **sglang-omni** | [#3428 · Let MiniCPM-o replies finish naturally after input end](https://github.com/sgl-project/sglang-omni/pull/3428) | 2026-12-06 |
| **sglang-omni** | [#5031 · Fix missing Haru dependency in CPU unit test CI](https://github.com/sgl-project/sglang-omni/pull/5031) | 2026-12-06 |
| **sglang** | [#47680 · mem_cache: Skip Mamba checkpoint donation when slots are exhausted](https://github.com/sgl-project/sglang/pull/47680) | 2026-11-02 |

<sub>Public AI infrastructure contributions · Status checked 2027-01-02 · [Merged PRs](https://github.com/pulls?q=is%3Apr+author%3Ayihong-w+is%3Amerged+repo%3Asgl-project%2Fsglang+repo%3Asgl-project%2Fsglang-omni+repo%3Asgl-project%2Fsglang-neuron+repo%3Avllm-project%2Fvllm+repo%3AOpenRSI-Foundation%2FOpenRSI-Index+repo%3ALMCache%2FLMCache) · [Open PRs](https://github.com/pulls?q=is%3Apr+author%3Ayihong-w+is%3Aopen+repo%3Asgl-project%2Fsglang+repo%3Asgl-project%2Fsglang-omni+repo%3Asgl-project%2Fsglang-neuron+repo%3Avllm-project%2Fvllm+repo%3AOpenRSI-Foundation%2FOpenRSI-Index+repo%3ALMCache%2FLMCache)</sub>

<!-- contributions:end -->

<p align="center">
  <a href="https://github.com/yihong-w/llm-inference-lab">Inference Lab</a> ·
  <a href="https://github.com/sgl-project/sglang">SGLang</a> ·
  <a href="https://github.com/sgl-project/sglang-omni">SGLang-Omni</a>
</p>
