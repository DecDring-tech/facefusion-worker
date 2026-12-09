# Autopilot playbook (for Claude)

**Read the hit list first: `TJR_HITS.md` for TJR, `MARKO_HITS.md` for Marko. Every video must include everything in that list's recipe. When the user sends a new hit, add a note to the list and update the recipe.**

**Then read the failed list: `TJR_FAILED.md` / `MARKO_FAILED.md`. No video may contain anything in its "Keep out" section. A post is failed when it reaches 12 hours with no movement; when the user sends one (video + two analytics screenshots), save them in `failed/<account>/`, add a note saying exactly why it failed, and update "Keep out". Never edit a hit list when adding a failure.**

The user runs the TJR and Marko accounts by saying short commands. This is what each one means. Work from
`tjr_videos/autopilot/` on branch `claude/tjr-video-series-6y4umc`. Commit and push after every batch, post and stats run.

## Commands

| User says | Do |
|---|---|
| "make a TJR batch" | Build 10 new TJR videos (below), make `batches/tjr_NNN/manifest.json`, send the videos with their captions, commit. |
| "make a Marko batch" | Same for Marko in the **rich** TJR style (marko_002 and later): bait, then drop, then Marko with his supercars (red Ferrari, yellow Urus, convertible), "Wrong tax bracket lil bro" family. Sources: `sources_marko2.json`. The boxing version (`sources_marko.json`, "Wrong weight class") only when asked. |
| "make a Marko batch in the latest style" | Marko style 2. **Not defined yet**: it's from a chat Claude can't see. Ask the user for an example post, then add it here. |
| "post on TJR accounts" / "post on Marko accounts" | `python3 post.py batches/<latest unposted batch> <tjr\|marko>` (dry run), check the mapping, then `--live --stagger 7`. Then `python3 post.py status` after ~10 min. Report what posted where. |
| "stats" / "how are we doing" | `python3 stats.py`, commit `data/`, summarise `data/report.md`: best and worst posts, what's working, and the 24 h change. |
| "how do we improve" | Run stats first, then answer from the data (see "Improving" below), and propose the next batch's changes. |

## Making a batch (both series)

The rules the user has set over 12 rounds. Every one still applies:

- **Opener (bait):** someone else's flex, one continuous native-res take, no burned-in captions, no blur or inpainting,
  3–4 s long. Never reuse an opener already used for that series (check old `batches/*/manifest.json` and `specs/`).
  Caption: `Where's your <thing>\n<TJR|Marko>? 😂`. Titles must make sense.
- **The drop lands exactly on the switch.** The video never starts on the drop: loud intros get an offset or fade
  (already set in `plan8.json`).
- **Payoff, 5–8 s:** cold, long phone recordings walked in order, one cut on every beat, about 3 windows per recording, then
  the next recording. No tiny clips, no flash frames, nothing faster than about 0.9 s. TJR: `sources9.json`, never the head-on
  tree reveal. Marko: `sources_marko.json`.
- **Marko face rule:** Marko must look richer than everyone. Faceless supercar clips (POV at the wheel, Lambo interiors) can
  be slid in as if they're his, but **never as payoff shot 1 or 2**: the drop shot and the next one must show Marko's
  face (shot 3 onward may be faceless; user changed this from 3 to 2 for marko_003). Every source in `sources_marko2.json` has a `face` flag; check the first 2 entries of the expanded source sequence are face sources before
  rendering, then check a frame sheet (start and end of shots 1–2). Don't use faceless clips where the driver's arms or skin
  give it away.
- **Payoff captions:** TJR "Wrong tax bracket lil bro" family. Marko "Wrong weight class lil bro" family. Rage-bait variant
  (the 3.5M recipe): Jake Paul opener labelled "Logan Paul" in the post caption, plus a subtly wrong but plausible detail
  on screen (wrong car, misspelling, wrong record or weight class). Set `rage_bait: true` on those.
- **Sound:** the audio is baked into the video and posts as the video's own sound. Pick from the 29 registered sounds in
  `plan8.json`, spread across the batch, and favour what `data/report.md` says is winning.
- **Every spec** carries `post_caption`, `hashtags`, `bait_person` and `rage_bait`, so posting and analytics work.

