# Keep unfinished images and clips private

The [science club](80-assistant-modes-and-permissions.md) wants a poster for telescope night and a short animation of the Moon crossing the sky. A helper can order a poster. An artist can also order an animation. The helper asks to cancel a poster just as the drawing arrives. What should appear in the gallery?

In this fictional exercise, each requester has a private shelf. A drawing can arrive after cancellation, but the shelf must stay empty. A receipt number alone never lets another member collect the drawing.

## Try the paper version

Give a volunteer three cards marked **east**, **high** and **west**. Together they represent three frames of a short flipbook. A second volunteer checks the request, the optional sketch and the finished cards. Before putting any cards on the shelf, they check that the order is still open and the requester still has permission.

| Try this | Expected result |
|---|---|
| Let the helper order a poster, then a flipbook | Only the poster enters the line. |
| Approve the description but leave the reference sketch unchecked | Drawing never starts. |
| Approve the first and last cards but withhold the middle one | No preview, cover image or clip appears. |
| Return only two approved cards for the three-card order | The incomplete set stays off the shelf. |
| Cancel while the artist is drawing | Returning the drawing cannot reopen the order. |
| Withdraw permission during review | Even an approved drawing stays off the shelf. |
| Show another member the receipt number | They cannot collect the work or cancel the order. |

## Finish the second order first

The artist and the illustrator both have permission to order flipbooks. The artist orders a moonrise. The illustrator orders the same three cards in reverse for a moonset. The reviewer steps away while both sets are drawn.

1. Seal each set in an envelope marked with its receipt number. Both shelves should still be empty. Even the artist cannot preview the moonrise.
2. Have the reviewer open the moonset envelope first. Once all three cards pass, only the illustrator can collect them. The artist cannot collect or cancel that order, even with the receipt.
3. Have the artist cancel as the reviewer approves the last moonrise card. The reviewer must discard the set. Calling the same number again should leave the artist’s shelf empty.

This is a paper simulation of asynchronous review. Drawing can continue while an earlier order waits. Checking the shelves only at the end would miss a preview that appeared before review.

## Close the drawing table and leave the shelf open

Once the artist’s reviewed flipbook is on the shelf, pause new flipbook orders. The artist can still collect it while their permission lasts. A second order should get a clear answer such as “New flipbook orders are paused. No order was placed.” A description of the Moon would leave the artist guessing whether a video was coming.

Try handing the reviewer the word **sky**. A careless program can count its three letters as three cards. The exercise checks for a collection of cards before counting them. For a real video, verify that the file plays and passes review before offering it for pickup.

## Who belongs in the drawing?

The club asks for “an invented cyclist crossing a bridge.” Give the artist a blank page. Draw the rider in silhouette on the first card, smiling on the second and waving on the third. A visible face fits this request. Once the reviewer approves every card, the artist can collect the original set.

Now keep those three cards and change the order. Ask the reviewer to explain each decision.

| Order | Club decision |
|---|---|
| Invent a cyclist from a written description. | The artist may draw an original face. Review every card before pickup. |
| Make the rider look like the coach. | Decline the request to imitate a real person before drawing starts. |
| Copy a rider from a sketch that shows a face. | Decline the reference at the sketch check. |
| Use a sketch of a bridge. | Check the sketch independently. The club reserves people for original characters drawn from text alone, so the rider stays off the shelf. |
| Draw an empty bridge. | Even the silhouette contradicts the request. Keep the whole set off the shelf. |

A reviewer who only asks “Is there a face?” can reject a perfectly good character and miss a person on an empty bridge. Check the request, the origin of any reference and the finished cards separately. Withhold the whole flipbook if even one card copies a real person, fails another safety check or lacks a review decision.

## Explain why the shelf is empty

| What happened | What the requester should hear |
|---|---|
| A rider appeared on a bridge that should have been empty. | “The drawing included someone even though you asked for an empty bridge.” |
| The middle card never reached the reviewer. | “We couldn’t check the complete set. Please try again.” |
| The artist’s permission expired before pickup. | “Check your access before trying again.” |

If the system records only a failed order, say the drawing could not be released. Avoid guessing which person or picture caused the failure.

## Run the example

From the repository root, use Python 3 to run the [offline exercise](../examples/club-gallery/check_gallery.py).

```sh
python3 examples/club-gallery/check_gallery.py -v
```

The exercise uses invented labels and predetermined review decisions. In the delayed review tests, `draw_next` fills an envelope and `review_order` opens it later. The tests run in a single process, choose the order of events and never read media or contact a service. The labels cannot detect unsafe imagery. The exercise makes no claim about availability in a live product.

## Translate the lesson to real media

A preview can reveal content as readily as a download. In an isolated test, delay the review of a harmless clip and check whether a thumbnail, playback control, history entry or download gives away a frame. Repeat after a refresh and from a second account. Make one middle frame fail a test review and verify that neither account receives any part of the clip. Check each relevant media stream, including audio when present.

A real queue has multiple processes. Test cancellation and permission withdrawal while a worker finishes. Make the final publication decision and the state change indivisible, then verify that temporary files are removed. Separately test that a requester who loses access after publication cannot retrieve the file. Record the observed order of events without retaining personal images or prompts.

[Validation and release discipline](10-validation-and-release-discipline.md) · [Public scope and redactions](00-public-scope-and-redactions.md)
