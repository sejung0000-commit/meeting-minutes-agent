"""
녹취록 -> 회의록(.docx) -> 메일 발송을 한 번에 잇는 파이프라인 스크립트.

meeting_info.json은 Claude가 녹취록을 읽고 ddokham-meeting-minute 스킬의 항목
구조(요약/결정사항/할 일)에 맞춰 직접 작성한다 (요약은 LLM이 담당하는 부분이라
이 스크립트가 대신하지 않는다). 이 스크립트는 그 뒤의 "문서 생성 -> 테스트 발송
-> (승인 시) 실제 발송"을 명령어 한 번으로 묶어 실행해준다.

사용법:
    # 회의록 생성 + 본인 테스트 발송까지 자동 실행 (항상 이 형태로 먼저 실행)
    python scripts/pipeline.py --meeting-info <json> --out-dir <날짜폴더> \
        --subject "<제목>" --body-file <본문.txt 경로>

    # 테스트 메일을 사용자가 확인/승인한 뒤에만, --send를 추가해 팀 전체 발송
    python scripts/pipeline.py --meeting-info <json> --out-dir <날짜폴더> \
        --subject "<제목>" --body-file <본문.txt 경로> --send
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / ".claude" / "skills" / "ddokham-meeting-minute" / "assets"))
from generate_docx import generate_meeting_minutes  # noqa: E402

SEND_MAIL = PROJECT_ROOT / ".claude" / "skills" / "meeting-mail-sender" / "scripts" / "send_mail.py"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--meeting-info", required=True, help="회의록 내용 JSON 경로")
    parser.add_argument("--out-dir", required=True, help="회의록을 저장할 날짜 폴더")
    parser.add_argument("--subject", required=True)
    parser.add_argument("--body-file", required=True)
    parser.add_argument("--send", action="store_true",
                         help="테스트 발송 대신 팀 전체 발송을 실행한다 (사용자 승인 후에만 사용)")
    args = parser.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    with open(args.meeting_info, encoding="utf-8") as f:
        info = json.load(f)

    safe_name = "".join(c for c in info["meeting_name"][:20] if c not in '\\/:*?"<>|')
    docx_path = out_dir / f"회의록_{safe_name}.docx"
    generate_meeting_minutes(info, str(docx_path))
    print(f"[1/2] 회의록 생성 완료: {docx_path}")

    mode = "send" if args.send else "test"
    result = subprocess.run([
        sys.executable, str(SEND_MAIL),
        "--mode", mode,
        "--attachment", str(docx_path),
        "--subject", args.subject,
        "--body-file", args.body_file,
    ])
    if result.returncode != 0:
        print("[2/2] 메일 발송 실패", file=sys.stderr)
        sys.exit(result.returncode)

    if args.send:
        print("[2/2] 팀 전체 발송 완료.")
    else:
        print("[2/2] 테스트 발송 완료. 수신 확인 후 --send 옵션을 추가해 다시 실행하면 팀 전체 발송됩니다.")


if __name__ == "__main__":
    main()
