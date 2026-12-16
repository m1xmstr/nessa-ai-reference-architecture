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

## Count the space left for a reply

Give Priya a paper model with a context window of 40 tokens. Cover 29 spaces with instructions, recent chat and the new question. The answer can use at most 11 spaces. In this exercise the club also counts answer tokens against a weekly allowance.

| Weekly allowance left | Room for this answer |
|---|---|
| 3 tokens | 3 tokens |
| 0 tokens | 0 tokens |
| No weekly quota | 11 tokens |

Now add 6 tokens of background to the question. Even without a weekly quota, the answer has only 5 spaces left. Ask which problem a shorter question can solve and which one requires a fresh allowance.

## Check the first menu after sign-in

Try the [poster and flipbook exercise](81-reviewing-posters-and-flipbooks.md) on a shared tablet. The artist may order either item. The helper may order only posters. When both drawing tables are ready, sign out as the artist and sign in as the helper. Only the poster should appear among the actions available to start.

Pause the poster table and refresh. The helper now has no available orders even with no weekly quota. Reopen the table, then withdraw the helper’s permission while the poster form is open. Confirming that stale form must leave the queue empty. Check the order record separately from the menu.

## Check the first visible word

A final screenshot can hide an earlier mistake. For a public notice, the club holds the complete draft until an independent check approves it. Observe what appeared in order. A draft that flashes on screen and disappears still counts as a disclosure.

## Watch a private rehearsal

Priya also wants to see her packing reminder take shape. Let her preview reviewed sentences while the assistant is still writing. Keep this rehearsal away from the mailing tool. Use a made-up reminder with eight words.

> Bring binoculars and pencils. Meet Saturday at dusk.

Ask one volunteer to watch the writer and another to watch Priya’s screen. Pause the writer after word five. What can Priya read before anyone releases the pause?

| Words written | Words approved so far | Words visible | What Priya can read |
|---:|---:|---:|---|
| 3 | 0 | 0 | A progress message only |
| 5 | 4 | 4 | Bring binoculars and pencils. |
| 8 | 8 | 8 | Both sentences |

The decisive observation is that the writer produced three more words **after** Priya read the first sentence. For a control, let the writer finish all eight words before showing the first four. The two screens look identical at the end. Only the first trial demonstrates live generation.

Have the reviewer check the whole exchange before saving. Priya should see **Saved** only after her account has a complete question and answer. Reopen the conversation as Priya, then as Eli, who also has permission to try the experiment. Only Priya should find it. Repeat in temporary mode and verify that neither volunteer gets a new history entry.

Now stop the writer during the pause or withdraw permission. The preview should clear and the saved conversation should stay unchanged. If confirmation goes missing after a save, tell Priya to check history before trying again. A missing confirmation leaves the outcome uncertain.

An early sentence can reveal something sensitive even when the full draft would fail review. Use a rehearsal only when the approved portion is safe on its own and in context. Keep the complete review before display for material that needs it.

## Run the checks

From the repository root, run the [offline example](../examples/model-access/check_examples.py) with Python 3.

```sh
python3 examples/model-access/check_examples.py -v
```

The tests use invented observations, including a stale menu, a mislabeled guide answer, a late approval, a simulated typing effect and a save credited to the wrong volunteer. Counts alone cannot detect a changed word or prove what a real service stored. In an isolated trial, compare the actual fictional text on both screens and reopen history with each test account. Keep only the counts, decisions and event order in the test record.

[Family AI safety patterns](FAMILY_AI_SAFETY_PATTERNS.md) · [Current product boundary](CURRENT_PRODUCT_BOUNDARY.md)
