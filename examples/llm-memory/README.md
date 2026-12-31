# How much memory will this chat need?

[Compare context lengths](https://m1xmstr.github.io/nessa-ai-reference-architecture/memory/) or open `index.html` offline. All starting numbers are fictional. **Copy scenario link** lets someone reproduce your inputs on the hosted page. The link includes the nine numbers in the URL fragment. Anyone with the link can see them.

## Try this experiment

Start with 16 GiB of memory, 9 GiB of loaded weights and 4 GiB set aside. Leave the model settings alone. Change the tokens per chat, then the number of parallel chats.

| Chats × cached tokens | KV cache | Total with reserve | Result |
| --- | ---: | ---: | --- |
| [1 × 8,192](https://m1xmstr.github.io/nessa-ai-reference-architecture/memory/#16,9,4,1,8192,32,8,128,2) | 1 GiB | 14 GiB | 2 GiB left |
| [1 × 32,768](https://m1xmstr.github.io/nessa-ai-reference-architecture/memory/#16,9,4,1,32768,32,8,128,2) | 4 GiB | 17 GiB | 1 GiB over |
| [2 × 32,768](https://m1xmstr.github.io/nessa-ai-reference-architecture/memory/#16,9,4,2,32768,32,8,128,2) | 8 GiB | 21 GiB | 5 GiB over |

## Adapt it to your model

1. Choose one memory pool. Count unified memory once. Use loaded weight memory in GiB. A file’s size on disk can differ.
2. Budget for other applications, system use, working buffers and a margin for spikes in that pool.
3. Use the number of tokens the runtime actually caches per chat, including any preallocation. Set parallel chats to the number of independent sequences. Expand **Model settings** and match your full-attention model’s layers, key/value heads, dimension per head and cache precision.
4. Test with a representative prompt and output in your own runtime. Watch peak memory and check the model’s context limit before committing to hardware.

For keys and values of the same size, each cached token in one sequence uses `2 × layers × KV heads × head dimension × bytes per element` bytes. The calculator counts weights once and assumes equally long independent sequences. With the example’s 32 layers, 8 KV heads, dimension 128 and 16-bit elements, each token uses 131,072 bytes. A 3 GiB budget for cache holds at most 24,576 such tokens in one sequence.

This approximation does not cover sliding windows, multi-device placement, offloading, cache quantization metadata, prefix sharing or compressed attention. See Hugging Face’s [cache arithmetic](https://huggingface.co/blog/kv-cache-quantization) and [cache strategies](https://huggingface.co/docs/transformers/en/kv_cache).

## Check the calculator

Run `node --test examples/llm-memory/check.mjs` from the repository root using Node.js 20 or later. The checks use only built-in modules. For a separate placement puzzle, [try placing three jobs on two computers](https://m1xmstr.github.io/nessa-ai-reference-architecture/).
