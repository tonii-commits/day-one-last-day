// Scores a six-question check on how a company starts and ends someone's access.
// No page code in here.
const CHECKS = [
  { id: "laptop", day: "one", key: "Laptop", ask: "Is their laptop set up before they start?", risk: 1,
    fix: "Order the laptop the day the offer is signed, not the week they start." },
  { id: "accounts", day: "one", key: "Accounts", ask: "Do email, chat and their main tools work that morning?", risk: 2,
    fix: "Make one starter list per job: every tool that role needs. Use it for every new hire." },
  { id: "owner", day: "one", key: "Owner", ask: "Is one person in charge of getting them set up?", risk: 2,
    fix: "Name one owner and one backup. Put both names where managers can find them." },
  { id: "off", day: "last", key: "Shut off", ask: "Is every account shut off the day they leave?", risk: 5,
    fix: "Write a last-day list. Shut off work email first, because it can often be used to reset other passwords." },
  { id: "list", day: "last", key: "Tool list", ask: "Could you list every tool they could get into?", risk: 4,
    fix: "Go through the last three months of company card charges and list every tool you pay for. Then ask each team what free tools they use." },
  { id: "back", day: "last", key: "Laptop back", ask: "Can you lock or erase their laptop if it doesn't come back?", risk: 3,
    fix: "Turn on device management for every laptop, so you can lock or erase one from anywhere." },
];

// Matches the four kinds of customers described on Treeline's homepage.
const SETUPS = {
  nobody:  { label: "Nobody, really", kind: "Starting from scratch", line: "What usually happens when a new person needs a laptop and logins?" },
  someone: { label: "Someone with another job", kind: "Outgrowing the starter setup", line: "Who gets the message when a new hire can't log in, and what do they have to drop to fix it?" },
  team:    { label: "Our own IT person or team", kind: "Growing next to an IT team", line: "What would your IT person work on if setups and logins were off their plate?" },
  outside: { label: "An outside IT company", kind: "Replacing an IT company", line: "When someone leaves, how long does it take your IT company to shut everything off?" },
};

const POINTS = { yes: 1, partly: 0.5, no: 0 };

// answers = { laptop: "yes" | "partly" | "no", ... }
function check(answers, hires, setup) {
  if (!SETUPS[setup]) throw new Error("Unknown setup: " + setup);
  const rows = CHECKS.map((c) => {
    if (!(answers[c.id] in POINTS)) throw new Error("Missing answer: " + c.id);
    return { ...c, answer: answers[c.id], gap: (1 - POINTS[answers[c.id]]) * c.risk };
  });
  const gaps = rows.filter((r) => r.gap > 0).sort((a, b) => b.gap - a.gap || b.risk - a.risk);
  const covered = rows.filter((r) => r.answer === "yes").length;
  const lastDayGap = gaps.some((g) => g.day === "last");
  const n = Math.max(0, Math.floor(Number(hires) || 0));
  // People who are hiring and have gaps feel this first.
  const priority = !gaps.length ? "Low" : n >= 10 && lastDayGap ? "High" : n >= 5 || lastDayGap ? "Medium" : "Low";
  const next = { High: "Personal email today", Medium: "Personal email this week", Low: "Send the checklist, then leave them alone" }[priority];
  return { rows, gaps, covered, hires: n, priority, next, kind: SETUPS[setup].kind, line: SETUPS[setup].line };
}

function email(result) {
  const g = result.gaps[0];
  if (!g) return { subject: "You're in good shape", body: "Hi there,\n\nYou answered yes to all six questions, so you don't need anything from us right now.\n\nOne idea: run the last-day list with someone who left recently and see if anything was missed. It takes about ten minutes.\n\nTonii" };
  const hiring = result.hires ? `With ${result.hires} ${result.hires === 1 ? "person" : "people"} starting soon, I'd fix one thing first.` : "If I could only fix one thing, it would be this.";
  return { subject: `One thing to fix first: ${g.key.toLowerCase()}`, body: `Hi there,\n\nThanks for doing the check. ${hiring}\n\n${g.fix}\n\nYou can do that yourself this week. If it turns into a bigger job, I'm happy to help.\n\n${result.line}\n\nTonii` };
}

if (typeof module !== "undefined") module.exports = { CHECKS, SETUPS, check, email };
