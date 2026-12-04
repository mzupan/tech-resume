# Target levels

Stored in the profile frontmatter as `target_levels` (one or more keys below) and `target_roles` (exact titles). The `target` operation shows them; `target staff director` replaces them (see the README for agent-specific invocation). With no level given, ask using the agent's question tool or plain text, allowing multiple selections. When the user has two targets (e.g. Staff IC and Eng Manager), each application uses the level that matches its JD, and the summary and bullet ordering change accordingly.

| Key | Pages | Summary leads with | Bullets lead with |
|---|---|---|---|
| `entry` | 1 | target role and degree, or skip the summary | what you built, the tools, a number (users, data size, benchmark) |
| `senior` | 1-2 | specialty and the systems built | what you built, scale, result |
| `staff` | 2 | specialty and cross-team scope | decisions that spanned teams, who adopted them |
| `principal` | 2 | the technical direction set across an org | org-wide strategy, standards, external standing |
| `manager` | 2 | team size and the product/area owned | team outcomes, hiring, delivery, people growth |
| `director` | 2 | org size, number of managers, business area | org outcomes, business metrics, the org you built |
| `vp` | 2 | org scale, budget, business results | company-level outcomes, strategy, exec partnership |
| `architect` | 2 | domain and the systems shaped | architecture decisions, platform adoption, cost/reliability |

## Level ladder (IC track)

Levels measure scope, how much ambiguity the person resolves alone, and how far their influence reaches. Years only roughly track them. Big-tech numbers are approximate and differ by company (Amazon's numbers run about one higher than Google's for the same work). Startup titles often sit one level above the big-tech equivalent.

| Generic | Google | Meta | Amazon | Microsoft | Years (rough) |
|---|---|---|---|---|---|
| Junior | L3 | E3 | L4 SDE I | 59-60 | 0-2 |
| Mid | L4 | E4 | L5 SDE II | 61-62 | 2-5 |
| Senior | L5 | E5 | L6 SDE III | 63-64 | 5+ |
| Staff | L6 | E6 | L7 Principal | 65-66 | 8+ |
| Senior staff | L7 | E7 | L8 Sr Principal | 67 | 10+ |
| Principal / Distinguished | L8+ | E8+ | L8-L10 | 68+ | 12+ |

| Level | Scope | Who defines the problem | Influence | Bullets show |
|---|---|---|---|---|
| Junior | a task or small feature | others; works with guidance | own work | what they built, tools, a number |
| Mid | a feature or small project end to end, one team | given the goal, picks the approach | code review, onboarding | ownership end to end, quality, delivery |
| Senior | a system or major project for the team | turns a vague team problem into a plan | mentors, writes design docs, sets the team's technical bar, leads incidents | systems owned, scale, reliability, the decision and its result |
| Staff | several teams or a product area | finds and defines the problem; sets direction nobody assigned | leads across teams without authority; standards others adopt; grows seniors | the cross-team decision, who adopted it, the measured outcome |
| Senior staff / Principal | an org or the company, over years | decides which problems are worth solving | executives, other orgs, the industry | multi-year strategy, build-vs-buy with dollar impact, org-wide standards, external standing |

Staff engineers usually fit one of Will Larson's four shapes: Tech Lead (guides one team or a few), Architect (owns direction for a critical area), Solver (sent into one hard problem after another), Right Hand (extends an executive's reach). Write staff bullets in the shape the person actually worked in.

## Matching the JD's level

Read the JD's level from its title and signals ("set technical direction", "across teams", "mentor senior engineers" = staff and up; "own features end to end", "work closely with a senior engineer" = mid). Read the latest role's level from its title and the scope of its facts in the profile. Only the most recent role (the current title line, if there were promotions) is re-pitched to the JD's level. Older roles keep the base wording, cut to budget.

