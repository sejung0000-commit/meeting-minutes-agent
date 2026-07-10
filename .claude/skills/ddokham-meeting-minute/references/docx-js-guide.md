# Docx-js Guide for Korean Meeting Minutes

## Overview

This guide covers essential docx-js syntax for creating Korean meeting minutes documents. The docx-js library provides a programmatic way to create .docx files with proper formatting.

## Installation

```bash
npm install docx
```

## Basic Structure

```javascript
const docx = require("docx");
const fs = require("fs");

const { Document, Packer, Paragraph, TextRun, Table, TableCell, TableRow } = docx;

// Create document
const doc = new Document({
    sections: [{
        children: [
            // Document content goes here
        ]
    }]
});

// Save document
Packer.toBuffer(doc).then(buffer => {
    fs.writeFileSync("output.docx", buffer);
});
```

## Key Components

### 1. Paragraphs

```javascript
// Simple paragraph
new Paragraph({
    text: "회의록",
    heading: "Heading1",
    alignment: AlignmentType.CENTER
})

// Paragraph with spacing
new Paragraph({
    text: "내용",
    spacing: { 
        before: 400,  // Space before (in twentieths of a point)
        after: 200    // Space after
    }
})

// Paragraph with formatting
new Paragraph({
    children: [
        new TextRun({
            text: "중요한 내용",
            bold: true,
            size: 24  // Font size in half-points (24 = 12pt)
        })
    ]
})
```

### 2. Tables

```javascript
const table = new Table({
    width: { 
        size: 100, 
        type: WidthType.PERCENTAGE 
    },
    borders: {
        top: { style: BorderStyle.SINGLE, size: 1 },
        bottom: { style: BorderStyle.SINGLE, size: 1 },
        left: { style: BorderStyle.SINGLE, size: 1 },
        right: { style: BorderStyle.SINGLE, size: 1 },
        insideHorizontal: { style: BorderStyle.SINGLE, size: 1 },
        insideVertical: { style: BorderStyle.SINGLE, size: 1 }
    },
    rows: [
        new TableRow({
            children: [
                new TableCell({
                    width: { size: 25, type: WidthType.PERCENTAGE },
                    children: [new Paragraph({ text: "일 시" })]
                }),
                new TableCell({
                    width: { size: 75, type: WidthType.PERCENTAGE },
                    children: [new Paragraph({ text: "2024년 11월 17일" })]
                })
            ]
        })
    ]
});
```

### 3. Table Cell Options

```javascript
new TableCell({
    width: { size: 30, type: WidthType.PERCENTAGE },
    columnSpan: 2,  // Merge cells horizontally
    rowSpan: 2,     // Merge cells vertically
    shading: {
        fill: "E7E6E6"  // Background color
    },
    children: [
        new Paragraph({ 
            text: "내용",
            alignment: AlignmentType.CENTER 
        })
    ]
})
```

### 4. Alignment Types

```javascript
AlignmentType.LEFT      // 좌측 정렬
AlignmentType.CENTER    // 중앙 정렬
AlignmentType.RIGHT     // 우측 정렬
AlignmentType.JUSTIFIED // 양쪽 정렬
```

### 5. Korean Text Formatting

```javascript
// For Korean text, use standard font settings
new TextRun({
    text: "한글 텍스트",
    font: "Malgun Gothic",  // 맑은 고딕
    size: 22  // 11pt (22 half-points)
})

// Alternative fonts for Korean
// "Nanum Gothic" - 나눔고딕
// "Batang" - 바탕
// "Dotum" - 돋움
```

## Common Patterns for Meeting Minutes

### Single 7-Row Table Structure (정확한 회의록 구조)

Korean meeting minutes use a specific 7-row table structure with proper alignment:

