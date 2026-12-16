# HEPP Newsletter

Write each article once, and get both the **A4 newsletter** (PDF) and an
**Instagram post** for each article.

## Start here

**Sending something for the newsletter?**
Use the submission form: open the link the editor gave you, or download
`form/index.html` and open it in your web browser. Fill it in, click
**Download**, and send the file to the newsletter editor.
No LaTeX needed.

**On the committee and asked for a profile?** Use the committee profile
form instead (`form/profile.html`) in the same way.

**Putting an issue together (the editor)?**
1. Copy the `template` folder into `issues/` and rename it, e.g. `2026-06`.
2. Put each article file in `articles/` and its photos in `img/`.
3. List the articles in `issue.tex`.
4. Run `pdflatex newsletter.tex` and `pdflatex carousel.tex`, twice each.

The rest of this page explains each step in detail.

## What it looks like

The A4 newsletter (first pages of the December 2025 issue):

![Three pages of the A4 newsletter: a red masthead with the contents list, then articles with titles, coloured tags, photos and two columns of text](docs/images/a4-newsletter.png)

One article as an Instagram post: a cover, the text split across slides,
a quote slide and a closing slide:

![Seven Instagram slides for the YTF25 report: a photo cover with the title on a blue block, four text slides, a blue quote slide, and a closing slide saying "Read the full newsletter, link in bio"](docs/images/carousel-example.png)

---

## About this template

It is written in **LaTeX**, a typesetting system. You don't need to know
LaTeX to use it: each article is a short text file with a few labelled
settings at the top, and this guide has examples you can copy. The
template does the layout, colours and slide splitting for both versions.

---

## What's in the folder

| Item | What it is |
|---|---|
| `hepp-newsletter.sty` | The template itself (all the design). You normally never edit it. |
| `template/` | A blank issue. **Copy this folder to start a new issue.** |
| `issues/2025-12/` | The December 2025 newsletter, as a complete worked example. |
| `tags.tex` | The list of content types and tags, with their colours. Shared by all issues and read by the article form. |
| `committee/` | Everyone's committee profile, shared by all issues (photos in `committee/img/`). |
| `form/index.html` | A fill-in form for articles and notices. It produces a ready-made article file. |
| `form/profile.html` | A fill-in form for committee profiles. |
| `tools/alt-text.py` | Drafts alt text for the Instagram slides (see "Alt text"). |
| `docs/images/` | The pictures used in this README. |

Inside an issue folder:

| Item | What it is |
|---|---|
| `issue.tex` | The issue's date, links, and the list of articles in order. |
| `articles/` | One file per article. |
| `img/` | The photos for this issue. |
| `newsletter.tex` | Makes the A4 newsletter. You don't need to edit it. |
| `carousel.tex` | Makes the Instagram slides. You don't need to edit it, except to change the default style. |

---

## What you need

A LaTeX installation: **TeX Live** (Windows/Linux), **MacTeX** (Mac) or
**MiKTeX** (Windows) are all free. Any editor works (VS Code with the
"LaTeX Workshop" extension, TeXstudio, or a plain text editor plus the
command line).

> The template has been tested by compiling with `pdflatex` on the command
> line. Online editors such as Overleaf should also work if you keep the
> folder structure, but this hasn't been tested.

---

## Making a new issue (step by step)

1. **Copy** the `template` folder into `issues/`, and rename it with the
   year and month, e.g. `issues/2026-06`.
2. **Open `issue.tex`** and set the date, e.g. `\IssueDate{June 2026}`.
3. **Write the articles**: one file per article in `articles/` (copy one
   of the examples and change it). Put photos in `img/`.
