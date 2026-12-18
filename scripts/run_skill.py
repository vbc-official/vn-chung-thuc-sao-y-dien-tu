#!/usr/bin/env python3
"""Python runner and input validator for vn-chung-thuc-sao-y-dien-tu."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "505",
  "slug": "vn-chung-thuc-sao-y-dien-tu",
  "title": "Thủ tục Chứng thực Bản sao Điện tử từ Bản chính và Công chứng Giao dịch Hợp đồng",
  "description": "Hướng dẫn quy trình chứng thực bản sao điện tử từ bản chính trên Cổng Dịch vụ công, sao y bản chính nội bộ chuẩn NĐ 30/2020 và chuẩn bị hồ sơ công chứng hợp đồng tại tổ chức hành nghề công chứng.",
  "category": "Văn bản Hành chính NĐ 30/2020, Hợp đồng & Thủ tục Hành chính",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Loại giấy tờ gốc",
      "detail": "ĐKKD, CCCD, văn bằng, giấy chứng nhận quyền sở hữu hoặc dự thảo hợp đồng."
    },
    {
      "field": "Mục đích sử dụng",
      "detail": "Nộp hồ sơ trực tuyến DVC hay giao dịch dân sự/kinh tế."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra tính hợp lệ của bản chính",
      "actions": [
        "Xác minh bản chính còn nguyên vẹn, không tẩy xóa, đủ dấu và chữ ký hợp lệ.",
        "Phân biệt trường hợp chứng thực điện tử tại UBND/Phòng Tư pháp với sao y nội bộ theo NĐ 30/2020."
      ]
    },
    {
      "stepTitle": "Thực hiện chứng thực điện tử hoặc công chứng",
      "actions": [
        "Đặt lịch hẹn trên Cổng DVC hoặc mang bản chính đến bộ phận Một cửa để scan và ký số bản sao điện tử.",
        "Đối với hợp đồng công chứng: chuẩn bị đủ giấy tờ nhân thân, giấy tờ tài sản và dự thảo hợp đồng A4."
      ]
    }
  ],
  "rules": [
    "Bản sao điện tử được chứng thực từ bản chính có giá trị sử dụng thay cho bản chính trong mọi giao dịch điện tử.",
    "Sao y nội bộ theo NĐ 30/2020: ghi 'SAO Y', tên cơ quan, số/ký hiệu sao và đóng dấu ở trang cuối hoặc góc phải trang đầu."
  ],
  "pitfalls": [
    "Chỉnh sửa tên hoặc nén lại file PDF sau khi đã chứng thực điện tử làm hỏng chữ ký số.",
    "Mang bản photo đi yêu cầu chứng thực bản sao điện tử."
  ],
  "checklist": [
    "Kiểm tra đủ điều kiện bản chính và chọn đúng hình thức chứng thực",
    "Lưu giữ file PDF chứng thực điện tử nguyên vẹn hash chữ ký số"
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
