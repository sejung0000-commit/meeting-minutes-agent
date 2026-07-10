// Korean Meeting Minutes Template - Exact PDF Structure
// 7-row single table with proper alignment settings

const docx = require("docx");
const fs = require("fs");

const { Document, Packer, Paragraph, TextRun, Table, TableCell, TableRow, 
        WidthType, BorderStyle, AlignmentType, ShadingType, VerticalAlign } = docx;

// Meeting Information - Replace with actual data
const meetingInfo = {
    dateTime: "2024년 11월 17일(월) 14:00~16:00",
    location: "회의실 A",
    organizer: "기획팀",
    author: "홍길동 주임",
    attendees: [
        "참 석 자 : -(국민대학교) 고한준 교수",
        "         -(중부대학교) 김성규 교수",
        "         -(중랑문화재단) 오무석 본부장"
    ],
    reportRecipient: "내부보고",
    copies: "1부",
    content: `1. 회의명 : 제1회 정기회의

2. 회의내용
ㅇ 2024년 상반기 사업 실적 보고
 - 주요 사업별 달성률 및 성과 공유
 - 예산 집행 현황 점검
ㅇ 하반기 사업 계획 논의
 - 신규 사업 추진 방향
 - 예산 배분 및 일정 협의

3. 주요의견
 - 상반기 실적이 전반적으로 양호하나, 일부 사업의 추진 일정이 지연되고 있어 하반기 집중 관리 필요
 → 지연 사업에 대한 월별 모니터링 강화 추진

4. 회의결과 : 승인(원안가결)`
};

// Create the single 6-row table
const meetingTable = new Table({
    width: { size: 100, type: WidthType.PERCENTAGE },
    borders: {
        top: { style: BorderStyle.SINGLE, size: 1, color: "000000" },
        bottom: { style: BorderStyle.SINGLE, size: 1, color: "000000" },
        left: { style: BorderStyle.SINGLE, size: 1, color: "000000" },
        right: { style: BorderStyle.SINGLE, size: 1, color: "000000" },
        insideHorizontal: { style: BorderStyle.SINGLE, size: 1, color: "000000" },
        insideVertical: { style: BorderStyle.SINGLE, size: 1, color: "000000" }
    },
    rows: [
        // ROW 1: Title - "회 의 록" (Light blue background, centered horizontal & vertical, bold)
        new TableRow({
            children: [
                new TableCell({
                    columnSpan: 3,
                    shading: { fill: "D6EAF8", type: ShadingType.CLEAR },
                    verticalAlign: VerticalAlign.CENTER,
                    children: [new Paragraph({ 
                        children: [
                            new TextRun({
                                text: "회 의 록",
                                bold: true,
                                size: 28  // 14pt
                            })
                        ],
                        alignment: AlignmentType.CENTER,
                        spacing: { before: 150, after: 150 }
                    })]
                })
            ]
        }),
        
        // ROW 2: Date/Time (2-col span) and Location (1-col)
        // Left horizontal, Center vertical
        new TableRow({
            children: [
                new TableCell({
                    columnSpan: 2,
                    verticalAlign: VerticalAlign.CENTER,
                    children: [new Paragraph({ 
                        text: `일   시 : ${meetingInfo.dateTime}`,
                        alignment: AlignmentType.LEFT,
                        spacing: { before: 120, after: 120 }
                    })]
                }),
                new TableCell({
                    verticalAlign: VerticalAlign.CENTER,
                    children: [new Paragraph({ 
                        text: `회의장소 : ${meetingInfo.location}`,
                        alignment: AlignmentType.LEFT,
                        spacing: { before: 120, after: 120 }
                    })]
                })
            ]
        }),
        
        // ROW 3: Organizer (2-col span) and Author (1-col)
        // Left horizontal, Center vertical
        new TableRow({
            children: [
                new TableCell({
                    columnSpan: 2,
                    verticalAlign: VerticalAlign.CENTER,
                    children: [new Paragraph({ 
                        text: `주   관 : ${meetingInfo.organizer}`,
                        alignment: AlignmentType.LEFT,
                        spacing: { before: 120, after: 120 }
                    })]
                }),
                new TableCell({
                    verticalAlign: VerticalAlign.CENTER,
                    children: [new Paragraph({ 
                        text: `작 성 자 : ${meetingInfo.author}`,
                        alignment: AlignmentType.LEFT,
                        spacing: { before: 120, after: 120 }
                    })]
                })
            ]
        }),
        
        // ROW 4: Attendees (2-col span) | Recipients + Copies (1-col)
        // Left horizontal, Center vertical
        new TableRow({
            children: [
                new TableCell({
                    columnSpan: 2,
                    verticalAlign: VerticalAlign.CENTER,
                    children: meetingInfo.attendees.map(line => 
                        new Paragraph({ 
                            text: line,
                            alignment: AlignmentType.LEFT,
                            spacing: { after: 60 }
                        })
                    )
                }),
                new TableCell({
                    verticalAlign: VerticalAlign.CENTER,
                    children: [new Paragraph({ 
                        text: `보고대상 : ${meetingInfo.reportRecipient}    ${meetingInfo.copies}`,
                        alignment: AlignmentType.LEFT,
                        spacing: { before: 120, after: 120 }
                    })]
                })
            ]
        }),
        
        // ROW 5: Content header - "내 용" (Light blue background, centered horizontal & vertical, bold)
        new TableRow({
            children: [
                new TableCell({
                    columnSpan: 3,
                    shading: { fill: "D6EAF8", type: ShadingType.CLEAR },
                    verticalAlign: VerticalAlign.CENTER,
                    children: [new Paragraph({ 
                        children: [
                            new TextRun({
                                text: "내    용",
                                bold: true
                            })
                        ],
                        alignment: AlignmentType.CENTER,
                        spacing: { before: 120, after: 120 }
                    })]
                })
            ]
        }),
        
        // ROW 6: Content body (Left horizontal, Top vertical)
        new TableRow({
            children: [
                new TableCell({
                    columnSpan: 3,
                    verticalAlign: VerticalAlign.TOP,
                    children: meetingInfo.content.split('\n').map(line => 
                        new Paragraph({ 
                            text: line,
                            alignment: AlignmentType.LEFT,
                            spacing: { after: line === '' ? 120 : 80 }
                        })
                    )
                })
            ]
        })
    ]
});

// Create document with the single table
const doc = new Document({
    sections: [{
        children: [meetingTable]
    }]
});

// Generate and save document
Packer.toBuffer(doc).then(buffer => {
    fs.writeFileSync("meeting_minutes.docx", buffer);
    console.log("Meeting minutes document created successfully!");
});
