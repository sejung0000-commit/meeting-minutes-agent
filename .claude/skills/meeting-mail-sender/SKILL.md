---
name: meeting-mail-sender
description: Send a generated Korean meeting-minutes document (.docx) to recipients over Gmail SMTP, always test-sending to the sender's own address first and only sending to the full team after explicit user approval. Use when the user asks to email/send the 회의록 that was just created, or to notify team members about a meeting via email.
---

# Meeting Mail Sender

## Overview

`config/recipients.md`에 등록된 팀원에게 회의록(.docx)을 Gmail SMTP로 발송한다.
`scripts/send_mail.py`를 사용하며, **항상 테스트 발송 → 사용자 승인 → 실제 발송** 순서를 지킨다.

## 사전 준비 (최초 1회)

1. Gmail 계정에 2단계 인증이 켜져 있어야 한다.
2. Google 계정 설정 > 보안 > 앱 비밀번호에서 앱 비밀번호를 발급받는다.
3. `config/.env.example`을 복사해 `config/.env`로 저장하고 `SMTP_USER`, `SMTP_APP_PASSWORD`를 채운다.
4. `config/.env`는 절대 커밋/공유하지 않는다 (`.gitignore`에 등록되어 있음).

## Workflow

1. **첨부파일 확인**: 발송할 회의록 `.docx` 경로를 확인한다.
2. **제목/본문 작성**: 제목은 `[회의록] {회의명} ({날짜})` 형식을 기본으로 하고, 본문은 회의명과 핵심 요약 1~2줄, 첨부파일 안내를 포함한다.
3. **테스트 발송 (필수, 항상 먼저)**:
   ```
   python .claude/skills/meeting-mail-sender/scripts/send_mail.py \
       --mode test \
       --attachment "<회의록.docx 경로>" \
       --subject "<제목>" \
       --body-file "<본문 텍스트 파일 경로>"
   ```
   `config/.env`의 `SMTP_USER` 주소로만 발송된다.
4. **사용자 승인 대기**: 테스트 메일이 정상 수신됐는지 사용자에게 확인받는다. 승인 전에는 절대 5번으로 넘어가지 않는다.
5. **실제 발송**:
   ```
   python .claude/skills/meeting-mail-sender/scripts/send_mail.py \
       --mode send \
       --attachment "<회의록.docx 경로>" \
       --subject "<제목>" \
       --body-file "<본문 텍스트 파일 경로>"
   ```
   `config/recipients.md`에 등록된 모든 이메일로 발송된다.
6. **발송 로그 기록**: 발송 결과(수신자, 시각, 성공 여부)를 해당 작업 날짜 폴더의 `발송로그.md`에 남긴다.

## 안전 규칙

- `--mode send`(팀 전체 발송)는 사용자가 명시적으로 승인했을 때만 실행한다.
- 수신자는 `config/recipients.md`에 등록된 주소만 사용한다. 스크립트가 자동으로 이 파일에서 이메일을 추출한다.
- 자격증명은 `config/.env`에서만 읽는다. 절대 코드나 대화에 평문으로 노출하지 않는다.

## Resources

### scripts/send_mail.py
Gmail SMTP(smtplib, TLS 587)로 첨부파일 포함 메일을 발송하는 Python 스크립트.
`--mode test`는 발신 계정 자신에게만, `--mode send`는 `config/recipients.md`의 전체 수신자에게 발송한다.
