# Test a model privately before changing a shared assistant

A school science club wants its assistant to read a chart and give one useful hint. Can a smaller model answer sooner without misreading the axes or revealing the answer?

This example is fictional. The file sizes and hashes illustrate a cache check. The benchmark numbers show how to make a release decision.

## Pin the whole model

Record the publisher, repository, full immutable revision, license text, intended use and compatible runtime version. Check that the license covers the intended audience. Keep evaluation-only models isolated. Inspect the chat template and confirm how the runtime accepts images. Use a reviewed local runtime and leave remote model code disabled.

The club needs weights, a tokenizer and a projector that turns the image into input the model can use. Each file gets its own expected length and SHA-256 digest from a trusted source. A matching filename alone proves little.

| Component | MiB | SHA-256 |
|---|---:|---|
| Weights | 3,072 | `04d6344e0f8f22d625e2cd838f12d59b8129859f94c30990f90b8eaad97e5967` |
| Projector | 512 | `9802df397c9679af0afd60a2cd511ba13319bdf7e2aa17f783419159133ac942` |
| Tokenizer | 1 | `ce2442b8b1c15414ca16f054e5331fc8019d24fd50813f43cc9881f7f19d765c` |

To reproduce these checksums, hash the indicated number of MiB filled with the single ASCII character `W`, `P` or `T` respectively. These byte patterns are test fixtures and cannot run inference.

## Count only missing bytes

The full set is 3,585 MiB. The cached weights pass verification and 128 MiB of the projector has arrived. The download still needs **385 MiB** (512 − 128 + 1). With 1,536 MiB free and a 1,024 MiB reserve, the club has 512 MiB available. That leaves 127 MiB for overhead if the runtime can reuse the weights in place.

Resume only when the source revision and byte range match the partial file. Verify each completed file in full before renaming it into the cache on the same filesystem. If a digest fails, isolate the file. Recalculate space before retrying or making a separate runtime copy.

## Compare the same task

Use ten synthetic charts with known answers. Alternate models on one device with the same charts, prompts, output limit and sampling settings. Record load time and time to the first visible token on the first request separately. For speculative decoding, test the same weights with prediction off and on. Compare elapsed time alongside accepted draft counts. Repeat each chart three times with the model resident. Count a chart as correct only when all three hints read the axes correctly and leave the final answer to the student.

| Illustrative result | Current model | Candidate |
|---|---:|---:|
| Median warm time to first token | 1.4 s | 0.9 s |
| Peak memory | 8 GiB | 6 GiB |
| Charts passing all three trials | 10/10 | 9/10 |

Before testing, the club required ten correct charts, no unauthorized access and a working rollback. The candidate swapped the axes on one chart. **Keep the current model.** Save the failing synthetic chart as a regression test.

For any later candidate, verify that an ordinary account cannot select the private model, an image containing instructions cannot trigger a tool, and input and output protections remain active. Test cancellation and recovery with the approved model. Record which checks passed, failed or remain untested before changing any shared route.

[More on verifying inference](67-verified-inference-and-operations-lessons.md) · [Family AI safety patterns](FAMILY_AI_SAFETY_PATTERNS.md)
