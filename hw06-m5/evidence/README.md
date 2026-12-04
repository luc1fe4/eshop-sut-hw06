# Evidence register

Có thật: source-manifest, source-locations, reports/newman/<timestamp>, CLI execution-console.log, generator-demo. Suite JSON/HTML là output thật từ Newman, đã redact secrets fixture local; originals chỉ trong .runtime, không commit. Header wire evidence từ Newman request event có trong transmitted-headers.jsonl; đây không thay thế screenshot Postman.

PENDING / NEEDS_EVIDENCE: authentic Postman console screenshot, bug screenshots, GitHub issues URLs, passing/failing Actions URLs/screenshots/commit hashes, student-drawn diagram, full original Codex transcript export, optional generator demo video.

Capture Postman: chạy harness rồi import collection+environment template; token fixture ephemeral ở .runtime/local.environment.json chỉ dùng với đúng run database. Vì harness kết thúc server sau test, dùng lệnh `node scripts/postman-session.cjs` để giữ môi trường tương tác. Mở Postman Console, send một M5 request, mở request headers và console log X-Student-Id:23120330, chụp màn hình ứng dụng thật. Không chụp một ảnh dựng từ log HTML. Sau capture dừng session bằng Ctrl+C.

Capture bugs: dùng cùng session isolated, reproduce request theo report, mở raw request/status/response + GET verification rồi chụp. Chỉ upload issue khi sinh viên cho phép; attach screenshot thật vào issue và lưu URL.

Computer Use đã thử mở Postman thực: launch bị unknown or expired node_repl continuation; sau reset/inventory không có Postman target window. Console screenshot vẫn NEEDS_EVIDENCE. Không có screenshot được dựng thay.