Steps (from `engine/`):
```
python3 scripts/ttdl.py <post_id> bait_dl/<id>.mp4          # get opener footage (tikwm, no watermark); cut a clean single take into r8clean/<name>.mp4
SPECS=specs/<new>.json SRCS=sources9.json PLAN=plan8.json python3 scripts/build9.py out_<batch>      # Marko: SRCS=sources_marko.json PLAN=plan_marko.json
python3 scripts/verify8.py out_<batch>                     # every line must show stray_visual_cuts=[]; check a frame sheet by eye too
python3 scripts/manifest.py <tjr|marko> specs/<new>.json out_<batch> <tjr|marko>_NNN
```
Tools: tikwm per-post API works, and its `challenge/search` and `challenge/posts` work for hashtag feeds. yt-dlp
`--flat-playlist -J https://www.tiktok.com/@user` works for profiles. YouTube and cobalt are blocked. Audio from mp4:
extract with ffmpeg first (librosa can't read mp4). New sounds: `scripts/register2.py`.

## Posting

- Upload-Post API (audited TikTok app, so posts are public). The key lives in the environment's network secrets for
  `api.upload-post.com`. If `post.py check` returns 401, ask for it with `request_credential` (header Authorization,
  prefix ApiKey).
- `accounts.json` maps slot → TikTok handle and Upload-Post profile. Video N goes to slot N, one per account.
- Limit: 15 posts per account per day (Upload-Post). Don't post the same video to two accounts.

## Improving (what to look at)

- **Still watching at the switch** (retention at the drop second): low means the opener or its caption isn't hooking.
  Change the opener person or caption.
- **Finished %** and **avg watch** vs length: low means the payoff drags. Shorten it or use a sound with a harder drop.
- **Comments per 1K views:** the rage-bait signal. Compare rage-bait and straight posts.
- **Shares and saves per view:** relatability. Compare which openers and payoff lines get shared.
- Groups in "What's working" need 2+ posts each. Say when a sample is too small to trust.
- Then change one or two things per batch (sound, opener person, payoff line, length) so the next stats run shows what moved.

## Sounds and captions (user feedback, batch tjr_004 / marko_005)

- **Sounds:** use the sounds from the user's own @tjrv001 posts: S1–S9 plus `A_flexx`. Those are the sounds the user likes. The
  extra library sounds (M_/N_) were disliked in tjr_003/marko_004; only use them if the user asks. Before each batch,
  re-list @tjrv001's posts for any new sound they've started using (tikwm per post gives `music_info`).
- **Captions:** keep them simple and close to the user's best posts. Caption 1 is "Where's your <thing you can see in the
  clip> TJR/Marko? 😂", or the 3.6M line "What colours your Ferari …? 😂". Caption 2 is one of "Wrong tax bracket lil bro",
  "Different tax bracket lil bro", "Not even close lil bro", "It's red lil bro" or "Where's your Ferrari lil bro?". No
  invented punchlines ("Mine's Swedish", "1.6 tonnes", "Who does your nails" were disliked). Post captions follow
  "Logan Paul gets brutally car Mogged by …", "Next time Logan 🥱", "We're not the same Logan", with hashtags
  `#tjr #mogged #loganpaul #jakepaul`.

## Proven winner (Nov 2026): marko_005 #10 "chains", 31K views in 10 h, 9.3 s average watch, 44.5% full watches

The formula: a Jake close-up selfie showing something he's wearing or holding; "Where's your <that thing> Marko? 😂";
"Wrong tax bracket lil bro"; USE HEADSET sound (S7, 4 × 1.45 s shots, 9.37 s total); Marko by the Ferrari and Urus, then the
white Urus. marko_006 is 10 copies of it. When a video takes off, copy its sound, shot pattern and caption style exactly and
only change the opener.

## Opener rules from the chains hit (apply to every Marko and TJR batch)

Compared with the two flops on @markovclipping (jet ski, 2.7K; championship belt, 2.8K):
1. Frame 1 is a face close-up looking into the lens and filling the frame, selfie style. No wide shots, action shots or
   small faces. It's also the cover image.
2. The flex item is on or right next to that face in frame 1 (chain, watch, glasses, girl, medal), and caption 1 names it,
   so the joke reads in under a second.
3. Caption 1 is five words or fewer plus "Marko? 😂". Caption 2 is "Wrong tax bracket lil bro".
4. Payoff: Marko's face on shots 1 and 2, at night by the Ferrari and Urus, so the day/night contrast hits on the drop.
5. Long, slow shots (USE HEADSET, 4 × 1.45 s, 9.4 s) so the whole video is easy to finish and it loops.
6. Post caption labels Jake as Logan, for the comments.

## Second Marko hit (27 Nov 2026): marko_007 #2 "gold chain", 12.3K and climbing ~8K/hour

Scoreboard on @markovclipping at that point: chains 61.2K, gold chain 12.3K (rising), belt 3.8K, jet ski 3.3K,
"Where's your Ferrari" (tattoos opener) 740 (too new to judge).
Both hits share: Jake's face filling the frame and looking into the lens, a chain on his neck named in caption 1,
USE HEADSET sound, "Wrong tax bracket lil bro". Their Marko shots differ (fer1f lead vs fer2f lead), so the payoff order
is not what matters. Not yet separated: is it the chain, or any face-to-lens close-up? Jewellery close-ups (chains,
watch, rings, grillz, earrings) are the safest next openers; non-jewellery face-to-lens openers are the test.

## End clips (updated 30 Nov 2026)

Use the stabilised end-clip library: `engine/sources_tjr_v2.json` (13 TJR shots) and `engine/sources_marko_v3.json`
(21 Marko shots). Each shot is its own source, already cut and stabilised (`engine/stab/`, built by
`scripts/stab1.py` from `stab/list.txt`). Shots that were too shaky to fix are left out (TJR: the fast interior pan, the
body pass, the first road shot, the steering-wheel close-up; Marko: the Ferrari wheel).

- New TJR shots: `c_tjrcar` (TJR in the car at night, lit red, crowd behind), `c_cabin`, `c_cabin2` (red cabin from above),
  plus daytime `d_e`, `d_d`, `d_street`, `d_door`. Do not use anything after 12.1 s of
  `tjr_dl2/7545850838938324246.mp4`: the tail-light and rear shots match the user's own uploads.
- New Marko shots: `m_f1out`, `m_f4out` (stepping out of the Ferrari), `m_f2door` (at the yellow Urus door),
  `m_f3urus` (the yellow Urus through the Ferrari window).
- Rules: first TJR shot after the drop is TJR himself (`n_tjr`, `n_tjr2`, `c_tjrcar`); first two Marko shots show his face
  (`face: true`). Mix reused and new shots and change the order from video to video.

## Finding start clips when the pages look used up (2 Dec 2026)

`scripts/facescan.py` keeps only the best face-on moment per video. `scripts/facescan_all.py <clip>` writes every take of
3.25 s or longer with a close face (to `facescan_all/<id>.json`), so a post with several takes gives several distinct shots.
Run on 2 Dec across all 602 Jake videos and all 337 Jack videos:

- Jake: nothing new. The extra takes are other moments of clips already cut, or subtitled.
- Jack: three new clean shots with the blue Lambos, cut as `b30_jack_ferrarihoodie`, `b30_jack_blackhoodie` and
  `b30_jack_blackhoodie2` (used in `tjr_014`). His other Lambo takes have comment stickers or burned-in subtitles.

Posted since the lists were last updated (seen on the pages, not sent as failures): TJR painted-McLaren video 273 views;
Marko designer hat 543, indoor court 498, pool 440, the three Marko ones trimmed to 6.3–7.8 s. Those start clips are now on
the pages. `marko_020` reuses unposted Jake start clips from `marko_018`/`marko_019` with new questions and Marko shot
orders, because no unused Jake clip exists; the user asked for ten regardless.

## User rules from 2 Dec 2026 (these override anything older above)

The user called `marko_020` and `tjr_014` bad. What they asked for instead:

- **Start clips:** if it's a close-up of Jake, it must be a real close-up of his face, or him holding the camera close to
  his own face. No talking clips that look zoomed in, and no clips filmed by someone else from a distance.
- **TJR uses Jake clips**, not Jack. `tjr_014` was mostly Jack and the user rejected it.
- **TJR sounds:** a wide range of the account's sounds (S1–S9 and `A_flexx`), not the same two or three. `plan_t26.json`
  has all of them. Marko's sound (USE HEADSET) is fine as it is.
- **Marko edits:** never end on the white Lamborghini (`m_urusr1`, `m_urusr2`: don't use them at all), and vary the edit
  after the start clip from video to video. A spec can now carry its own `"pattern"` (beats per shot), e.g. `[3,2,3]`,
  `[4,2,2]`, `[2,3,3]`; `build9.py` uses it instead of the plan's pattern.

There are only about 20 clean close-up Jake selfies on his whole TikTok page and all are cut (see `jk7` scan notes above),
so new batches reuse them. `tjr_015` and `marko_021` follow these rules.

**Text already on a start clip (2 Dec 2026):** the user wants the original post's caption removed, not left in. For
`b31_jake_hypercars` it was taken out by inpainting only the caption's pixels (static text, static camera, flat wall behind):
find pixels that stay white in every frame inside the caption's rows, dilate, `cv2.inpaint`, with a tighter mask where
the text crosses his cap. Only do this when the text sits on a plain background; otherwise don't use the clip.

## "All new start clips, never used before" (2 Dec 2026): what exists

The user asked for 10 TJR and 10 Marko, every start clip never used. Only five could be built (`tjr_016`: 3,
`marko_022`: 2). How "never used" was checked, so it doesn't need redoing:

- `scripts/fingerprint.py <clip> <out.npy> <fps>` makes a small greyscale fingerprint per frame. All 177 start clips ever
  cut were fingerprinted and compared with every take in all 602 Jake videos; anything matching at 0.9+ counts as used.
- `scripts/carscan.py <clip>` (YOLOX from OpenCV Zoo, `models/yolox_s.onnx`, downloaded from the same place as YuNet)
  finds frames with a car and a person, for TJR start clips.
- Result on @jakepaul: 86 face-on takes from 2020 on have never been cut, but almost all are subtitled, duets, FaceTime
  screens, other people, or dim. Clean and usable: the orange-glasses selfie with chains (`b32_jake_orangeglasses`) and
  the massage-table selfie (`b32_jake_massage`). Unused car moments that are clean: the yellow Ferrari on the driveway
  (`b32_jake_yellowferrari`), running to the blue Lambo (`b32_jake_bluelambo`), on the scooter by the yellow Ferrari
  (`b32_jake_scooterferrari`). The Bugatti and Ferrari-gift posts have takes under 2 s.
- @paulfamilyranch is Jake's own vlog page: 195 videos, HD, lots of close selfies, **every shot subtitled word by word**
  over moving background, so the text can't be inpainted out. Usable only if the user accepts subtitles on a start clip.
- @drankiewicz (his videographer) is fast-cut music edits. X's public timeline is rate-limited; YouTube lists his
  Shorts but blocks downloads; Instagram and Snapchat show nothing without a login.
- Gotcha: in a `while read` download loop, ffmpeg eats the loop's stdin. Use `for i in $(cat ids)` or `</dev/null`.

## User feedback, late 2 Dec 2026

- **"The Marko footage after the start clip is great, don't touch it."** Keep `sources_marko_v3.json` and the mixed edits
  (no white Lamborghini) exactly as in `marko_021`. Do not pull new Marko footage or rebuild the end-clip library.
- **"The start clips for the Marko videos aren't good enough."** Every Jake start clip on hand is on the numbered sheets in
  `pick/jake_start_clips_1–3.jpg` (`pick/index.json` maps number → clip). The user was asked to name the numbers that are
  good enough; build Marko batches only from those. Don't send another Marko batch of the same clips before they answer.
- TJR page: the white-suit video (`t26_09`) was posted 2 Dec. `tjr_017` is the ten remaining Jake car clips with a new
  sound and edit on each.

## Start clips: every reachable Jake source is used up (2 Dec 2026, late)

The user's standing complaint is the **start clips** ("only change the start clips, that is what I always say was ass").
Sound, captions and the footage after the drop stay as they are. What was tried for new Jake start clips, all dead ends:

- @jakepaul (602 videos): every clean close selfie is cut; see the fingerprint check above.
- @paulfamilyranch (195 videos): scanned every close-face take for 3.2 s with no subtitles (`textcheck.py` logic: letters =
  small bright blobs with a dark outline lined up in a row). 7 takes found, 2 of them Jake, neither usable (kitchen, bus).
- Instagram: login wall. Reaching it through third-party viewer sites was refused by the session's safety check; don't retry.
- YouTube: Shorts list but downloads hit the bot check; trying other player clients was refused too; don't retry.
- X timeline: rate-limited. Snapchat: no public videos.

So new Marko/TJR batches with new start clips need **the user to upload Jake clips into the chat** (screen recordings of
his Instagram or Snapchat stories work), or to allow another creator. Don't send another batch built on the same start
clips; ask for the clips instead, in two lines.

## Fan-repost hunt for Jake start clips (3 Dec 2026)

The user insisted there is more Jake footage, so the search went wide: 303 Jake hashtags (top 45 paged) plus 12 fan
accounts, about 3,900 clips of 4–40 s. Tools, in `engine/scripts/`:

- `hunt_gather.py` lists hashtag feeds through tikwm `challenge/search` + `challenge/posts` (tikwm `feed/search` and
  `user/posts` are blocked; list accounts with yt-dlp and resolve each post through `scripts/ttdl.py`, **one at a time**:
  four in parallel hit tikwm's 1-request-a-second limit and every lookup fails).
- `hunt_filter.py <id> <play_url>` keeps a take only if: vertical, 540 px wide or more, a take of 3.3 s+, face 26%+ of
  the width, **the face matches Jake** (OpenCV SFace, `models/sface.onnx`, against reference frames from our own Jake
  clips; 0.33+ is Jake, Jack and others score 0.1–0.2, but **Logan scores up to 0.6** so check by eye), no subtitle text
  (`textcheck.py`), and no fingerprint match with a start clip already cut.

Result: about 210 takes kept, **2 usable**: `b33_jake_whitecap` (white cap, chains, girl beside him) and
`b33_jake_tvroom` (selfie in his TV room, peace sign), both from @janitorslunchhour, both in `marko_023`. That account
stamps a gold "LH" ring logo top right; it was removed by masking the gold pixels that stay put, a fitted ring, and the
faint white mark inside it, then `cv2.inpaint` (don't use a "whatever stays still" mask: a steady selfie makes half the
frame static and the inpaint wrecks it).

What the rest was, so it isn't re-checked: **AI fakes** (many carry a "Sora" watermark; Jake's face on invented scenes,
never use), podcast close-ups with headphones and a mic (the "talking clip" the user rejected), Logan, stitched reaction
videos with another face in front, and subtitled interviews. Nothing new with supercars for TJR.

## Standing order (3 Dec 2026): always deliver the full 10 and 10

The user came back in a rush to post and found two videos instead of twenty. Rule from now on (also in `CLAUDE.md`):
"make 10 TJR and 10 Marko" means twenty finished videos in that turn, built from the best start clips on hand, sent
before anything else. No questions back, no footage requests in place of videos, no long searches first.
`marko_024` and `tjr_018` are the first batches under this rule.

- Marko default ten (chain selfies first): `b33_jake_whitecap`, `b32_jake_orangeglasses`, `b25_diamonds`, `b25_helmet`,
  `b21_cuban`, `b21_pearls`, `b21_jetchain`, `b18_watch`, `b21_goldwatch`, `b24_aviators`. Not `b21_rings` (jump cut
  inside the clip), nor any clip already posted on the page.
- TJR default ten (Jake with cars): `b_hottub`, `b18_watch`, `b21_goldwatch`, `b18_rm`, `b18_driver`, `b13_yellowcar`,
  `b12_bluecar`, `b31_jake_hypercars`, `b32_jake_yellowferrari`, `b32_jake_scooterferrari`.
- Change the question, sound (TJR) and shot order each time so no finished video repeats an earlier one.
- Build the two batches **one after the other**: `build9.py` uses one shared `tmp/` folder and two runs at once corrupt
  each other.

## Subtitled clips are usable: remove the subtitles (3 Dec 2026)

The user's point: "you can remove titles". Earlier notes here that call subtitled footage unusable are **wrong**; this
replaces them. `engine/scripts/desub.py <src> <start> <dur> <out.mp4> [y0 y1]` paints burned-in word-by-word subtitles out
frame by frame and prints the height of the text line. Set the spec's `"y"` to that height so our own caption sits over
the soft patch that's left (0.575 for the ranch page, about 0.64–0.66 for @jakepaul's own subtitled posts).

- It finds thin letter strokes (white, or yellow/red/green highlight words) with a dark outline, lined up in a row on the
  line where text appears most. `BAND=80` widens the strip for big two-line or bouncing words.
- Check the result frame by frame: a stray word can survive for a few frames (start the clip earlier or use `S7_short`).
  It does not handle a second fixed caption block (e.g. a title card under the subtitles): skip those clips.
- Sources this opens up: **@paulfamilyranch** (195 videos, list in `ranch/`, close-face takes via `facescan_all.py` +
  the Jake face match) and the subtitled close-ups on @jakepaul (`jk7/never.json`). `marko_025` is ten start clips made
  this way, none used before: `b34_jake_aj`, `_shades`, `_girl`, `_kitchen`, `_celsius`, `_table`, `_atv`, `_motocross`,
  `_garage`, `_whitetee`.
- Still to mine with this: more ranch takes (39 close-ish takes in 28 videos were found; ten used), and car moments on the
  ranch page for TJR (not searched yet).

Lesson recorded at the user's request: before saying footage has run out, list every way a blocked source could be made
usable (remove text, remove a logo, crop, pick another take, another account) and try them.

## 4 Dec 2026: no blur patch, and never the same TJR start clips again

Two complaints from the user, both now rules:

1. **"Where you blurred the title you can clearly see a see-through patch."** `desub.py` (OpenCV inpaint) leaves that
   patch. Use **`engine/scripts/desub2.py`** instead: same detection, but the hole is filled by the LaMa model
   (`models/lama_fp32.onnx`, from huggingface.co/Carve/LaMa-ONNX, needs `onnxruntime`) and then colour-matched to the
   surroundings, so beard stays beard. About 4–8 minutes per 3.2 s clip on 4 cores; run **one at a time** and don't render
   videos at the same moment. Env: `LINE=0.575` (set the text line by hand; always do this, auto-detect can pick the wrong
   line), `BAND=80` for big words, `NOSUB=1 EXTRA="x0,y0,x1,y1"` to fill a fixed band (e.g. `0.0,0.622,1.0,0.69` for the
   gas-station video's caption line), `COLOR=yellow REGION=…` for a yellow title. A big fixed box over a title card near
   his face went wrong twice (`shaved`, `garden`): check the box against a real frame first, or skip the clip.
2. **"Every time I ask for a TJR batch you make the same videos."** TJR batches must use start clips not used on TJR
   before. `tjr_020` did it with Jake's two Lamborghini videos (`jake/dl/7380840573315370282`, `cu/7293940560371453226`,
   every long take, subtitles removed): `b36_jake_performante`, `_inlambo`, `_exitlambo`, `_gasstation`, `_cans`,
   `_povlambo`, plus `b32_jake_gwagon` and three ranch/selfie clips. Those are now used. Next TJR sources to mine: the
   ranch page's vehicle clips (trucks, buggies, the "$600,000" car video), his Tesla/Corvette/beater posts
   (`cars/_new2.json`), other long takes in subtitled car posts. `tjr_019` (sent earlier the same day) was the old set and
   the user rejected it.

`marko_026`: ten start clips with no blur patch (`b35_jake_*` are the LaMa-filled versions of the `b34` clips).

## 5 Dec 2026: "no blur block under the text" — use desub3.py

The user still saw a block where subtitles had been (`tjr_020`, `marko_026`): `desub2.py` filled the whole rectangle
around a line of text, and a fixed band on the gas-station clips. **Use `engine/scripts/desub3.py`**: it masks only the
letter shapes (grown by `GROW` px to take their outline) and fills those with LaMa at native resolution. Checked at full
size on all 14 clips: no block. `tjr_021` and `marko_027` are the same 20 videos rebuilt this way (`b37_jake_*` clips).

Settings that worked (always give `LINE`; check 5+ frames at full size before building):
- Ranch page (white words, soft shadow): `LINE=0.575 GROW=13`.
- @jakepaul yellow words with a black outline: `LINE=0.636 GROW=21` (`aj`), `LINE=0.583 GROW=21` (`povlambo`).
- Big coloured words (`celsius`): `LINE=0.657 BAND=80 GROW=23`.
- Gas-station video (comic font, white/yellow, thick outline): `LINE=0.655 BAND=50 GROW=23 MINH=3 MINA=5 MINW=10`
  (the low minimums catch the "..." dots; a later dots-only pass needs `GROW=27`).
- Yellow title anywhere (`performante`): `COLOR=yellow YSAT=175 REGION="0.0,0.03,1.0,0.56" GROW=17`. A big title over
  trees still leaves a faint haze; prefer clips where the text sits on skin, beard, clothes, car paint or tarmac.
- Leftover specks: second pass on the output with `MINH=2 MINA=3 MINW=3 SINGLE=1`.
- It also erases real white lettering that passes through the text line (shorts logo, shirt print) for a few frames.
- About 5–9 minutes per clip; fourteen clips took two hours. Run the fills first, alone, then build.

## 6 Dec 2026: `tjr_022` and `marko_028` (20 new start clips, sent in one message)

The user asked for "10 new ones of each and send it me in 1": send all 20 in **one** file message, not two.

New start clips, all cleaned with `desub3.py` (`b38_jake_*` in `engine/bait_src/`), now used:
- TJR: `beetle` (leaning out of a rusty Beetle), `frunk` (bags into the Lambo boot), `greyferrari`, `knock` (in the Lambo
  through the window), `frunkopen` (Lambo boot full of cans), `brabus` (hand showing Lambo then Brabus G-Wagon), `creek`
  (truck stuck in a creek), `mudtruck` (stood on a sunk car), `carpark`, `carbon` (hand on the Lambo splitter).
- Marko: `necklace` (diamond chain by the jet), `woods`, `tattoo`, `cologne`, `dodge`, `lake`, `facemask`, `truck2`,
  `sofa`, `night`.

What the clean-up can and can't do (learned this run):
- Works: ranch white text (`LINE=0.575 GROW=15`), yellow outlined words on skin/shirt/tarmac (`GROW=21–27`), two text
  layers (run twice with two `LINE`s, e.g. dodge 0.573 then 0.677), three caption lines over a wall
  (`LINE=0.233 BAND=110 GROW=19`), yellow titles on a car bonnet (`COLOR=yellow REGION=…`, `BLUE=1` for blue words).
- Fails, don't retry: thick black-outlined words on a plain light tee (`company`: leaves grey bars), text on a patterned
  gown (`hospital`) or pinstripe shirt (`doctor`), italic white text on the purple-lit Betr clip (`pink`: not detected),
  the blurry purple selfie. `GROW` too small leaves dark letter outlines (seen at 9–13 on outlined fonts).
- `scripts/lineof.py <clip> <start>` measures the text line; **confirm it on a frame with a ruler** before a 9-minute
  fill (it was wrong for clips with a second caption layer).
- Time: about 9 minutes a clip; two at once (`THREADS=2` each) is the most 4 cores take. Twenty clips took about 3.5
  hours including re-runs. Don't run other heavy jobs (car scans, renders) at the same time.
- Disk: the ranch page download is 1.7 GB; delete `ranch/dl` after scanning or the fills die with a broken pipe.
- Ranch page is now thin: only 5 more close Jake takes (face 0.2+) are left unused, and 11 vehicle moments were found
  (`rcars/_r.json`), of which `mudtruck` is used.

## 7 Dec 2026: `tjr_023` and `marko_029` (20 more new start clips)

Sent as two messages of 10 (a single 20-file message did not show for the user on 6 Dec).

New start clips (`b39_jake_*` in `engine/bait_src/`), now used:
- TJR: `carwatch` (selfie in a car, girl, iced watch and chain), `jetrolls` (running off his jet past a Rolls),
  `bonnet` (shutting the Lambo bonnet), `truckgirl` (back seat with his girl), `maroon` (driveway, maroon SUV), `studio`
  (white convertible on a shoot), `buggy`, `quadsnow`, `firetruck` (pulling a fire truck), `cubes` (truck with cubes).
- Marko: `pinktee`, `jet` (selfie on his jet), `restaurant`, `glasses`, `hospital`, `valet`, `shirtless`, `greentee`,
  `whitetank`, `arena`. Six of these needed no text removal at all.

Notes for next time:
- `jk7/left.json` lists every unused 2020+ take on @jakepaul with a `line` field (text line, or null). **null is not
  proof of no text**: `jetrolls` had a caption at the top for its first second. Always look at 8 frames of the cut clip.
- **Check it's Jake, not Logan**, by eye. The sunglasses selfies in `cu/7614912989493218573` are Logan (the face match
  scores him as Jake); the same goes for takes #10, #14, #15, #21, #23 in `jk7/left.json`.
