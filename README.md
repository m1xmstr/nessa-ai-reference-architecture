# TryNessa AI reference architecture

How do you run a private AI assistant across an OpenShift cluster and computers that people still use every day? These diagrams, sample manifests and offline tests explain how [TryNessa](https://www.trynessa.com/) approaches model placement, access and recovery.

**[Estimate local LLM memory](https://m1xmstr.github.io/nessa-ai-reference-architecture/memory/)** · [Two-computer lab](https://m1xmstr.github.io/nessa-ai-reference-architecture/) · [Architecture diagrams](docs/12-architecture-diagrams.md) · [Hardware choices](docs/14-hardware-and-model-lab.md) · [All guides](docs/README.md)

[![The booth can spare 6 GiB and the hall 10 GiB. Can either computer draw a sky map that needs 13 GiB? Open the interactive lab.](examples/club-computers/memory.png)](https://m1xmstr.github.io/nessa-ai-reference-architecture/)

## Can a longer chat run out of memory?

A fictional 9 GiB model fits on a 16 GiB machine with 4 GiB reserved and 8,192 tokens cached. [Switch to 32,768 tokens](https://m1xmstr.github.io/nessa-ai-reference-architecture/memory/#16,9,4,1,32768,32,8,128,2) to see what changes. Adjust the model, try two chats at once or copy a link to your scenario. [See the math and run it offline](examples/llm-memory/).

## Try one change

In the [two-computer lab](https://m1xmstr.github.io/nessa-ai-reference-architecture/), raise the hall’s free memory from 16 to **19 GiB**. After its 6 GiB reserve, the sky map fits. Now disconnect the booth. Why can the hall draw the map but still refuse the smaller, private rehearsal?

The example uses fictional workloads. Each job must fit on one permitted host. Run it in your browser or open [index.html](examples/club-computers/index.html) locally after cloning. You need no account, GPU or cluster.

## Run the checks offline

With Git and Python 3 installed, try the 13 scheduling checks from a terminal.

```sh
git clone --depth 1 https://github.com/m1xmstr/nessa-ai-reference-architecture.git
cd nessa-ai-reference-architecture
python3 examples/club-computers/check_cards.py -v
```

These four exercises use the Python standard library. They simulate decisions with invented data. They never call a model or query a device.

| What happens when… | Read the exercise | Run from the repository root |
| --- | --- | --- |
| A disconnected host returns an old result? | [Placement and permissions](docs/83-two-club-computers.md) | `python3 examples/club-computers/check_cards.py` |
| Someone switches accounts during a private preview? | [Model access and history](docs/80-assistant-modes-and-permissions.md) | `python3 examples/model-access/check_examples.py` |
| A review arrives after someone cancels a clip? | [Media review](docs/81-reviewing-posters-and-flipbooks.md) | `python3 examples/club-gallery/check_gallery.py` |
| A voice announcement changes mid-sentence? | [Interruptions](docs/82-interrupting-an-announcement.md) | `python3 examples/club-announcer/check_announcer.py` |

## Apply the ideas to your own stack

- **Homelab builders** can compare [AMD Strix Halo and Apple Silicon](docs/14-hardware-and-model-lab.md), then [test a model change](docs/78-private-model-evaluation.md).
- **Platform engineers** can explore [how OpenShift AI and Ansible fit together](docs/48-red-hat-platform-deep-dive.md), inspect the [KServe and OpenShift YAML](examples/openshift/) and adapt a [health check playbook](examples/aap/).
- **Operators** can compare [OKD, Kubernetes and AWX](docs/71-upstream-platform-options.md) and try a [deployment readiness worksheet](docs/70-deployment-readiness.md).
- **Teachers and families** can [spot a plausible but incorrect school reminder](docs/85-two-answers-to-one-notice.md) or [plan telescope night](docs/84-get-ready-for-telescope-night.md).

The [full field guide](FIELD-GUIDE.md) preserves the hardware notes, design history and archived experiments. The [public scope](docs/00-public-scope-and-redactions.md) excludes the hosted application source, live configuration and user data. Adapt the samples before deploying anything.

## Contribute

If you want to revisit the exercises, star the repo. To hear about new lab releases, choose **Watch → Custom → Releases**.

Which failure would you test next? [Open an issue](https://github.com/m1xmstr/nessa-ai-reference-architecture/issues/new) with a fictional example, the result you expected and what happened. Leave out logs, secrets, real names and private infrastructure. Contact the maintainer privately via [TryNessa](https://www.trynessa.com/) for sensitive reports.

[Contribution guide](docs/11-contributing.md) · [Apache 2.0 license](LICENSE) · [Notice](NOTICE) · [Attribution](docs/12-license-and-attribution.md)
