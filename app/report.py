from __future__ import annotations

from base64 import b64encode
from datetime import datetime
from html import escape
from pathlib import Path
from string import Template

from app.models import ReportContext, SiteBrief


def build_report_context(
    source_file_name: str,
    brief: SiteBrief,
    image_bytes: bytes,
    generated_at: datetime | None = None,
) -> ReportContext:
    timestamp = (generated_at or datetime.now()).strftime("%d.%m.%Y %H:%M")
    image_data_uri = "data:image/png;base64," + b64encode(image_bytes).decode("ascii")
    return ReportContext(
        source_file_name=source_file_name,
        generated_at=timestamp,
        brief=brief,
        image_data_uri=image_data_uri,
        json_pretty=brief.as_json_text(),
    )


def build_report_html(context: ReportContext, template_text: str) -> str:
    template = Template(template_text)
    brief = context.brief
    return template.safe_substitute(
        source_file_name=escape(context.source_file_name),
        generated_at=escape(context.generated_at),
        project_summary=escape(brief.project_summary),
        business_direction=escape(brief.business_direction),
        site_goal=escape(brief.site_goal),
        target_audience=escape(brief.target_audience),
        tone_of_voice=escape(brief.tone_of_voice),
        visual_style=escape(brief.visual_style),
        key_messages=escape(" \u2022 ".join(brief.key_messages) or "—"),
        content_blocks=escape(" \u2022 ".join(brief.content_blocks) or "—"),
        cta=escape(brief.cta or "—"),
        design_constraints=escape(" \u2022 ".join(brief.design_constraints) or "—"),
        art_prompt=escape(brief.art_prompt or "—"),
        image_data_uri=context.image_data_uri,
        json_pretty=escape(context.json_pretty),
    )


def render_pdf_bytes(html_text: str) -> bytes:
    from weasyprint import HTML

    return HTML(string=html_text, base_url=str(Path.cwd())).write_pdf(full_fonts=True)