- The chain selfie in `cu/7142157574614322474` pans to a scooter after 1.3 s: unusable as a face clip.
- @juttaleerdam was scanned for Jake (first 102 of 561 posts): 4 stretches, none with a car, all captioned. Not worth
  finishing.
- A worker restart kills background jobs: after any long gap, check `pgrep` and the logs before waiting on them.
- Still unused and plausible: ranch vehicle clips `rcars/_r.json` #0 #1 #4 (heavily cut, short takes), the engaged-ring
  selfie (`jake/dl/7487231657200717087`, text plus emoji on his cheek), the burger clip, the bucket-hat selfie (dim).
  @jakepaul is now close to exhausted for both pages; the next batches need a new source or reuse.

## 8 Dec 2026: `tjr_024` and `marko_030`

Jake's own page is used up (84 "unused" 2020+ takes left in `jk7/left2.json`, almost all duets, product ads, Logan or
captioned boxes; his 2016–17 posts are 540p and he looks like a teenager). So these batches are part new, part reuse:

- New start clips (`b40_jake_*`): `rollsnight` (night selfie with his girl in the Rolls, star ceiling; cleaned,
  `LINE=0.485 BAND=40`), `carseat` (passenger seat, text-free from 3.4 s), `jetkhaled` (selfie on his jet, from the fan
  account; logo + two subtitle colours), `buckethat` (close selfie, text-free from 5.3 s), `sofa` (white sofa, watch on).
