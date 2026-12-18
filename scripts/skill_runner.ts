import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