4. **List the articles in `issue.tex`**, in the order you want, one line
   each: `\input{articles/my-article}` (no `.tex` at the end). At the end
   of `issue.tex`, list the committee for the committee list (see "The
   committee list").
5. **Build the PDFs.** In that issue folder, run these commands, **each
   twice** (the second run fills in page numbers and slide counts):

   ```
   pdflatex newsletter.tex
   pdflatex carousel.tex
   ```

   You get `newsletter.pdf` (the A4 newsletter) and `carousel.pdf` (all the
   Instagram slides, one article after another). `carousel-slides.txt`
   lists which pages of `carousel.pdf` belong to which post.

6. **Make Instagram images** (optional; any PDF-to-PNG tool works). For
   example, this makes one 1080 × 1440 px PNG per slide:

   ```
   pdftoppm -png -r 180 carousel.pdf slide
   ```

7. **Draft the alt text** for the posts (optional; see "Alt text" below):

   ```
   python3 ../../tools/alt-text.py
   ```

Each article is meant to be posted as its own carousel. Every carousel
ends with a "Read the full newsletter / Link in bio" slide.

---

## The submission form (for contributors who don't use LaTeX)

`form/index.html` is a web page. Open it in any browser (double-click the
file), or put it online (see below).

![The submission form: fields on the left, a live preview of the Instagram cover on the right](docs/images/submission-form.png)

Contributors:

1. choose what they're sending (article, short notice, or newsletter-only)
   and the look,
2. fill in the fields (title, text, event details, content type, tags, a quote, a box,
   and optionally a draft Instagram caption),
3. add their photos, with a caption and a short description of each (the
   description is used for the alt text),
4. click **Download (.zip with photos)** and upload the zip wherever the
   editor asked (e.g. a shared folder or email).

The zip contains `articles/<name>.tex` and `img/...` (the photos, already
renamed), laid out like an issue folder. **The editor** unzips it into the
issue folder and adds the line `\input{articles/<name>}` to `issue.tex`
(the article file says exactly which line at the top). The editor can also
use the form to draft articles quickly.

Nothing is sent anywhere: the page runs entirely in the browser, and the
fields are remembered on that computer until "Start again" is pressed.

You don't need to type any LaTeX into the form. Quotation marks, dashes
and special characters such as `%` and `&` are converted automatically
when the file is made.

**Links:** to link some words to a web page, either paste the text from
Word or Google Docs (the links are kept), or type the words in square
brackets followed by the address in round brackets:
`see the [registration page](https://indico.cern.ch/event/12345/)`.
In the newsletter the words "registration page" are a clickable link; on
Instagram only the words show, because links in posts can't be clicked.
This works in the main text and the box.

**Event dates:** contributors pick a start date (and an end date if
needed), and the form writes the date in one fixed style, with no
weekdays or times: `26 November 2025`, `17–18 December 2025`,
`30 April – 2 May 2026`, `17 December 2025 – 9 January 2026`. For anything else (e.g. "Spring 2026"
or "TBC") there's a box where the date is used exactly as typed. When
writing a date into an article file by hand, use the same style: two
hyphens make the dash (`17--18 December 2025`,
`30 April -- 2 May 2026`).

### The committee profile form

`form/profile.html` works the same way, with questions for a committee
member's profile:

![The committee profile form: questions on the left, a live preview of the Instagram intro card on the right with the photo, name and coloured keyword tags](docs/images/profile-form.png)

- **Permission** to use the details and photos. If someone answers No,
  the download buttons are switched off. They also stay off until every
  question marked * is answered; answers are saved in the browser, so
  people can close the page and finish later.
- **Name and role** in the HEPP Group.
- **Keywords for the intro card**, asked one kind at a time:
  institution(s), job title, experiments, research keywords, work outside
  research, hobbies and pronouns. Each keyword becomes a tag on the card,
  coloured by kind (for example, all research keywords are sky blue). The
  form warns if there are more than about 15 tags, or if a
  tag is longer than three words.
- **Photos**: one for the intro card, plus any others (each gets its own
  slide), with a description of each for the alt text.
- **A bit more about you** (optional): a bio, and short answers to prompts
  such as "What inspired you to go into HEPP?" (which gets a slide of its
  own, with the question above the answer). These become the slides after
  the card (and appear in the newsletter if the profile is a full intro;
  see "Committee profiles").
- **Links and tagging** (optional): handles, ORCID, and whether they're
  happy to be tagged on Instagram. These are written into the file as
  notes for the editor and aren't printed.

The file also contains a **draft Instagram caption** (the bio, plus the
handles and ORCID if given; a handle is left out if the person said not
to tag them). It isn't printed: it appears in the alt-text draft (see
"Alt text for the Instagram posts").