**JD at or above the latest role** (JD staff, latest role senior or staff): rewrite the latest role's bullets in the JD level's shape from the table, leading with the facts of widest scope. The title stays. If the profile has no fact at that scope, ask ("This level implies [scope]. What's your largest example of that scope?"). Never stretch a fact to a scope it didn't have. If nothing fits, tell the user the resume will read one level lower and note it in `report.md`.

**JD below the latest role** (latest role staff, JD senior): ask, with the agent's question tool if there is one:

1. **Keep the staff title, tune to the JD** (recommended). Lead with hands-on work: systems built, code, stack, on-call, delivery. Keep one or two cross-team bullets as proof of range. The summary uses the JD's title words.
2. **Present as senior.** Title line and bullets both written at the JD's level. Before writing, warn once: the title then differs from LinkedIn and from employment verification, and recruiters flag title mismatches. The user types the exact title to use; never pick it for them. Never write a title higher than the one held.

Record the choice in `report.md`. Offer to save it as a `writing_rules` entry so the question isn't asked on every application. Either way, if the user gives a reason for the step down, the cover letter states it in one plain sentence.

## entry
Students, new grads, bootcamp grads, and early-career engineers (internships, under ~3 years). One page.

- Section order: Education first (degree, school, graduation month and year; GPA only if 3.5+; one line of relevant coursework), then Experience or Projects, whichever is stronger, then Skills. A short Summary is optional.
- Projects carry as much weight as internships. Give each a plain title that says what it is ("Actor connection finder", not "Project 2"), then 2-3 bullets with the tools and a number: users, data size, latency, a benchmark, a test result.
- The strongest technical item goes first. Readers judge the rest of the page by it.
- Titles stay as they were. If an internal title hides the work ("Hardware/Software Intern" for a software role), keep it and add an accurate functional label in parentheses only if it's true. Never rename the job.
- TA roles, research, hackathons, and open-source contributions count as experience when they involved building something.

## senior
Shows independent ownership of significant systems. Evidence: features or services owned end to end, production scale, on-call and reliability work, mentoring juniors, design docs written. Keep the stack visible in bullets.

## staff
Reviewers check four things: technical scope and impact, architectural direction across teams, leadership through influence (people mentored or promoted, standards set), and external signals (talks, OSS, patents). A resume strong only on the first reads as senior regardless of title. Bullet shape: scope + decision + measurable outcome + who adopted it ("Wrote the service-mesh design adopted by 6 teams; cut cross-service p99 by 35%"). Older roles compress to 1-2 bullets.

## principal
Staff signals at org or company scale, plus long-horizon bets: multi-year technical strategy, build-vs-buy calls with dollar impact, industry-facing work. A short "Selected technical initiatives" block under the summary is acceptable if the work spans several roles (still a standard heading-safe name: use it as a `## Projects` section).

## manager
Lead each role with scope: headcount, teams, product area, budget if owned. Then team outcomes (delivery, reliability, quality), hiring and retention numbers, people growth (promotions, new leads developed), process changes and their measured effect, and one or two bullets that prove technical credibility. Avoid "I built" for work the team built; "The team shipped X under my lead" or "Led the team that..." is honest and still strong.

## director
Number of managers and engineers, multi-team outcomes, the business metric the org moved (revenue, cost, uptime SLA, security posture, time to market), org design (what you reorganized and why), budget/vendor ownership, partnership with product, sales, and executives. Fewer technical details per bullet; still name the domain and stack in the summary or skills.

## vp
Org scale, budget, and company-level results first. Strategy that changed direction, building the org (from N to M, leadership hires), board or exec-level communication, M&A or major platform bets, security/compliance programs. Two pages; roles older than ~12 years get title lines only. Skills section can be short (domains plus key platforms).

## architect
For architect, platform, DevOps, and SRE roles: infrastructure scale (clusters, regions, nodes, rps, data volume), reliability (SLOs, incident rates, MTTR), cost (cloud spend cut, unit economics), platform adoption (teams onboarded, golden paths), security and compliance outcomes. The skills section matters more here; group it by Cloud, Orchestration, IaC, Observability, Security.