```javascript
const meetingTable = new Table({
    width: { size: 100, type: WidthType.PERCENTAGE },
    borders: {
        top: { style: BorderStyle.SINGLE, size: 1 },
        bottom: { style: BorderStyle.SINGLE, size: 1 },
        left: { style: BorderStyle.SINGLE, size: 1 },
        right: { style: BorderStyle.SINGLE, size: 1 },
        insideHorizontal: { style: BorderStyle.SINGLE, size: 1 },
        insideVertical: { style: BorderStyle.SINGLE, size: 1 }
    },
    rows: [
        // ROW 1: Title (Centered H&V, light blue background, bold)
        new TableRow({
            children: [
                new TableCell({
                    columnSpan: 3,
                    shading: { fill: "D6EAF8", type: ShadingType.CLEAR },
                    verticalAlign: VerticalAlign.CENTER,
                    children: [new Paragraph({ 
                        children: [
                            new TextRun({ text: "회 의 록", bold: true, size: 28 })
                        ],
                        alignment: AlignmentType.CENTER
                    })]
                })
            ]
        }),
        
        // ROW 2: Date/Time (2-col span) | Location (1-col)
        // Left horizontal, Center vertical alignment
        new TableRow({
            children: [
                new TableCell({
                    columnSpan: 2,
                    verticalAlign: VerticalAlign.CENTER,
                    children: [new Paragraph({ 
                        text: "일   시 : 2024년 11월 17일(월) 14:00",
                        alignment: AlignmentType.LEFT
                    })]
                }),
                new TableCell({
                    verticalAlign: VerticalAlign.CENTER,
                    children: [new Paragraph({ 
                        text: "회의장소 : 회의실 A",
                        alignment: AlignmentType.LEFT
                    })]
                })
            ]
        }),
        
        // ROW 3: Organizer (2-col span) | Author (1-col)
        // Left horizontal, Center vertical alignment
        new TableRow({
            children: [
                new TableCell({
                    columnSpan: 2,
                    verticalAlign: VerticalAlign.CENTER,
                    children: [new Paragraph({ 
                        text: "주   관 : 기획팀",
                        alignment: AlignmentType.LEFT
                    })]
                }),
                new TableCell({
                    verticalAlign: VerticalAlign.CENTER,
                    children: [new Paragraph({ 
                        text: "작 성 자 : 홍길동 주임",
                        alignment: AlignmentType.LEFT
                    })]
                })
            ]
        }),
        
        // ROW 4: Attendees (2-col span) | Recipients+Copies (1-col)
        // Left horizontal, Center vertical alignment
        // NOTE: Row 4 is 2 columns, not 3!
        new TableRow({
            children: [
                new TableCell({
                    columnSpan: 2,  // Attendees span 2 columns
                    verticalAlign: VerticalAlign.CENTER,
                    children: [
                        new Paragraph({ 
                            text: "참 석 자 : -(국민대학교) 고한준 교수",
                            alignment: AlignmentType.LEFT
                        }),
                        new Paragraph({ 
                            text: "         -(중부대학교) 김성규 교수",
                            alignment: AlignmentType.LEFT
                        })
                    ]
                }),
                new TableCell({
                    verticalAlign: VerticalAlign.CENTER,
                    children: [new Paragraph({ 
                        text: "보고대상 : 내부보고    1부",  // Combined in one cell
                        alignment: AlignmentType.LEFT
                    })]
                })
            ]
        }),
        
        // ROW 5: Empty separator row (no left/right borders)
        new TableRow({
            height: { value: 200, rule: "exact" },
            children: [
                new TableCell({
                    columnSpan: 3,
                    borders: {
                        left: { style: BorderStyle.NONE },
                        right: { style: BorderStyle.NONE }
                    },
                    children: [new Paragraph({ text: "" })]
                })
            ]
        }),
        
        // ROW 6: Content header (Centered H&V, light blue background, bold)
        new TableRow({
            children: [
                new TableCell({
                    columnSpan: 3,
                    shading: { fill: "D6EAF8", type: ShadingType.CLEAR },
                    verticalAlign: VerticalAlign.CENTER,
                    children: [new Paragraph({ 
                        children: [
                            new TextRun({ text: "내    용", bold: true })
                        ],
                        alignment: AlignmentType.CENTER
                    })]
                })
            ]
        }),
        
        // ROW 7: All content (3-col span)
        // Left horizontal, Top vertical alignment
        new TableRow({
            children: [
                new TableCell({
                    columnSpan: 3,
                    verticalAlign: VerticalAlign.TOP,
                    children: [
                        new Paragraph({ 
                            text: "1. 회의명 : 제1회 정기회의",
                            alignment: AlignmentType.LEFT
                        }),
                        new Paragraph({ text: "" }),  // Empty line
                        new Paragraph({ 
                            text: "2. 회의내용",
                            alignment: AlignmentType.LEFT
                        }),
                        new Paragraph({ 
                            text: "ㅇ 주요 안건 논의",
                            alignment: AlignmentType.LEFT
                        }),
                        // ... more content paragraphs
                    ]
                })
            ]
        })
    ]
});

const doc = new Document({
    sections: [{ children: [meetingTable] }]
});
```

### Key Points for Meeting Minutes Structure

1. **Exact 7 rows**: Don't add or remove rows from this structure
2. **Light blue background**: Use `shading: { fill: "D6EAF8", type: ShadingType.CLEAR }` for title and content header
3. **Bold text**: Both "회 의 록" and "내 용" should be bold
4. **Column spans**: 
   - Row 1, 5, 6, 7: 3-column span
   - Row 2, 3: 2+1 column layout
   - Row 4: **2+1 column layout** (Attendees span 2 columns, Recipients+Copies in 1 column)
5. **Alignment rules**:
   - "회 의 록" and "내 용": Centered H&V, bold
   - All other cells: Left horizontal, Center vertical
   - Content body (Row 7): Left horizontal, Top vertical
