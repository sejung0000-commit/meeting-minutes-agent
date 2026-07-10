# 회의록 발송 에이전트

이 프로젝트는 **녹취록 업로드 → 회의록 작성 → 팀원 메일 발송**을 자동으로 이어주는 에이전트다.

## 전체 흐름

1. 사용자가 녹취록(txt/pdf 등)을 업로드하고 회의록 작성/발송을 요청한다.
2. 녹취록을 읽고 `ddokham-meeting-minute` 스킬의 항목 구조(요약/결정사항/할 일 매핑, 아래 표 참고)에 맞춰 `meeting_info.json`을 직접 작성한다. (요약은 LLM이 담당하는 부분이라 스크립트가 대신하지 않는다.)
3. `scripts/pipeline.py`를 실행해 **회의록(.docx) 생성 + 발신 계정 앞 테스트 메일 발송**을 한 번에 처리한다:
   ```
   python scripts/pipeline.py --meeting-info <meeting_info.json> --out-dir <오늘날짜폴더> \
       --subject "[회의록] {회의명} ({날짜})" --body-file <본문.txt>
   ```
4. 사용자에게 생성된 회의록과 테스트 메일 수신 여부를 확인/승인받는다.
5. 승인을 받으면 같은 명령에 `--send`를 추가해 재실행한다. `config/recipients.md`에 등록된 팀원 전체에게 실제 발송된다.
   ```
   python scripts/pipeline.py --meeting-info <meeting_info.json> --out-dir <오늘날짜폴더> \
       --subject "[회의록] {회의명} ({날짜})" --body-file <본문.txt> --send
   ```
6. 발송 결과를 해당 날짜 폴더의 `발송로그.md`에 기록한다.

## 작업 규칙

- **날짜 폴더**: 산출물(회의록, 발송 로그 등)이 생기는 작업을 할 때마다 오늘 날짜의 폴더(`YYYY-MM-DD/`)를 만들고 그 안에 저장한다. 같은 날 여러 번 작업하면 `YYYY-MM-DD-2`처럼 번호를 붙인다.
- **회의록 작성**은 반드시 `.claude/skills/ddokham-meeting-minute` 스킬을 사용한다. 임의 포맷으로 만들지 않는다.
- **메일 발송**은 반드시 `.claude/skills/meeting-mail-sender` 스킬을 사용한다.
- **되돌리기 어려운 작업(팀원 전체 메일 발송)은 항상 사용자 승인 후에만 실행한다.** 테스트 발송(발신 계정 앞) → 사용자 확인 → 실제 발송의 순서를 절대 건너뛰지 않는다.
- **수신자**는 `config/recipients.md`에 등록된 주소만 사용한다. 목록에 없는 주소를 임의로 추가하지 않는다.
- **자격증명**은 `.env`(gitignore 대상)로만 관리한다. Gmail 앱 비밀번호 등을 코드나 문서에 평문으로 남기지 않는다.

## 회의록 항목 매핑

`ddokham-meeting-minute` 스킬은 고정된 표 구조(제목/일시·장소/주관·작성자/참석자·보고대상/내용)를 사용한다. "내용" 영역 안에서 아래처럼 매핑해 작성한다.

| 요청 항목 | 스킬 내 위치 | 형식 |
|---|---|---|
| 요약 | 회의내용 | ㅇ 주요 논의 흐름 요약 |
| 결정사항 | 주요의견 | ㅇ 결정된 사항 위주로 정리 |
| 할 일 | 회의결과 | `- [담당자] 내용 (기한: MM/DD)` 형식의 목록 |

## 수신자 / 발신 계정

- 발신: sejung0000@gmail.com (앱 비밀번호는 `.env`의 `SMTP_APP_PASSWORD`)
- 수신자 목록: [config/recipients.md](config/recipients.md) 참고 (현재는 이세정/sejung0000@gmail.com 1명 — 발신 계정과 동일하므로 테스트 발송과 실제 발송 결과가 같은 계정으로 간다는 점을 사용자에게 안내할 것)

## 폴더 구조

```
CLAUDE.md
.claude/skills/
  ddokham-meeting-minute/   # 회의록(.docx) 작성 스킬
    assets/generate_docx.py #   python-docx 생성 스크립트 (Node.js 미설치 환경 대응)
  meeting-mail-sender/      # Gmail SMTP 발송 스킬
    scripts/send_mail.py    #   --mode test|send 로 발송
scripts/
  pipeline.py                # 회의록 생성 + 메일 발송을 한 번에 잇는 통합 실행 스크립트
config/
  recipients.md             # 수신자 목록
  .env.example              # SMTP 자격증명 예시 (.env는 gitignore)
YYYY-MM-DD/                 # 작업 세션별 산출물 (meeting_info.json, 회의록.docx, 본문.txt, 발송로그.md)
```

## 파이프라인 스크립트 (scripts/pipeline.py)

`meeting_info.json`(회의명/일시/장소/주관/작성자/참석자/보고대상 + 요약·결정사항·할일 목록)을 입력받아
1) `ddokham-meeting-minute`의 `generate_docx.py`로 회의록을 생성하고,
2) `meeting-mail-sender`의 `send_mail.py`를 호출해 메일을 발송한다.
`--send` 없이 실행하면 항상 테스트 모드로만 동작하므로, 실수로 팀 전체 발송이 먼저 나가는 일이 없다.
