---
name: ddokham-meeting-minute
description: Create professional Korean-language meeting minutes documents in Word format (.docx) with standardized formatting. Use when the user requests to create a meeting minutes document, convert meeting notes to formal minutes, or generate a 회의록 (Korean meeting record). The skill handles typical Korean organizational meeting documentation with proper table layouts, section headers, and formal business formatting.
---

# Ddokham Meeting Minute

## Overview

Create professional Korean-language meeting minutes documents with standardized formatting that matches Korean organizational standards. This skill uses docx-js to generate properly formatted Word documents with table-based layouts, formal Korean business language, and consistent section structure.

## When to Use This Skill

Use this skill when:
- User requests to create a "회의록" (meeting minutes)
- Converting meeting notes into formal Korean meeting documentation
- Creating structured meeting records for Korean organizations
- User provides meeting details and wants a formatted Word document output

## Document Structure

Korean meeting minutes are structured as a **single table** with the following rows:

**Row 1: Title** (제목)
- "회 의 록" - **Centered (horizontal & vertical)**, bold, light blue background
- 3-column span

**Row 2: Date and Location** (일시/회의장소)
- Left cell (2-col span): "일 시 : [value]"
- Right cell (1-col): "회의장소 : [value]"
- Label and value in the same cell
- **Alignment: Left horizontal, Center vertical**

**Row 3: Organizer and Author** (주관/작성자)
- Left cell (2-col span): "주 관 : [value]"
- Right cell (1-col): "작 성 자 : [value]"
- Label and value in the same cell
- **Alignment: Left horizontal, Center vertical**

**Row 4: Attendees and Recipients** (참석자/보고대상) - **2 columns**
- Left cell (2-col span): "참 석 자 : " followed by attendee list (each on new line, starting with -)
- Right cell (1-col): "보고대상 : [value]    [copies]" (all in one cell, with spacing)
- **Alignment: Left horizontal, Center vertical**

**Row 5: Content Header** (내용 제목)
- "내 용" - **Centered (horizontal & vertical)**, **bold**, light blue background
- 3-column span

**Row 6: Content Body** (내용)
- All meeting content (회의명, 회의내용, 주요의견, 회의결과)
- **Alignment: Left horizontal, Top vertical**, white background
- 3-column span
- Uses ㅇ for main bullets, - for sub-items

## Workflow

1. **Gather Information**: Collect meeting details from the user (date, time, location, attendees, content, etc.)

2. **Read Documentation**: Read `references/docx-js-guide.md` for comprehensive docx-js syntax and Korean text formatting guidance

3. **Generate Document**: Create JavaScript/TypeScript file using the template pattern in `assets/template.js`

4. **Execute and Save**: Run the script to generate the .docx file and save to `/mnt/user-data/outputs/`

## Key Formatting Rules

- **Single table structure**: Entire document is one table (6 rows)
- **Column merging**: Row 1,5,6 span 3 columns; Row 2,3 have mixed layouts
- **Background colors**: 
  - Title row ("회 의 록"): Light blue (#D6EAF8 or similar)
  - Content header ("내 용"): Light blue (#D6EAF8 or similar)
  - Other rows: White background
- **Text formatting**:
  - Title: Centered, bold, 14-16pt
  - Content header: Centered, **bold**
  - Labels and values in same cell (e.g., "일 시 : 2022년...")
  - Body content: Left-aligned, 11pt
- **Table borders**: Single-line borders throughout
- **Bullets**: Use ㅇ for main items, - (hyphen with space) for sub-items
- **Fonts**: Malgun Gothic (맑은 고딕) or Nanum Gothic (나눔고딕)
- **Cell padding**: Adequate spacing within cells (100-200 twips)

## Example Usage

User request: "2024년 11월 회의록을 만들어주세요"

Response workflow:
1. Ask for missing details (date, time, attendees, content)
2. Read docx-js guide
3. Use template from assets/
4. Generate formatted document
5. Save to outputs and provide download link

## Resources

### assets/template.js
Boilerplate JavaScript code with the standard meeting minutes structure that can be customized with meeting-specific content.

### references/docx-js-guide.md
Comprehensive guide for docx-js library with Korean text handling examples.
