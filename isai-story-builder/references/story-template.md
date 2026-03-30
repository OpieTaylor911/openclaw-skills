# ISAI Sprint Story Template

## Field Reference

| Field | Description |
|---|---|
| Jira Story Title | Short, action-oriented title |
| Description | Narrative description of what needs to be done and why |
| Implementation | How the work will be carried out — steps, approach, tools |
| Definition of Done (DOD) | Checklist of completion criteria |
| Story Points | Effort estimate: 1, 2, 3, 5, 8, 13 |
| Operations Readiness | Three standard readiness questions (see below) |
| Optional Notes | Any additional context, risks, dependencies, or assumptions |

### Operations Readiness Questions (always include)

These three questions must be answered or flagged as TBD in every story:

1. **Will there be Operations Training?** — Is training required for the team that will support or operate this? If yes, note who, what format, and when.
2. **Should an Operations Story be created?** — Does this work require a separate story for ongoing operational support, monitoring, or maintenance?
3. **Will Operations support the Completed Product?** — Who owns support after delivery? Is Operations aware and prepared to take ownership?

---

## Example Story (Full)

```
Jira Story Title: Deliver AI Security Training Risk Briefing to Infosec Management

Description:
Prepare and present a risk briefing to Information Security management outlining the current
state of AI security training compliance, key risks associated with non-compliance, and
recommended mitigation actions. The briefing will leverage reporting insights and support
decision-making and escalation strategies.

Implementation:
- Analyze untrained user reports to identify risk trends
- Develop executive-level briefing materials
- Highlight key risk areas and impacted business units
- Recommend mitigation and escalation strategies
- Present findings to Infosec management
- Capture feedback and action items

Definition of Done (DOD):
- Risk analysis completed using latest reporting data
- Briefing materials developed and reviewed
- Key risks and mitigation strategies clearly articulated
- Presentation delivered to Infosec management
- Feedback captured and documented
- Action items tracked and assigned
- Artifacts stored in governance repository
- Stakeholder sign-off obtained

Story Points: 5

Operations Readiness:
- Will there be Operations Training? No – this is a one-time briefing deliverable
- Should an Operations Story be created? TBD – pending management feedback on recurring reporting cadence
- Will Operations support the Completed Product? No – ISAI retains ownership of ongoing reporting

Optional Notes:
- Data Classification: Confidential
- AI Model Involved: No
- Vendor Risk Reviewed: No – Managed by ERM
- Dependencies: Availability of untrained user reports, stakeholder scheduling
```

---

## Email Delivery Format

**Subject:** `[ISAI Story] <Jira Story Title>`

**Body:** Plain text, clear section headers, no markdown. Suitable for Outlook/Gmail.