**Where the files go:** the zip contains `committee/<name>.tex` and
`committee/img/...`. Unzip it in the main `hepp-newsletter` folder and
everything lands in the shared `committee/` folder, ready for any issue.
In Terminal: `unzip -o ~/Downloads/jane-smith.zip -d ~/Desktop/git/hepp-newsletter`.

**Putting the form online:** if this folder is on GitHub, turn on GitHub
Pages for the repository (Settings → Pages) and the form will be at
`https://<account>.github.io/<repository>/form/`, and the profile form at
`https://<account>.github.io/<repository>/form/profile.html`.

> The online form reads the content types and tags from `tags.tex`, so
> adding one there is enough. (Opened from your own computer as a file, the
> form uses a built-in copy of the list instead; that copy is near the top
> of the script in `form/index.html`.) The profile tag
> colours are listed in both `hepp-newsletter.sty` (`\hepp@kc@...`) and
> `form/profile.html` (`KINDS`); keep those in step too. The quotation-mark
> and dash conversion is in both forms (`tex=` near the top of each
> script); keep the two in step if you change it. Link handling
> (`texl`, `htmlToText`) is only in `form/index.html`.

---

## Writing an article

An article file looks like this. Everything between `[` and `]` is
optional settings; only the **title** (in `{ }` after them) is required.
Delete any settings you don't need.

```latex
\begin{article}[
  style      = block,                   % look of the slides (see "Styles")
  standfirst = {One-sentence summary.},
  author     = {By Jane Smith},
  type       = {Event report},           % content type: exactly one (see "Content types and tags")
  tags       = {Theory},                 % physics topics
  when       = {8--10 April 2026},       % for events
  where      = {Edinburgh},
  link       = {https://indico.global/event/12345/},
  image      = venue.jpg,                % a photo for the Instagram cover
]{Title of the Article}

The text of the article goes here. Leave a blank line between paragraphs.

A second paragraph.

\end{article}
```

### The settings

