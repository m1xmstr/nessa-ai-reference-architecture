# Test who can use an experimental model

The [fictional science club](78-private-model-evaluation.md) uses an assistant to write a notice for a telescope night. A volunteer is testing a new model on a copy of the public schedule. The club also has a mailing tool that formats approved notices. Can the volunteer run the experiment without giving the mailing tool access to club notes?

This is a design exercise. The examples describe a fictional assistant and make no claims about live product access.

## Give readers a simple choice

The club offers three modes for the same request.

- **Fast** writes a short reminder from the confirmed facts.
- **Auto** handles everyday questions using an approved model.
- **Thinking** gives the assistant more time to check details, such as whether two sessions overlap.

All three modes use the same permission checks. Buying more capacity leaves those permissions unchanged. The volunteer needs a separate grant for the experiment. A separate decision governs which files the volunteer may read.

## Check the answer against the notice

The schedule says the telescope demonstration moved from Friday to Saturday at dusk. It says nothing about admission or registration. A useful answer is “The telescope demonstration has moved to Saturday at dusk.” A draft promising free admission fails even if it arrives sooner and fits the requested format.

Give the mailing tool only the approved notice. Check that it preserves the correction and has no access to drafts, club notes or the experiment. Use a preview during testing so no mail goes out.

## Try each permission separately

| Fictional check | Expected observation |
|---|---|
| A visitor, member or paying member asks for the experiment | The request ends before generation. Each can still request an ordinary reminder. |
| The volunteer chooses the experiment using the public schedule | The approved experiment runs. The volunteer can review the result. |
| The volunteer asks for another group's private notes | Reading the notes is denied even while the experiment is available. |
| The club withdraws permission while a draft is waiting | Recheck before work starts and before releasing the result. No experimental draft is returned. |
| The experimental computer goes offline | Explain the interruption and offer a fresh request in an available mode. Keep the private draft out of that request. |
| Independent review becomes unavailable | Show a retry message. No draft text appears, even briefly. |

## Explain who answered

Ask the volunteer to try four cases on a phone. Keep each explanation beside the question so the volunteer can tell which attempt it belongs to.

| What happened | What the volunteer sees |
|---|---|
| The request asks for another group’s private notebook. | “The assistant didn’t send this request to the model. Ask the notebook owner for access.” |
| A reviewed club guide answers a question about borrowing a telescope. | “Club guide” above the answer. The experiment never starts. |
| The generated notice contains a member’s private phone number. | “The assistant withheld this draft.” Keep the number out of the explanation. |
| The review service is unreachable. | “We couldn’t check this request. Please try again later.” |

Check the event record for the guide answer. It should show an approved passage and its source. A progress message claiming the model was working would mislead the volunteer.

## Tell saving and remembering apart

Two volunteers borrow the telescope on different nights. Both have permission to try the club’s assistant. Priya asks for a Saturday checklist, closes her browser and reopens the chat. She asks, “What should I pack for that night?” A useful check looks in two places. Does she see the original checklist in history? Does the next request include enough of the Saturday plan to understand “that night”?

| Try this in the fictional club | What to check |
|---|---|
| Priya reopens her saved conversation | The question and approved answer appear together. A follow-up can use recent exchanges from this chat. |
| Another approved volunteer tries Priya’s conversation | The volunteer cannot list, read, continue or delete it. |
| Priya chooses an unsaved question | Its input includes no Saturday plan. Reloading leaves the saved conversation unchanged. |
| Priya starts a different saved conversation | The assistant gets no previous checklist. |
| Priya deletes a chat while a reply is pending | The late reply cannot recreate the deleted conversation. |
| A save fails after review | The interface explains that saving could not be confirmed. No incomplete pair appears in history. |

A model’s input can hold less than the saved transcript. Test with a long checklist too. Compare the visible record with the small portion used for the follow-up. Keep test data fictional and record the outcomes without copying chat text into logs.

## Check the first visible word

A final screenshot can hide an earlier mistake. During this exercise the assistant can show progress while it prepares an answer. It holds the complete draft until an independent check approves it. Observe what appeared in order. A draft that flashes on screen and disappears still counts as a disclosure.

From the repository root, run the [offline example](../examples/model-access/check_examples.py) with Python 3.

```sh
python3 examples/model-access/check_examples.py -v
```

Nine tests check invented observations, including a mislabeled guide answer, a late approval and text that vanished before the final screen. They exercise the example checker only. To assess a real assistant, repeat the matrix in an isolated test environment and compare the expected outcome with what the user saw and whether generation actually started. Record the decision and event order without collecting draft text.

[Family AI safety patterns](FAMILY_AI_SAFETY_PATTERNS.md) · [Current product boundary](CURRENT_PRODUCT_BOUNDARY.md)