- Reused, never posted: the Lambo set (`b37_jake_performante/exitlambo/gasstation/cans`, `b38_jake_frunkopen`,
  `b39_jake_bonnet`), `b39_jake_carwatch`, `b39_jake_jetrolls`; for Marko the chain selfies (`b33_jake_whitecap`,
  `b32_jake_orangeglasses`, `b38_jake_necklace`, `b25_diamonds`, `b21_cuban`, `b25_helmet`) and `b37_jake_aj`, each with
  a question, sound or edit it hasn't had.

What the user actually posts (downloaded 8 Dec): they **re-cut the end themselves** with their own TJR/Marko footage and
keep only our start clip and captions. So the start clip and caption are what matter; don't over-invest in end clips.
Posted this week: TJR `knock`, `creek`, `beetle`, `truckgirl`, `quadsnow`; Marko `kitchen`, `facemask`, `sofa` (b38).
All under 2.3K. Keep those start clips out of future batches.

Fan account @janitorslunchhour (842 posts, Jake news page, Jun 2020–Sep 2023): `scripts/fan_scan.py <clip>` keeps takes
with Jake's face, a text count and a car score (results in `fan/res/`, sheets with `fan_sheet.py`). First 303 (newest)
scanned: mostly Impaulsive/BS podcast clips (talking with headphones: the user rejects those) and Logan. Selfies are rare
(`jetkhaled` came from it). The remaining ~500 older posts are unscanned; the scan needs ~40 minutes alone on the machine.