| Setting | What it does |
|---|---|
| `style` | The look of this article's slides: `block`, `frame`, `minimal` or `filled` (see below). |
| `subtitle` | A short line printed directly under the title, in the newsletter and on every Instagram cover (including photo covers and short notices). |
| `standfirst` | A one-sentence summary under the title. |
| `author` | The author line. Leave it out if there isn't one. |
| `type` | What kind of item this is, e.g. `Event report` or `Funding call`. Exactly one, from `tags.tex`. It looks like a tag and is always shown first. |
| `tags` | Physics topics, from `tags.tex`. Put the list in `{ }`, separated by commas. |
| `when`, `where` | Event date and place. On the Instagram cover the date replaces the issue's month and year at the top, and the place goes under the title. In the newsletter they go in a box. |
| `link` | An event or Indico link. Appears in the newsletter only (links can't be clicked on Instagram). |
| `image` | A photo file from `img/`. The Instagram cover becomes this photo with the title on a colour block; the newsletter shows it under the title. |
| `imagepos` | For the cover photo: if it has to be cropped, which part to keep. `top`, `centre` (default) or `bottom` for a photo cropped at the top and bottom; `left` or `right` for one cropped at the sides; or a number from 0 to 100 for anything in between (0 = top or left, 50 = middle, 100 = bottom or right). |
| `titleblock` | For the cover photo: put the colour block with the title at the `bottom` (default) or `top`. |
| `wholephoto` | For wide cover photos: show the whole photo at full width (nothing cut off) and let the colour block fill the rest of the slide. If the photo is too tall for that, it is cropped as usual and the build log says so. |
| `photowidth` | Like `wholephoto`, but shows only the middle part of the photo's width, e.g. `photowidth = 80` shows the middle 80%. The sides are trimmed and the photo is taller, so the colour block is shorter. `wholephoto` is the same as `photowidth = 100`. `imagepos` then picks which part of the width is kept (`left`, `right` or a number). |
| `imagealt` | A short description of the cover photo, used in the alt-text draft. |
| `fulltitle` | For long titles: the newsletter uses this full title, Instagram uses the short one. Only one title is shown in each. |
| `bothtitles` | With `fulltitle`: also show the full title under the short one on the Instagram cover (in place of the summary). |
| `short` | Puts the whole Instagram post on **one slide**. For brief notices. |
| `a4only` | No Instagram post at all (for example, the editorial or an obituary). |
| `colour` | Normally each article gets the next colour automatically, skipping any colour its tags use, so a tag never matches the background. This picks one instead, e.g. `colour = iopteal`. If a tag then has the same colour as the background (or an article's tags use all seven colours), that tag is shown in grey. |

### Things you can put in the text

| You write | What you get |
|---|---|
| `\subhead{Results}` | A red subheading. |
| `\begin{infobox}[Key dates] ... \end{infobox}` | A shaded box with an optional title. Good for dates, contacts, action lists. |
| `\quoteslide[Jane Smith]{A memorable quote.}` | Instagram: a slide with just the quote. Newsletter: a highlighted quote in the text. |
| `\questionslide{The question?}{The answer.}` | Like a quote slide, with the question in smaller text above the answer. |
| `\imageslide[Caption. Photo: credit][Description]{photo.jpg}` | Instagram: a full-slide photo with its caption. Newsletter: the photo in the column. The second `[ ]` is optional: a short description of the photo for the alt-text draft. |
| `\postcaption{Caption text.}` | A draft Instagram caption for the post. Not printed anywhere; it appears in the alt-text draft. |
| `\begin{a4only} ... \end{a4only}` | Text that appears in the newsletter but **not** on Instagram (use it to shorten long articles). |
| `\begin{carouselonly} ... \end{carouselonly}` | The opposite: Instagram only. |

**How Instagram slides are split:** the text is broken between paragraphs,
so a paragraph is never cut in half unless it's longer than a whole slide.
The text on each slide is centred vertically, and words aren't hyphenated.
Footnotes are left out automatically, and a link written as
`\href{https://...}{link text}` shows only its link text (it is clickable in
the newsletter). Aim for **at most about 20
slides** per post; use `a4only` to trim long articles.

---

## Styles

Each article can have its own style, so an issue can mix them. If an
article doesn't say, it uses the default (`block`, set in `carousel.tex`).

| Style | Instagram look | Good for |
|---|---|---|
| `block` | Colour block behind the title; colour quote and closing slides | Most articles |
| `frame` | White, inside a thin coloured frame | Announcements, notices |
| `minimal` | Plain white with a large red title | Longer, text-heavy pieces |
| `filled` | Colour around the edge, white panel inside | Things that should stand out |

![Article covers in the four styles: block (colour block behind the title), frame (thin coloured frame), filled (colour around a white panel) and minimal (plain white, red title)](docs/images/styles-covers.png)

![Quote slides in the block, filled and minimal styles, and a one-slide notice in the filled style](docs/images/styles-other.png)

In the **A4 newsletter**, `frame` and `filled` articles are drawn inside a
coloured frame so they catch the eye. They're set in one column and kept
on one page, so use them for **short items**. For a one-slide framed
announcement, combine them: `style = frame, short`.

The colours rotate automatically from the IOP palette (dark blue, cerise,
teal, orange, sky blue, yellow, green).

---

## Committee profiles

The easiest way to make one is the profile form (`form/profile.html`, see
above). There's one file per person, kept in the shared `committee/`
folder in the main folder (photos in `committee/img/`), so the same file
serves every issue. To post someone's profile in an issue, list it in
`issue.tex` like an article (usually under
`\issuesection{Meet the committee}`):

```latex
\input{committee/jane-smith}
```

The file looks like this:

```latex
\begin{profile}[
  photo        = jane.jpg,
  photoalt     = {Jane smiling, standing in front of a detector},
  prefix       = Dr,
  role         = Treasurer,
  postnominals = MInstP,
  institution  = {University of Somewhere},
  position     = {Senior research fellow},
  experiments  = {LHCb},
  research     = {Flavour, B physics},
  outside      = {Outreach},
  hobbies      = {Running},
  pronouns     = {she/her},
]{Jane}{Smith}

A short biography in two or three paragraphs.

\questionslide{What inspired you to go into HEPP?}{A one-line answer.}

\postcaption{Introducing Dr Jane Smith, Treasurer of the IOP HEPP Group committee!}

\end{profile}
```

![A committee profile card: a coloured band with the photo, an "Introducing" label, the name in red and capitals, coloured tags, and the role at the bottom](docs/images/profile-card.png)

Instagram: a profile card in the style of the existing "Introducing"
posts, then the bio.

**Newsletter:** profiles are left out of the A4 newsletter unless the
profile has the setting `fullintro` (add it to the list in `[ ]`). The
committee list covers everyone else. With `fullintro`, the newsletter
shows the full profile: photo (cropped to 4:5), name, role, tags, bio and
the answers to the questions. Files from the profile form have a
`% fullintro,` line ready: remove the `%` to switch it on. If none of the
profiles under an `\issuesection` heading are included, the heading is
left out too.

The keywords can be any wording. Each kind has its own colour, and they
always appear in this order, whatever order you type them in:

| Setting | Colour |
|---|---|
| `institution` | dark blue |
| `position` | cerise |
| `experiments` | teal |
| `research` | sky blue |
| `outside` (work outside research) | orange |
| `hobbies` | green |
| `tags` (anything else) | rotating colours |
| `pronouns` | yellow |

Delete any you don't need. About 15 short tags fit on the Instagram card.

---

## The committee list

The newsletter can include a list of the whole committee: role, name and
institution, in a shaded box. It appears in the A4 newsletter only, and
in the contents.

The list is written in the issue's `issue.tex` (the blank template has
it at the end), one line per person, in the order they should appear:

```latex
\committeefrom{jane-smith}
\committeefrom{sam-jones}
\CommitteeMember{Treasurer}{Dr Alex Brown}{University of Somewhere}
\committeelist
```

- `\committeefrom{jane-smith}` takes the role, name (with Dr, Prof, ...)
  and institution from the profile file `committee/jane-smith.tex`.
  Nothing else from the file is used, and nothing is posted on Instagram.
- `\CommitteeMember{Role}{Name}{Institution}` is for anyone without a
  profile file. Leave the last `{ }` empty for no institution.
- `\committeelist` prints the box. If no one is listed, it prints nothing.

Put the block at the end of `issue.tex` for the list at the back of the
newsletter, or just after `\makemasthead` for the list at the front.
Profiles are shared between issues, so rebuilding an old issue shows each
person's current details. For
a different heading, write e.g. `\committeelist[Your committee]`.

---

## Content types and tags

Each article has **one content type** (`type = {...}`) and, optionally,
some **tags** for physics topics (`tags = {...}`). Both appear as coloured
labels, with the content type first. Both lists are kept in `tags.tex` in
the main folder, so they are shared by every issue, and the article form
reads the same file, so its buttons always match.

Content types:

> Annual conference · Save the date · Event report · Prizes ·
> Call for nominations · Funding call · Committee · Group news · News ·
> In memoriam

Tags:

> Theory · Flavour · Neutrinos · Collider physics · Detectors ·
> Accelerators · Computing & AI · Astroparticle · Cosmology & gravity ·
> CERN · History · Outreach · Early career · Policy & funding

An article can have as many tags as you like; they wrap onto extra lines. In the form, contributors can suggest new tags, separated by commas.

Spell them exactly as in `tags.tex`. A name that isn't in the file still
appears, in the next free palette colour, and a warning is written to the
log, which catches typos.

**To add one for good**, add a line to `tags.tex`:

```latex
\DefineTag{Masterclasses}{ioporange}     % a topic tag
\DefineType{Obituary}{heppgrey}          % a content type
```

The colour is one of `iopdarkblue`, `iopskyblue`, `iopcerise`,
`ioporange`, `iopyellow`, `iopgreen`, `iopteal`. Grey (`heppgrey`) is kept
for *In memoriam*, and for the rare case where a tag would otherwise
match a hand-picked background colour. To move a name between the two
lists, change `\DefineTag` to `\DefineType` (or back). Once `tags.tex` is
pushed to GitHub, the online form shows the new entry too.

Older articles that list a content type under `tags` still work.

---

## The issue file (`issue.tex`)

```latex
\IssueDate{June 2026}
\Website{https://www.iop.org/...}{Group website}
\Instagram{iopheppofficial}
\FollowNote{Make sure to follow us on Instagram ...}

\makemasthead            % newsletter front page: title, contents, "Follow us!"

\input{articles/editorial}
\input{articles/annual-conference}

\issuesection{Recent events supported by the HEPP Group}
\input{articles/workshop-report}
\input{articles/student-conference}
\issuesection{}          % end of that group

\input{articles/obituary}
```

- `\makemasthead` builds the newsletter's front page, including an
  automatic "Inside this issue" contents list.
- `\issuesection{...}` adds a section heading in the newsletter; the
  articles after it are listed under it in the contents.
- `\input{committee}` and `\committeelist` add the committee list (see
  "The committee list").

---

## Photos

- Put photo files (`.jpg` or `.png`) in the issue's `img/` folder and use
  just the file name, e.g. `image = venue.jpg`.
- Portrait photos fill the whole Instagram slide; landscape photos run
  across the slide with the caption underneath. Captions shrink to fit.
- **Cover photos** fill the part of the cover not taken up by the colour
  block. If the photo has to be cropped, `imagepos` chooses which part to
  keep, and `titleblock = top` moves the colour block to the top. Wide
  photos can be shown larger with `wholephoto` or `photowidth`. In the
  form, all of this is under **Adjust the cover photo**, below the photos:
  a choice for the title block, a **Photo size** slider and a **Position**
  slider. The size slider starts at "Fill the space" (the default) and
  only goes as far as still leaves room for the title; if the photo can't
  be shown any larger, it is greyed out.

  ![The same photo cover four ways: default, imagepos = bottom, titleblock = top, and both together](docs/images/photo-covers.png)

- In the newsletter, a photo that doesn't fit at the bottom of a column
  moves to the next one, which can leave a gap. To fix that, place the
  photo at a different point in the newsletter only:

  ```latex
  \begin{carouselonly}\imageslide[Caption]{photo.jpg}\end{carouselonly}
  ... later in the text ...
  \begin{a4only}\imageslide[Caption]{photo.jpg}\end{a4only}
  ```

  (The Brian Foster article in `issues/2025-12` does this.)

---

## Alt text for the Instagram posts

Alt text describes each image for people using screen readers. After
building the carousels, run this in the issue folder:

```
python3 ../../tools/alt-text.py
```

It writes `carousel-alt-text.md`: one section per post, with draft alt
text for every slide in posting order. The text on each slide is copied
in, and tags are listed properly.

- **Photos:** if the article describes a photo (`imagealt` for the cover,
  `photoalt` for a profile photo, or the second `[ ]` of `\imageslide`),
  that description is used. Otherwise the slide says *[Describe the
  photo]*, so replace that with a short description. Both forms ask for
  these descriptions.
- **Captions:** if the article has a `\postcaption`, the draft caption is
  shown at the top of its post.

Read the draft through before posting, and check the length against
Instagram's current limit for alt text.

It needs Python 3 and the `pdftotext` program, which comes with Poppler
(the same toolkit as `pdftoppm` above).

---

## Common problems

| Problem | Fix |
|---|---|
| An error mentions `&`, `%`, `$`, `#` or `_` | These characters are special in LaTeX. Type `\&`, `\%`, `\$`, `\#`, `\_` in the text. (Tag names are the exception: write `Computing & AI` as it is.) |
| Quotation marks look wrong | Type <code>``like this''</code> (two backticks, then two apostrophes), or use the curly quotes “ ” directly. |
| Date ranges | Use two hyphens for an en dash: `8--10 April`. |
| Page numbers or "2 / 5" counters look wrong | Run the command a second time. |
| A warning says a short article doesn't fit on one slide | Shorten the text, or remove `short`. |
| A photo can't be found | Check it is in `img/` and the name (including `.jpg`) matches exactly. |

When LaTeX stops with an error, the message names the line number in the
article file; the problem is usually on or just before that line.

---

## For whoever maintains the template

- All design lives in `hepp-newsletter.sty`, with comments in each section.
  Colours are defined near the top (`\definecolor` lines). The content
  types and tags are in `tags.tex`, which the template loads.
- The IOP palette values come from the swatch page in the group's Canva
  files; the red (#E42313) and text colour (#232220) were sampled from the
  same files rather than taken from an official style guide.
- Fonts: Source Sans Pro (part of standard TeX installations).
