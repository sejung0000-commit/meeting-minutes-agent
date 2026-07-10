"""
회의록(.docx)을 Gmail SMTP로 발송하는 스크립트.

--mode test : config/.env의 SMTP_USER 본인에게만 발송 (항상 먼저 실행)
--mode send : config/recipients.md에 등록된 전체 수신자에게 발송 (사용자 승인 후에만 실행)

사용 예:
    python send_mail.py --mode test --attachment "2026-07-10/회의록.docx" \
        --subject "[회의록] 신입생 충원 전략 회의 (2026-06-25)" \
        --body-file "2026-07-10/메일본문.txt"
"""
import argparse
import re
import smtplib
import sys
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[4]
ENV_PATH = PROJECT_ROOT / "config" / ".env"
RECIPIENTS_PATH = PROJECT_ROOT / "config" / "recipients.md"

SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 587


def load_env(path: Path) -> dict:
    if not path.exists():
        raise FileNotFoundError(
            f"{path} 가 없습니다. config/.env.example을 복사해 config/.env를 만들고 값을 채워주세요."
        )
    env = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        env[key.strip()] = value.strip()
    for required in ("SMTP_USER", "SMTP_APP_PASSWORD"):
        if not env.get(required):
            raise ValueError(f"config/.env에 {required} 값이 비어 있습니다.")
    return env


def load_recipients(path: Path) -> list[str]:
    if not path.exists():
        raise FileNotFoundError(f"{path} 가 없습니다.")
    text = path.read_text(encoding="utf-8")
    emails = re.findall(r"[\w.+-]+@[\w-]+\.[\w.-]+", text)
    # 중복 제거, 순서 유지
    seen = set()
    result = []
    for e in emails:
        if e not in seen:
            seen.add(e)
            result.append(e)
    return result


def build_message(sender: str, recipients: list[str], subject: str, body: str, attachment: Path) -> MIMEMultipart:
    msg = MIMEMultipart()
    msg["From"] = sender
    msg["To"] = ", ".join(recipients)
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain", "utf-8"))

    if attachment:
        if not attachment.exists():
            raise FileNotFoundError(f"첨부파일을 찾을 수 없습니다: {attachment}")
        with open(attachment, "rb") as f:
            part = MIMEApplication(f.read(), Name=attachment.name)
        part["Content-Disposition"] = f'attachment; filename="{attachment.name}"'
        msg.attach(part)

    return msg


def send(env: dict, recipients: list[str], subject: str, body: str, attachment: Path):
    sender = env["SMTP_USER"]
    password = env["SMTP_APP_PASSWORD"].replace(" ", "")
    msg = build_message(sender, recipients, subject, body, attachment)

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.starttls()
        server.login(sender, password)
        server.sendmail(sender, recipients, msg.as_string())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["test", "send"], required=True)
    parser.add_argument("--attachment", required=True, help="첨부할 회의록 .docx 경로")
    parser.add_argument("--subject", required=True)
    parser.add_argument("--body-file", required=True, help="메일 본문 텍스트 파일 경로")
    args = parser.parse_args()

    env = load_env(ENV_PATH)
    attachment = Path(args.attachment)
    body = Path(args.body_file).read_text(encoding="utf-8")

    if args.mode == "test":
        recipients = [env["SMTP_USER"]]
    else:
        recipients = load_recipients(RECIPIENTS_PATH)
        if not recipients:
            print("config/recipients.md에서 이메일을 찾지 못했습니다.", file=sys.stderr)
            sys.exit(1)

    send(env, recipients, args.subject, body, attachment)
    print(f"발송 완료 ({args.mode}): {', '.join(recipients)}")


if __name__ == "__main__":
    main()