6. **Vertical alignment**: Use `verticalAlign: VerticalAlign.CENTER` or `VerticalAlign.TOP`
7. **Label formatting**: Labels and values in same cell (e.g., "일   시 : [value]")
8. **Separator row borders**: Row 5 has no left/right borders to visually separate the document into two sections

### Vertical Alignment Options

```javascript
// Import VerticalAlign
const { VerticalAlign } = require("docx");

// Apply to table cells
new TableCell({
    verticalAlign: VerticalAlign.TOP,     // Top alignment
    verticalAlign: VerticalAlign.CENTER,  // Center alignment (default for most cells)
    verticalAlign: VerticalAlign.BOTTOM,  // Bottom alignment
    children: [...]
})
```

### Header Section (Table Format)

```javascript
const headerTable = new Table({
    width: { size: 100, type: WidthType.PERCENTAGE },
    rows: [
        // Date and Location row
        new TableRow({
            children: [
                new TableCell({
                    width: { size: 20, type: WidthType.PERCENTAGE },
                    children: [new Paragraph({ 
                        text: "일 시",
                        alignment: AlignmentType.CENTER 
                    })]
                }),
                new TableCell({
                    width: { size: 30, type: WidthType.PERCENTAGE },
                    children: [new Paragraph({ 
                        text: "2024년 11월 17일(월) 14:00~16:00" 
                    })]
                }),
                new TableCell({
                    width: { size: 20, type: WidthType.PERCENTAGE },
                    children: [new Paragraph({ 
                        text: "회의장소",
                        alignment: AlignmentType.CENTER 
                    })]
                }),
                new TableCell({
                    width: { size: 30, type: WidthType.PERCENTAGE },
                    children: [new Paragraph({ 
                        text: "회의실 A" 
                    })]
                })
            ]
        })
    ]
});
```

### Content Section with Bullets

```javascript
// Korean-style bullet points
const contentParagraphs = [
    new Paragraph({
        text: "○ 첫 번째 안건",
        spacing: { after: 100 }
    }),
    new Paragraph({
        text: " - 세부 내용 1",
        spacing: { after: 100 }
    }),
    new Paragraph({
        text: " - 세부 내용 2",
        spacing: { after: 100 }
    })
];
```

### Multi-line Cell Content

```javascript
new TableCell({
    children: [
        new Paragraph({ text: "-(재단) 김철수 실장, 이영희 팀장," }),
        new Paragraph({ text: " 박민수 주임" }),
        new Paragraph({ text: "-(외부) 정수진 교수" })
    ]
})
```

## Spacing Guidelines

```javascript
// Spacing is in twentieths of a point (1pt = 20 units)
spacing: {
    before: 200,  // 10pt before
    after: 400    // 20pt after
}

// Common spacing values:
// 100 = 5pt
// 200 = 10pt
// 240 = 12pt (standard line spacing)
// 400 = 20pt
```

## Complete Example

```javascript
const docx = require("docx");
const fs = require("fs");

const { Document, Packer, Paragraph, Table, TableCell, TableRow, 
        WidthType, BorderStyle, AlignmentType } = docx;

const doc = new Document({
    sections: [{
        children: [
            // Title
            new Paragraph({
                text: "회 의 록",
                heading: "Heading1",
                alignment: AlignmentType.CENTER,
                spacing: { after: 400 }
            }),
            
            // Content
            new Paragraph({
                text: "1. 회의명 : 정기회의",
                spacing: { after: 200 }
            }),
            
            new Paragraph({
                text: "2. 회의내용",
                spacing: { after: 100 }
            }),
            
            new Paragraph({
                text: "○ 주요 안건 논의",
                spacing: { after: 100 }
            })
        ]
    }]
});

// Save
Packer.toBuffer(doc).then(buffer => {
    fs.writeFileSync("회의록.docx", buffer);
    console.log("문서가 생성되었습니다!");
});
```

## Troubleshooting

### Korean Characters Not Displaying
- Ensure the font supports Korean characters (Malgun Gothic, Nanum Gothic)
- Set font explicitly in TextRun options

### Table Borders Not Showing
- Check border style is set to BorderStyle.SINGLE
- Verify size is greater than 0

### Spacing Issues
- Use spacing property in Paragraph options
- Remember spacing values are in twentieths of a point

### Cell Merging
- Use columnSpan for horizontal merging
- Use rowSpan for vertical merging
- Only set on the first cell in the merge range

## Best Practices

1. **Consistent Formatting**: Use the same font family throughout
2. **Proper Spacing**: Add appropriate spacing between sections
3. **Table Structure**: Use tables for structured header information
4. **Clear Hierarchy**: Use heading styles for main sections
5. **Korean Conventions**: Follow Korean business document standards
   - Use "○" for main bullet points
   - Use "-" for sub-items
   - Include proper spacing after colons and bullet points

## Additional Resources

- Official docx documentation: https://docx.js.org/
- GitHub repository: https://github.com/dolanmiu/docx
