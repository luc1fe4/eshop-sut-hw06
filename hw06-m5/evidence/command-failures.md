# Các lỗi công cụ đã thực sự quan sát

Đây là tổng hợp lỗi từ phiên Codex, không phải transcript xuất tự động. Thời gian message gốc không có API export; không dựng timestamp lịch sử. Mốc execution có trong metadata.json theo từng run.

| Command/action | Error thực | Chẩn đoán và correction |
|---|---|---|
|git status/branch/remote/log|fatal: not a git repository (or any of the parent directories): .git|Source export không có Git metadata; không tạo commit giả|
|Python PDF extraction import pymupdf|ModuleNotFoundError: No module named 'pymupdf'|Dùng pypdf có sẵn|
|PDF text xuất stdout mặc định|UnicodeEncodeError: 'charmap' codec can't encode character|Đặt PYTHONIOENCODING=utf-8 cho extraction|
|npm install sandbox|Name resolution of registry.npmjs.org failed (network diagnostic)|Retry ngoài sandbox đã cài303 packages; package-lock ghi version thật|
|npm config get cache|The cache option is protected, and can not be retrieved in this way|Đặt cache riêng .npm-cache khi cài; không in config credential|
|Newman harness lần đầu|SQLITE_ERROR: no such table: coupons|Source log initialized trước khi queue hoàn tất; chờ seed count4|
|Newman sandbox run|connect EACCES 127.0.0.1:3000|Transport environment error, run không dùng business summary; rerun ngoài sandbox nhận response thật|
|First valid-import DB checks|2 valid cases fail DB check do prefix fixture bị thay|AI builder shared object alias; deep-copy; giữ original và diff11 affected records; final2 cases PASS|
|Skill quick_validate.py|ModuleNotFoundError: No module named 'yaml'|Cả Python thường/bundled thiếu PyYAML; manual frontmatter check passed; không claim official validator passed|
|Create artifact runtime junction sandbox|Access is denied|Retry được phép ngoài sandbox, chỉ junction hw06-m5/tmp/artifacts/node_modules|
|Poppler path đầu tiên|pdftoppm.exe is not recognized|Executable thật ở native/poppler/Library/bin; render thành công|
|Computer Use launch Postman|unknown or expired node_repl continuation|Reset runtime, inventory lại không có Postman target window; screenshot NEEDS_EVIDENCE|
|Final contract review|Phone empty/null optional policy UNSPECIFIED|Chuyển2 cases từ executable sang BLOCKED, giữ original; final77 executed52PASS25FAIL28BLOCKED|

Nguồn độc lập: reports/newman/*/runner-error.txt, backend.log, suite.json, metadata.json, case-results.json; execution-console.log và reproduction-console.log. Lần EACCES ban đầu có lỗi báo79FAIL thay vì BLOCKED; đã công khai trong AI Audit Report và sửa runner. Không gộp kết quả run đó vào kết quả cuối.
