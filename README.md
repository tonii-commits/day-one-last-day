# Day One, Last Day

A one-minute check on how a company starts and ends someone's access, plus the campaign around it.

**[Try it live](https://tonii-commits.github.io/day-one-last-day/)**

This is an unofficial sample I made for a job application at Treeline. Treeline didn't make or approve it.

## The idea

IT marketing usually talks to IT. I'd start with the people who hire and say goodbye to staff, because I think they feel the problem first.

The check gives them something useful before anyone asks for a meeting. Every fix can be started without buying anything.

## What's on the page

- Six questions, shown as keys on a rack
- What to fix first, and how
- The follow-up email and what the sales team would see, both based on the answers
- What I'd keep a record of, how I'd run the first two weeks, and what I don't know yet

## Known limits

- The fixes are general advice. An IT expert should check them before launch.
- The order they come in is my first guess.
- It hasn't launched, so there are no results.

## How it's built

- `rules.js` scores the answers and writes the email. It has no page code, so every rule is tested.
- `index.html` is the page. Nothing is saved or sent.

Open `index.html` to run it. Run the tests with `node --test`.

Built with Claude Code.