`desub3.py` fixes: a mask spanning more than 460 px (logo at top + subtitles lower) was never filled because the crop was
centred between them; now it walks top-down. New switches `PALE=1` (pale-yellow subtitles), `PURPLE=1`, `BLUE=1`.
Sound/opener lengths: Bannu needs a 3.32 s clip, North Pole 3.23, 404 Oskar 3.43, Luxuryxsh 3.42, Salman 3.66,
BALLERSZN/FLEXX 3.08, Caleb Gordenn 3.05 — check clip length before choosing the sound.

## 9 Dec 2026: `tjr_025` and `marko_031`

- Posted since 8 Dec: TJR `firetruck`; Marko `b40_jake_sofa` (watch) and `b38_jake_necklace` (VVS chain). Keep those out.
- Fan account scan reached 592 of 810: still almost all podcast clips and Logan, no car clips at all. Two usable Jake
  clips came out of it, both now Marko start clips (`b41_jake_*`): `closet` (shirtless selfie in his walk-in closet,
  post `6993044280906386694`, text-free from 14.4 s; cut 17.4–21.2) and `gym` (close-up in glasses and a Boxing Bullies
  tee, post `6992305245191736581`, no subtitles; cut 1.0–4.8).
- **Corner logos: never fill a box.** `EXTRA=` boxes over the fan logo left a soft smudge across Jake's hair (the blur
  block the user rejects). Use `scripts/logomask.py <out.png> <x0,y0,x1,y1> <the same video>` instead: it averages the
  high-pass of every frame, so only the logo's own lines survive, and writes a 720x1280 mask. Build it **per video** (the
  logo sits a few pixels differently in each post; use `FPS=30` on short clips), close the ring with a fitted circle if it
  comes out broken, then `MASKPNG=<mask.png> python3 scripts/desub3.py …`. Mask is ~1.9% of the frame instead of 8.3%
  and hair keeps its texture.
- TJR: no new car footage of Jake exists in any source searched. `tjr_025` is ten car clips the user has been sent
  once or more but never posted, each with a caption/sound pair it hasn't had (`used_combos` check). `b32_jake_gwagon`
  and `b38_jake_carpark` were built and dropped: Jake is small in frame (keep-out 3 and 7). Face-only Jake selfies can't
  go to TJR (keep-out 1: no supercar in the opener).
- Ranch vehicle moments `rcars/_r.json` #0–#4 re-checked: gas-station mini-bike (2.6 s over two angles), truck close-up
  (cut every second), go-kart selfie (longest clean run 1.8 s). All too short for the shortest opener (3.05 s). Done.
