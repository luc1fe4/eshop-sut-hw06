# Sơ đồ sinh viên tự vẽ

PENDING_STUDENT_DRAWING. Chưa có final PNG/Mermaid. Không có diagram do AI vẽ trong gói.

Thành phần gợi ý: source loader; source/version registry; contract extractor; uncertainty register; EP/BVA/state/security/schema designers; consolidator/deduplicator; human audit gate; approved exporter; fixture runner; evidence collector. Quan hệ: loader cấp nguồn cho extractor; contract và uncertainties cấp từng designer; consolidator liên kết source với case; gate quyết định approved subset; exporter cấp collection cho runner; collector trả result về RTM. Đây là mô tả hỗ trợ, không phải thiết kế đã được sinh viên quyết định.

Bạn cần tự quyết định: một agent hay nhiều stage? Người duyệt can thiệp ở đâu? Thiếu contract thì block hay exploratory? Lưu provenance bằng JSON hay DB? Tách executor ra sao? Deterministic renderer so với LLM generation trực tiếp có tradeoff gì?

Checklist: tự chọn thành phần/quan hệ; tự vẽ bằng công cụ tùy ý; thể hiện input/output, gate và nhánh uncertainty; giải thích lựa chọn bằng lời của bạn; lưu evidence/generator-diagram.png; ghi ngày/công cụ/tác giả; đối chiếu pseudocode; không tính các gợi ý trên là quyết định cá nhân đã thực hiện.
