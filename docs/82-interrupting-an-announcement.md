# Can the announcer stop in time?

Rain has changed the [science club’s telescope night](81-reviewing-posters-and-flipbooks.md) plans. A volunteer starts reading “Welcome. Meet outside.” After “Welcome,” the host interrupts to move everyone into the hall. The second sentence is already waiting to play.

A useful test asks what people actually heard. A screen that now says “Meet in the hall” can look correct even if the loudspeaker also played the old directions.

## Try it with index cards

One person plays the host, one reviews announcements and one reads them aloud. Give each new question a numbered ticket. Write each sentence of the answer on a separate card carrying the same number. Review the entire announcement before handing any card to the reader.

1. Approve the two cards for ticket 1. Read “Welcome.”
2. Interrupt the reader. Remove the unspoken card and issue ticket 2.
3. Approve “Meet in the hall” for ticket 2. Before reading it, hand the reader a late card for ticket 1.
4. The audience should hear exactly “Welcome. Meet in the hall.” The late card must neither play nor displace the new card.

Repeat with the interruption **during review**. Even if the reviewer eventually approves ticket 1, the reader should have no cards from it.

## Give the reader a copy

The club prints `**Meet in the hall.** [2]` on a notice. The stars mark emphasis. The number points to a footnote about the room change. The next line says `Use door [3] by the stairs.` That number matters to anyone looking for the door.

1. Ask the reviewer to check the full printed notice. Keep the original on the board.
2. Make a reading copy. Remove the paired stars and the footnote after the period. Keep the door number. The reader should still be silent.
3. Ask the reviewer to check the complete reading copy. If approved, the audience should hear “Meet in the hall. Use door three by the stairs.”
4. Repeat with the reviewer declining the second copy. No part of the notice should play. Repeat once more with the host interrupting during that second check.

This exercise uses the club’s narrow printing convention. It keeps the brackets around the door number on the card. A volunteer can read it aloud, but a speech engine may struggle with those characters. Check the actual sound on the device.

## Listen for the last card

The stand holds two cards per page. Review all five cards together, then ask the host for permission before reading each page.

| Page | First card | Second card |
|---|---|---|
| 1 | Welcome. | Come inside. |
| 2 | Find a seat. | Look up. |
| 3 | Count the stars. | — |

Have a listener write down each sentence. A complete reading ends with **Count the stars** and includes every sentence exactly once. The last page has just one card, so a reader waiting for a pair will miss the ending.

Repeat with permission withdrawn before page 2. The listener should hear only “Welcome. Come inside.” The reader discards the remaining cards and turns off the microphone.

Now try replacing the announcement while the reader waits. A late decision on the old ticket can neither restart it nor silence its replacement.

## Run the exercise

Run the [offline Python example](../examples/club-announcer/check_announcer.py) from the repository root.

```sh
python3 examples/club-announcer/check_announcer.py -v
```

The exercise uses paper labels and invented permissions. It needs no packages, microphone, network, real account or speech model. A list called `heard` stands in for a volunteer writing down the announcement. The example never records sound.

| Variation | What to check |
|---|---|
| The host declines microphone permission | Capture never starts. |
| The host chooses dictation | The words stay in an editable draft. The microphone turns off and no answer plays. |
| A decision is missing, delayed or unclear | The first sentence stays silent until the whole answer passes. |
| Someone edits an approved card | The reader uses the exact approved wording. |
| The room closes or access is withdrawn | Capture stops and waiting cards are discarded. |
| A connection drops and the host rejoins | An old answer cannot play in the new session. |

## Where the paper test stops

Compare a fixed voice sample with a full announcement on the same device. If the sample plays but the announcement fails, test one plain sentence, then add emphasis, a second line and a footnote one at a time. Listen through the last word. A working sample alone cannot tell you whether the host can hear a complete answer.

On a real device, an audio buffer may hold sound after a request has been cancelled. Check both the browser’s microphone indicator and the speaker. Use a made-up announcement, interrupt it mid-sentence, switch tabs, and repeat after a disconnect. Watch for unexpected recording after exit, echoes that trigger a new turn and sounds that start after cancellation. Try small phone speakers as well as headphones.

Measure from the end of the question to the first **audible** reply. Separately record the time to a transcript, an approved answer and the first playable audio. Test a fresh start and a warmed-up session, and count failed attempts. Timing those events needs no recordings or personal transcripts.

[Review a draft before display](80-assistant-modes-and-permissions.md) · [Validation and release discipline](10-validation-and-release-discipline.md)
