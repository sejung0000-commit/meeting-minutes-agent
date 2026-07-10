"""
회의록(.docx) 생성 스크립트.

ddokham-meeting-minute 스킬(SKILL.md)이 정의하는 문서 구조(6행 단일 표,
제목/일시·장소/주관·작성자/참석자·보고대상/내용 헤더/내용 본문)를
Node.js(docx-js, assets/template.js) 대신 python-docx로 재현한다.
이 환경에는 Node.js가 설치되어 있지 않아 동일한 서식을 Python으로 구현했다.

사용법:
    python generate_docx.py <meeting_info.json> <output.docx>

meeting_info.json 필드:
    title, date_time, location, organizer, author,
    attendees (list[str]), report_recipient, copies,
    meeting_name, summary_lines (list[str]),
    decision_lines (list[str]), action_lines (list[str])
"""
import sys
import json
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


def _set_cell_background(cell, color_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), color_hex)
    tcPr.append(shd)


def _set_korean_font(run, name="맑은 고딕", size=11, bold=False):
    run.font.name = name
    run.font.size = Pt(size)
    run.font.bold = bold
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = OxmlElement('w:rFonts')
        rPr.append(rFonts)
    rFonts.set(qn('w:eastAsia'), name)


def _write_cell(cell, lines, align=WD_ALIGN_PARAGRAPH.LEFT, valign=WD_ALIGN_VERTICAL.CENTER,
                 bold=False, size=11, center_text=False):
    cell.vertical_alignment = valign
    first = True
    for line in lines:
        p = cell.paragraphs[0] if first else cell.add_paragraph()
        first = False
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if center_text else align
        run = p.add_run(line)
        _set_korean_font(run, bold=bold, size=size)


def generate_meeting_minutes(meeting_info: dict, output_path: str) -> str:
    doc = Document()
    table = doc.add_table(rows=6, cols=3)
    table.style = 'Table Grid'

    # Row 0: 제목
    row0 = table.rows[0].cells
    title_cell = row0[0].merge(row0[1]).merge(row0[2])
    _set_cell_background(title_cell, "D6EAF8")
    _write_cell(title_cell, ["회 의 록"], bold=True, size=16, center_text=True)

    # Row 1: 일시 / 회의장소
    row1 = table.rows[1].cells
    datetime_cell = row1[0].merge(row1[1])
    _write_cell(datetime_cell, [f"일   시 : {meeting_info['date_time']}"])
    _write_cell(row1[2], [f"회의장소 : {meeting_info['location']}"])

    # Row 2: 주관 / 작성자
    row2 = table.rows[2].cells
    organizer_cell = row2[0].merge(row2[1])
    _write_cell(organizer_cell, [f"주   관 : {meeting_info['organizer']}"])
    _write_cell(row2[2], [f"작 성 자 : {meeting_info['author']}"])

    # Row 3: 참석자 / 보고대상
    row3 = table.rows[3].cells
    attendee_cell = row3[0].merge(row3[1])
    attendee_lines = ["참 석 자 : "] + [f"    - {a}" for a in meeting_info['attendees']]
    _write_cell(attendee_cell, attendee_lines)
    _write_cell(row3[2], [f"보고대상 : {meeting_info['report_recipient']}    {meeting_info['copies']}"])

    # Row 4: 내용 헤더
    row4 = table.rows[4].cells
    header_cell = row4[0].merge(row4[1]).merge(row4[2])
    _set_cell_background(header_cell, "D6EAF8")
    _write_cell(header_cell, ["내    용"], bold=True, center_text=True)

    # Row 5: 내용 본문 (요약 → 회의내용, 결정사항 → 주요의견, 할 일 → 회의결과)
    row5 = table.rows[5].cells
    body_cell = row5[0].merge(row5[1]).merge(row5[2])
    content_lines = [f"1. 회의명 : {meeting_info['meeting_name']}", ""]
    content_lines.append("2. 회의내용")
    content_lines.extend(meeting_info['summary_lines'])
    content_lines.append("")
    content_lines.append("3. 주요의견")
    content_lines.extend(meeting_info['decision_lines'])
    content_lines.append("")
    content_lines.append("4. 회의결과")
    content_lines.extend(meeting_info['action_lines'])
    _write_cell(body_cell, content_lines, valign=WD_ALIGN_VERTICAL.TOP)

    doc.save(output_path)
    return output_path


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("usage: python generate_docx.py <meeting_info.json> <output.docx>")
        sys.exit(1)
    with open(sys.argv[1], encoding="utf-8") as f:
        info = json.load(f)
    generate_meeting_minutes(info, sys.argv[2])
    print(f"saved: {sys.argv[2]}")
