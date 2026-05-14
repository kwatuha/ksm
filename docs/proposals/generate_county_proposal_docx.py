#!/usr/bin/env python3
"""Generate a formatted Word proposal for county clients. Run: python3 generate_county_proposal_docx.py"""

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.shared import Inches, Pt, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


def set_cell_shading(cell, fill_hex: str) -> None:
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), fill_hex)
    cell._tc.get_or_add_tcPr().append(shading)


def add_bullets(document: Document, items: list[str]) -> None:
    for text in items:
        p = document.add_paragraph(text, style="List Bullet")
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    out_path = out_dir / "County-Integrated-Platform-Proposal.docx"

    doc = Document()

    # Default body font
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)
    style.paragraph_format.space_after = Pt(6)
    style.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE

    # --- Title block ---
    t = doc.add_heading(
        "County Integrated Project, Performance &\nPublic-Engagement Platform",
        level=0,
    )
    t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for run in t.runs:
        run.font.size = Pt(22)
        run.font.color.rgb = RGBColor(0x1A, 0x3C, 0x6E)

    sub = doc.add_paragraph()
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = sub.add_run("Commercial Proposal for County Governments")
    r.bold = True
    r.font.size = Pt(14)
    r.font.color.rgb = RGBColor(0x44, 0x44, 0x44)

    tag = doc.add_paragraph()
    tag.alignment = WD_ALIGN_PARAGRAPH.CENTER
    tr = tag.add_run(
        "A proven implementation pattern — reference: Machakos County — adaptable to your county structure, "
        "workflows, and reporting cycle."
    )
    tr.italic = True
    tr.font.size = Pt(10)

    doc.add_paragraph()

    # Meta table
    meta = doc.add_table(rows=4, cols=2)
    meta.autofit = False
    meta.columns[0].width = Inches(1.35)
    meta.columns[1].width = Inches(5.0)
    labels = [("To:", "[County Government / ICT Committee]"), ("From:", "[Your organisation]"), ("Date:", "[Date]"), ("Subject:", "Digital platform for project visibility, accountability, and citizen engagement")]
    for i, (a, b) in enumerate(labels):
        meta.rows[i].cells[0].text = a
        meta.rows[i].cells[1].text = b
        set_cell_shading(meta.rows[i].cells[0], "E8EEF7")
        for c in meta.rows[i].cells:
            for p in c.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(11)
            meta.rows[i].cells[0].paragraphs[0].runs[0].bold = True

    doc.add_paragraph()

    doc.add_heading("1. Executive summary", level=1)
    doc.add_paragraph(
        "[Your organisation] proposes deploying an integrated digital platform that helps county governments "
        "plan, track, report, and communicate development projects across departments, directorates, and geography—"
        "with role-based access, dashboards for leadership, and optional channels for public transparency and feedback."
    )
    doc.add_paragraph(
        "The solution has been designed and delivered for a live county context (Machakos County) and is structured "
        "so that terminology, organisation tree, branding, workflows, and reports can be replicated and adapted "
        "for your county within a controlled, phased rollout."
    )
    doc.add_paragraph("Intended outcomes for your county:", style="Intense Quote")
    add_bullets(
        doc,
        [
            "Single source of truth for project data (status, location, finance signals, sector alignment, and organisational ownership).",
            "Faster reporting to internal leadership and external stakeholders.",
            "Stronger coordination across departments through shared workflows, approvals, and auditability.",
            "Better geographic insight through GIS-linked project views where map data is available.",
            "Improved public trust through moderated public content, announcements, and structured citizen feedback—where you choose to enable them.",
        ],
    )

    doc.add_heading("2. The challenge counties share", level=1)
    doc.add_paragraph(
        "County governments typically manage large portfolios of projects across many departments, with data living "
        "in spreadsheets, ad hoc files, and disconnected systems. That fragmentation drives delayed or inconsistent "
        "status and financial visibility, difficulty demonstrating value for money, weak cross-department alignment, "
        "limited geospatial understanding of implementation, and heavy manual effort for recurring reports."
    )
    doc.add_paragraph(
        "A purpose-built county platform addresses this by standardising data capture, automating aggregation into "
        "dashboards and reports, and governing access so each role sees what they need—no more and no less."
    )

    doc.add_heading("3. Reference implementation: Machakos County", level=1)
    doc.add_paragraph(
        "The platform has been operationalised in a Machakos County context, including county-specific organisation "
        "structures (county executive parent organisation, departments, and sections / directorates), project scoping "
        "by organisational access, and supporting data migration and cataloguing suited to county operations."
    )
    doc.add_paragraph(
        "For your county, we do not propose a generic copy-paste. We propose a proven architecture and feature set "
        "with a configuration and onboarding project tailored to your official department and directorate names, "
        "approval chains, reporting templates, branding, hosting, and integration preferences. Machakos serves as a "
        "credible delivery reference—not a rigid constraint on how your county must work."
    )

    doc.add_heading("4. Solution overview", level=1)
    doc.add_paragraph(
        "At its core, the system is a county project intelligence and operations hub. The following table summarises the main layers."
    )

    tbl = doc.add_table(rows=1, cols=2)
    tbl.style = "Table Grid"
    tbl.autofit = False
    tbl.columns[0].width = Inches(1.65)
    tbl.columns[1].width = Inches(4.7)
    h0, h1 = tbl.rows[0].cells
    h0.text = "Layer"
    h1.text = "What it delivers"
    set_cell_shading(h0, "1A3C6E")
    set_cell_shading(h1, "1A3C6E")
    for c in (h0, h1):
        for p in c.paragraphs:
            p.paragraph_format.space_after = Pt(0)
            for run in p.runs:
                run.font.bold = True
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                run.font.size = Pt(11)

    rows = [
        ("Data & catalogues", "Projects, sectors, programmes, geographic units (e.g. wards where applicable), contractors and reference data—governed by admin tools and import pathways."),
        ("Workflow & governance", "Configurable workflows, approval levels, role-based permissions, and audit trails."),
        ("Analytics & reporting", "Executive and technical dashboards (by status, sector, finance, jobs/impact, regional views) plus structured reporting for management cycles."),
        ("GIS", "Map-centred views for spatial context and GIS data import where the county supplies geographic information."),
        ("Public & stakeholder engagement", "Optional modules for announcements, proposed projects, public content approval, and moderated feedback—enabled per your policy."),
    ]
    for left, right in rows:
        row = tbl.add_row().cells
        row[0].text = left
        row[1].text = right
        for cell in row:
            for p in cell.paragraphs:
                p.paragraph_format.space_after = Pt(4)

    doc.add_paragraph()

    doc.add_heading("5. Capability highlights (indicative)", level=1)
    doc.add_paragraph(
        "Depending on your priorities, the rollout can emphasise different subsets. Illustrative areas include:"
    )
    add_bullets(
        doc,
        [
            "Project lifecycle and portfolio management — central register, detail views, status and organisational linkage.",
            "Dashboards — project-by-status, project-by-sector, finance, jobs and impact, system summary, regional breakdown, GIS dashboard, reporting dashboard.",
            "Budget and financial signals — where adopted, to support leadership views aligned to county finance practices.",
            "Procurement-related tracking — stages and procured projects where the county uses them.",
            "HR support modules — where the county wishes to align internal HR metadata with operational reporting.",
            "Imports and data quality — central import pathways to reduce duplicate entry.",
            "Security and administration — user management, organisation-based access, ICT-admin patterns suited to county governance.",
            "Auditability — audit trail and administrative controls to support internal control expectations.",
        ],
    )
    doc.add_paragraph(
        "Exact scope for your county will be confirmed in a joint discovery workshop and captured in a Statement of Work.",
        style="Intense Quote",
    )

    doc.add_heading("6. Why this transfers well to other counties", level=1)
    add_bullets(
        doc,
        [
            "County identity and labels (e.g. department vs section naming) can be aligned to your structure.",
            "Organisation tree and user access can mirror your executive departments and directorates or sections.",
            "Dashboards and reports can be prioritised to match your reporting calendar.",
            "Phased adoption allows go-live with core project register and dashboards first, then deepen workflows, GIS, and public modules.",
        ],
    )
    doc.add_paragraph("This reduces risk: you start with a working product class, not a blank rebuild.")

    doc.add_heading("7. Recommended delivery approach", level=1)
    phases = [
        (
            "Phase 0 — Discovery (1–2 weeks)",
            "Stakeholder interviews, data sources inventory, organisation structure confirmation, reporting obligations, hosting and security decisions.",
        ),
        (
            "Phase 1 — Foundation",
            "Environment setup, county branding and configuration, core catalogues, user roles, pilot department(s), initial data migration or import.",
        ),
        (
            "Phase 2 — Scale-out",
            "Broader departmental onboarding, additional dashboards and reports, workflow hardening, training.",
        ),
        (
            "Phase 3 — Optimise",
            "GIS depth, public modules (if desired), integrations subject to feasibility, continuous improvement.",
        ),
    ]
    for title, body in phases:
        p = doc.add_paragraph()
        r = p.add_run(title)
        r.bold = True
        doc.add_paragraph(body)

    doc.add_paragraph(
        "You receive training materials, admin playbooks, and a handover aligned to your ICT team’s capacity."
    )

    doc.add_heading("8. Hosting, security, and dependencies", level=1)
    add_bullets(
        doc,
        [
            "Hosting aligned to your policy (county data centre, national cloud, or commercial cloud—per guidance and law).",
            "Identity and access (password policy, optional OTP where used).",
            "Backups and recovery (RPO/RTO targets agreed in writing).",
            "Third-party services (e.g. mapping APIs) disclosed and approved where required.",
        ],
    )

    doc.add_heading("9. Commercials and next steps", level=1)
    doc.add_paragraph(
        "We propose a fixed-scope discovery followed by a Statement of Work with milestones tied to acceptance criteria."
    )
    doc.add_paragraph("Suggested next steps:", style="Intense Quote")
    add_bullets(
        doc,
        [
            "Sixty-minute briefing with County ICT and a programme or finance representative.",
            "Half-day discovery with key departments.",
            "Written proposal with phased cost, timeline, and assumptions.",
        ],
    )

    doc.add_paragraph()
    c = doc.add_paragraph()
    cr = c.add_run("Prepared by: [Name, title]  |  Contact: [Email, phone]")
    cr.bold = True
    doc.add_paragraph(
        "Appendices (on request): architecture diagram, sample role matrix, sample dashboard screenshots (anonymised), draft SLA."
    )

    doc.add_page_break()
    doc.add_heading("Annex: One-line summary (for email / cover note)", level=1)
    doc.add_paragraph(
        "We have delivered a county-wide digital platform in Machakos that unifies project data, dashboards, workflows, "
        "GIS, and optional public engagement; we are proposing the same proven product pattern for [County Name], "
        "configured to your structure, reporting cycle, and ICT standards."
    )

    doc.save(out_path)
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
