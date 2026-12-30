# Which jobs fit on two computers?

[Open the interactive lab](https://m1xmstr.github.io/nessa-ai-reference-architecture/) · [View the offline HTML](../examples/club-computers/index.html)

After [moving telescope night indoors](82-interrupting-an-announcement.md), the science club wants a sky map for the projector. The host also needs to rehearse a private announcement and generate an illustrated sign pointing to the hall.

In this fictional exercise, each job runs entirely on one computer. Each computer handles one club job at a time. The club keeps some free memory in reserve so volunteers can still use the computers.

| Computer | Free now | Keep in reserve | Available for club work |
|---|---:|---:|---:|
| Booth | 10 GiB | 4 GiB | 6 GiB |
| Hall | 16 GiB | 6 GiB | 10 GiB |

The sky map needs **13 GiB** at its busiest point, including temporary work. The club has 16 GiB available across the two computers. The largest job either can take is 10 GiB. Set the map aside.

The rehearsal needs **6 GiB** and only the booth has permission to handle the private script. The sign needs **8 GiB** and uses public information. Start the rehearsal in the booth and draw the sign in the hall. Both fit at once.

## Change the cards

Give each computer a card showing the round number, its free memory and whether its software is ready. Check the card again when work starts. Cards expire at the end of the round. A fresh card cannot make a busy computer available for a second job.

Issue a new ticket for each attempt. To collect a result, the volunteer needs permission, the matching ticket and a current card for that computer. Tear up the ticket if the computer disconnects.

| Change one thing at a time | What should happen? |
|---|---|
| Someone opens another app. The booth now has 9 GiB free. | The rehearsal would dip into the reserve. Wait. |
| The booth has plenty of memory but its software is still starting. | Keep the script with the host. |
| A volunteer brings a card from the last round. | Ask for a card from this round. |
| The booth disconnects. A ready card arrives moments later. | Close the booth for the round. The hall can still draw the sign. |
| The booth returns next round and the host starts a fresh rehearsal. | Discard any late result from the first attempt. Only the new ticket can collect the new result. |

If the booth disconnects during rehearsal, tell the host “We lost contact with the booth. Try the rehearsal again when it reconnects.” Never copy the script into a request for the hall. If the host wants a public sign, start a separate request using the approved directions.

## What should the volunteer see?

A visitor and the host open the rehearsal menu. The visitor has no permission to rehearse, so the menu omits the booth whether it’s connected or offline. The host sees **Booth · Offline** and can check again. Once a fresh card confirms the booth is ready, the host can choose when to start. Checking availability never starts a rehearsal.

Try a harder case with the public sign. Give the booth 12 GiB free. After its 4 GiB reserve, it has exactly the 8 GiB the sign needs. The hall could also handle the sign. Select the booth, then disconnect it before handing over the job. Keep the draft with the volunteer. The hall gets the sign only if the volunteer explicitly selects it and starts a new attempt.

## Run the thirteen checks

From the repository root, run the [paper exercise in Python](../examples/club-computers/check_cards.py).

```sh
python3 examples/club-computers/check_cards.py -v
```

The exercise uses invented numbers, permission decisions and paper tickets. It runs offline with the standard library and never inspects a computer or processes a script.

For a real trial, measure peak memory on each computer while its usual apps are open. Run two harmless jobs together and check that the computers remain responsive. In an isolated test, disconnect the computer handling a made-up rehearsal. Check both computers’ task histories. The host should see the interruption, the hall should receive only the sign, and reconnecting should leave the interrupted rehearsal closed.

[Check access to an experimental model](80-assistant-modes-and-permissions.md) · [Keep unfinished work private](81-reviewing-posters-and-flipbooks.md)
