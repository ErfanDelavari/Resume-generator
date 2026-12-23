# Erfan's career source of truth

This folder is the single source of truth for Erfan Delavari's abilities and the place where tailored resumes are made.

## Layout
| Path | What |
| --- | --- |
| `master/profile.md` | Contact, headline options, key numbers, summary, education, languages |
| `master/experience.md` | Every role and every bullet, tagged `[lead] [ai] [mobile] ...`, with ✅ verified / ⚠️ to confirm |
| `master/projects.md` | AI engineering and side projects, with evidence paths in `~/Projects/` |
| `master/skills.md` | Skill inventory with level and evidence |
| `master/open-questions.md` | Facts still to confirm with Erfan |
| `master/discrepancies.md` | LinkedIn vs. resume mismatches and which value wins |
| `sources/` | Raw inputs: LinkedIn PDF export, previous English resume, older Persian resume. Re-export LinkedIn when it changes |
| `resumes/general/` | The general resume (`.md` source, built `.docx` and `.pdf`) |
| `applications/<YYYY-MM-DD>-<company>-<role>/` | One folder per job: `jd.md`, `analysis.md`, tailored resume `.md/.docx/.pdf` |
| `tools/build.py` | Markdown → ATS-friendly DOCX + PDF (dialect documented at the top of the file) |

## When Erfan gives a job opportunity
1. Create `applications/<YYYY-MM-DD>-<company-slug>-<role-slug>/` and save the posting as `jd.md` (copy `applications/_template/`).
2. Analyze the JD (skill `job-description-analyzer`): hard skills, soft skills, domain terms, seniority. Write `analysis.md` with keyword list and match score against `master/`.
3. Tailor (skill `resume-tailor`): start from `resumes/general/*.md`, pick bullets from `master/` by tag, reorder skills, rewrite the summary and headline for the role. File name `Erfan_Delavari_Resume_<Role>_<Company>.md`.
4. ATS pass (skill `resume-ats-optimizer`): target 80%+ keyword match, use the JD's exact phrasing where true, critical keywords 2–4 times.
5. Format check (skill `resume-formatter`): single column, standard headers, 1–2 pages.
6. Build: `.venv/bin/python tools/build.py <path to .md>`; look at the PDF before handing it over.
7. Log the application in `applications/README.md` (date, company, role, folder, status).

## Rules
- **Never invent.** Every claim, number and skill must exist in `master/`. Items marked ⚠️ are not used until confirmed. If the JD wants something missing, list it as a gap in `analysis.md`; don't add it.
- New facts Erfan tells you go into `master/` first, then into resumes.
- Keep confidentiality: don't name internal repo paths, private tracker workspaces or one client's details in another client's context. Client names already public on the resume (Natureland, Numo, Waba, Temoorst, Mathaq, Endura, Samples Pro) are fine.
- Evidence for AI work lives in `~/Projects/Numo`, `~/Projects/techlead-toolkit`, `~/Projects/fitfolio`. Re-check counts there when updating numbers (agents in `source/agents/`, skills in `source/skills/`, memory in `source/memory/`).
- Build setup on a new machine: `python3 -m venv .venv && .venv/bin/pip install python-docx`. PDF needs Google Chrome.
