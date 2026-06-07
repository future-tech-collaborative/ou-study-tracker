# 🎨 Design & UX Challenge
## OU Study Tracker — Web Interface

**Level:** Any — no Python required
**Time:** One to two weeks
**What you build:** A polished, accessible web interface for the study tracker

---

## This Challenge Is Different

Most tech challenges assume everyone codes. This one does not.

The Design & UX challenge is for anyone interested in:
- How things look and feel
- How people interact with digital products
- What makes an interface intuitive or confusing
- Accessibility and inclusive design
- Frontend web development

You do not need to know Python. You do not need prior web experience. You need curiosity, an eye for detail, and a willingness to think from the user's perspective.

---

## What You Are Given

A working web mockup — `index.html` — that contains a complete study tracker interface. Dark theme, progress bars, session log, weekly goals, and a log session modal.

Open it in your browser right now. Click around. Use the Log Session button. See how it feels.

That is your starting point. Not your finish line.

---

## What You Are Building

A better version. Your version.

Not better in the sense of more features. Better in the sense of:
- More considered
- More accessible
- More usable
- More visually intentional
- More yours

---

## The Four Levels

Work through these in order. Each level builds on the last.

---

### Level 1 — Customise the Visual Language
**Time:** 2–3 hours

Make it look like a different product. Change the visual identity without breaking the functionality.

```
Tasks:
├── Choose a new colour palette
│   Hint: coolors.co generates palettes
│   Hint: check contrast at webaim.org/resources/contrastchecker
│
├── Change the typography
│   Hint: fonts.google.com has free fonts
│   Change the font-family in the CSS
│
├── Adjust spacing, border radius, and sizing
│   Make it feel more compact or more spacious
│
└── Give it a name and a personality
    What kind of product is this?
    Serious and academic? Playful and motivating?
    Let the visual language reflect that.
```

**Deliverable:** A restyled version that looks visually distinct from the original.

---

### Level 2 — Improve the User Experience
**Time:** 3–4 hours

Functionality is not enough. Good UX means every interaction feels intentional and every error feels recoverable.

```
Tasks:
├── Improve the Log Session form
│   What happens if someone submits with no duration?
│   Add clear validation — tell the user what went wrong
│   Make the error messages helpful, not just "invalid input"
│
├── Add a confirmation for destructive actions
│   If you add a delete session feature —
│   ask "Are you sure?" before deleting
│
├── Improve empty states
│   What does the page look like with no sessions logged?
│   The empty state should explain what to do, not just say "no data"
│
├── Add loading feedback
│   When the form saves — show the user it worked
│   A brief success message or animation
│
└── User test it
    Ask one other person to use it without you explaining anything
    Watch where they hesitate or get confused
    Fix one thing they struggled with
```

**Deliverable:** A documented list of UX improvements made and why, plus the updated interface.

---

### Level 3 — Mobile First
**Time:** 3–4 hours

More than half of web traffic is on mobile. An interface that only works on a desktop is an incomplete interface.

```
Tasks:
├── Open the browser developer tools (F12)
│   Click the mobile device icon to simulate a phone screen
│   See what breaks — there will be things that break
│
├── Fix the layout for small screens
│   The sidebar probably needs to become a bottom navigation bar
│   The stats grid probably needs to stack vertically
│   Tables probably need to scroll horizontally
│
├── Make touch targets large enough
│   Buttons and links should be at least 44x44 pixels
│   Fingers are less precise than mouse cursors
│
├── Test on a real phone if possible
│   Open the file from your phone's browser
│   Or use a tool like ngrok to share locally
│
└── Use CSS media queries
    @media (max-width: 768px) { ... }
    This is how you write rules for smaller screens
```

**Deliverable:** An interface that works correctly on both desktop and mobile.

---

### Level 4 — Accessibility
**Time:** 3–4 hours

Accessibility means your interface works for everyone — including people who use screen readers, keyboard navigation, or have visual impairments.

```
Tasks:
├── Colour contrast
│   Every text element must meet WCAG AA standard
│   Minimum contrast ratio: 4.5:1 for normal text
│   Check at: webaim.org/resources/contrastchecker
│
├── Keyboard navigation
│   Close your mouse. Use only Tab, Enter, and arrow keys.
│   Can you use every feature of the interface?
│   Add visible focus styles so keyboard users can see where they are
│
├── Screen reader basics
│   Every image needs an alt attribute
│   Every form input needs a label
│   Buttons need descriptive text — not just an icon with no label
│   Install the free NVDA screen reader (Windows) or use VoiceOver (Mac)
│   Navigate your interface with it
│
├── Semantic HTML
│   Are you using the right HTML elements?
│   <button> for buttons — not <div onclick="...">
│   <nav> for navigation
│   <main> for main content
│   <h1>, <h2>, <h3> in the right order
│
└── Write a brief accessibility statement
    What you tested, what you found, what you fixed
    What still needs work
```

**Deliverable:** An accessibility audit document and an improved interface.

---

## Documenting Your Work

Design decisions need to be explained. For each level — write a brief document (can be a README in your fork) that covers:

```
What I changed
Why I changed it
What I considered but decided against
What I would do differently next time
What I would improve if I had more time
```

This documentation is as important as the code. It shows you can think, not just execute.

---

## Tools

All free. All browser-based where possible.

| Tool | Purpose | URL |
|---|---|---|
| Coolors | Colour palette generator | coolors.co |
| Google Fonts | Free web fonts | fonts.google.com |
| WebAIM Contrast Checker | Accessibility contrast testing | webaim.org/resources/contrastchecker |
| Chrome DevTools | Inspect, edit, mobile simulation | Built into Chrome (F12) |
| Can I Use | Browser compatibility checker | caniuse.com |
| Squoosh | Image compression | squoosh.app |

---

## How to Submit

1. Fork the repository
2. Complete your chosen levels in the `design-ux/` folder
3. Add your documentation as `design-ux/DESIGN-NOTES.md`
4. Open a pull request with a description of what you built
5. Share a screenshot in the FTC Discord

---

## How This Connects to the Full App

The intermediate team's Python backend saves data to `study_data.json`. Your frontend reads that file. When the team integrates — your interface becomes the face of the full application.

Read the [Integration Guide](../docs/integration-guide.md) to understand how the pieces come together.

---

## When You Are Done

- [ ] Level 1 — Restyled visual language
- [ ] Level 2 — Improved UX with validation and feedback
- [ ] Level 3 — Mobile responsive layout
- [ ] Level 4 — Accessibility audit and improvements
- [ ] DESIGN-NOTES.md written and committed
- [ ] Pull request opened
- [ ] Screenshot shared in Discord

---

*Future Tech Collaborative — OU Computing & IT*
