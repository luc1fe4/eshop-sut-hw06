# Sơ đồ kiến trúc AI Test Generator

- **Trạng thái:** Đã hoàn thiện (`docs/generator-diagram.mmd` và `evidence/generator-diagram.png`).
- **Quyết định thiết kế đã chốt (đối chiếu với `docs/generator-design.md`):**
  1. **Kiến trúc:** Multi-stage tuần tự A–G (thay vì single-pass prompt) để bảo toàn truy vết nguồn và giảm hallucination.
  2. **Source Drift Guard:** Kiểm tra SHA-256 của đặc tả và SUT qua `evidence/source-manifest.json`; nếu drift thì dừng và phân tích lại.
  3. **Xử lý thiếu contract:** Nhánh `UNSPECIFIED` đưa vào Uncertainty Register và đánh dấu `BLOCKED` (28 cases), không tự suy diễn oracle pass.
  4. **Human Audit Gate:** Đặt giữa Stage G và Deterministic Renderer; duyệt `105/105` cases AI + bổ sung 15 cases mở rộng trước khi render Postman collection.
  5. **Provenance & Tách Executor:** Lưu provenance bằng JSON (`cases.original.json`, `cases.corrected.ai.json`, `cases.student.json`); tách riêng `build-collection.cjs` và `run-suite.cjs` chạy trên bản sao `.runtime/` cô lập.
