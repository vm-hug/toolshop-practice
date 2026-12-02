# Toolshop Practice - bài thực hành 4 buổi (Automation Testing)

Repo này là "phòng lab" trên lớp. Mỗi buổi có một thư mục bài tập trong `tests/`. Bài nào chưa làm sẽ đỏ (`NotImplementedError`), làm xong thì xanh. Mục tiêu mỗi buổi: biến đỏ thành xanh, đúng luật.

Hệ thống kiểm thử: Toolshop https://practicesoftwaretesting.com (PROD) và https://with-bugs.practicesoftwaretesting.com (BUGGY).

## 1. Cài đặt (làm ở nhà trước buổi 1, khoảng 15 phút)

Cần Python 3.12, Git và một tài khoản GitHub.

**Tạo repo của em từ repo lớp:** mở https://github.com/jameboykks/toolshop-practice, bấm **Use this template**, chọn **Create a new repository**, đặt tên `toolshop-practice`, chọn **Public**. Repo của em có sẵn toàn bộ bài tập và là nơi em đẩy code, chạy CI ở buổi 3. Sau đó clone repo của em về máy:

Windows (PowerShell):

```powershell
git clone https://github.com/<tài-khoản-của-em>/toolshop-practice.git
cd toolshop-practice
py -3.12 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
copy .env.example .env
python tools/doctor.py
```

macOS / Linux:

```bash
git clone https://github.com/<tài-khoản-của-em>/toolshop-practice.git
cd toolshop-practice
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
cp .env.example .env
python tools/doctor.py
```

`tools/doctor.py` kiểm Python, thư viện, trình duyệt, tệp `.env`, kết nối tới Toolshop và GitHub, Git và Node.js. Thấy dòng "Máy đã sẵn sàng" là xong. Dòng nào ghi `[LỖI]` thì làm theo gợi ý ngay bên dưới rồi chạy lại.

Chạy thử bộ test mẫu: `pytest tests/buoi1/test_b1_spaghetti.py` phải ra `4 passed`.

Cần cài thêm trước buổi 4: Node.js bản LTS (https://nodejs.org/), dùng cho Playwright MCP.

Nên làm trước buổi 2: tạo token GitHub (github.com, Settings, Developer settings, Fine-grained tokens, Generate, không cần chọn quyền nào) rồi điền vào dòng `GITHUB_TOKEN=` trong `.env`. Không có token, cả lớp dùng chung mạng trường chỉ được gọi GitHub API 60 lần mỗi giờ.

URL của hệ thống nằm trong tệp `.env` (BASE_URL, API_URL, ROUTE_PREFIX), không bao giờ nằm trong code. Biến đặt trong terminal sẽ được ưu tiên hơn `.env`. Tệp `.env` không được commit.

## 2. Lệnh hay dùng

```bash
pytest tests/buoi1                         # chạy cả buổi 1
pytest tests/buoi1 -k b1_3                 # chỉ bài B1.3
pytest tests/buoi1 -k b1_3 --headed --slowmo 300   # xem trình duyệt chạy chậm
pytest -m smoke                            # chỉ test gắn nhãn smoke
pytest -n auto                             # chạy song song
pytest --tracing on -k b1_4                # ghi trace
playwright show-trace test-results/<tên-test>/trace.zip
playwright codegen https://practicesoftwaretesting.com   # tìm locator
```

## 3. Cấu trúc

```
pages/          page object (BasePage có sẵn, các trang khác có TODO)
tests/buoi1/    Page Object Model
tests/buoi2/    API Toolshop, API GitHub, route / mock, API + UI
tests/buoi3/    BDD (pytest-bdd) - features/ + step definitions
tests/buoi4/    assertion lỏng cần siết để bắt lỗi trên BUGGY
clinic/         "phòng khám flaky" - 5 test bệnh cần chẩn đoán
data/           dữ liệu JSON cho test data-driven
bai-doc/        bài đọc ôn tập mỗi buổi (đọc sau buổi học)
docs/           mẫu BUG_REPORT.md
.github/        workflows/ci.yml.todo có chỗ trống (buổi 3, điền xong đổi tên thành ci.yml), mẫu Pull Request
tools/doctor.py kiểm tra máy trước buổi học
toolshop/       Toolshop chạy bằng Docker cho CI (buổi 3): không cần sửa, xem bai-doc buổi 3 mục 4.3
conftest.py     fixture dùng chung: api, github, test_user, auth_token, auth_headers, logged_in_page
```

## 4. Luật chơi (giống đồ án cuối kỳ)

1. Locator chỉ nằm trong `pages/`. Assertion chỉ nằm trong `tests/`.
2. Không `time.sleep()`, không `wait_for_timeout()`. Chờ bằng `expect()` hoặc `expect_response()`.
3. Không assert số lượng tuyệt đối hay id cụ thể: PROD có 50 sản phẩm, BUGGY có 26.
4. Mỗi test có docstring 3 ý: mục tiêu, tiền điều kiện, kết quả mong đợi.
5. Không dùng tài khoản dùng chung (`customer@`, `customer2@`, `admin@`) trong test. Test cần đăng nhập dùng tài khoản riêng do fixture `test_user` tạo. Test đăng nhập sai dùng email không tồn tại: Toolshop đếm số lần đăng nhập sai và có thể khoá tài khoản, nếu thử sai trên tài khoản dùng chung là khoá luôn cho cả lớp.

## 5. Chạy trên BUGGY (buổi 4)

BUGGY dùng hash routing (`/#/auth/login`), nên cần thêm `ROUTE_PREFIX`:

```bash
# macOS / Linux
BASE_URL=https://with-bugs.practicesoftwaretesting.com API_URL=https://api-with-bugs.practicesoftwaretesting.com ROUTE_PREFIX=/# pytest tests/buoi4
```

```powershell
# Windows PowerShell
$env:BASE_URL="https://with-bugs.practicesoftwaretesting.com"; $env:API_URL="https://api-with-bugs.practicesoftwaretesting.com"; $env:ROUTE_PREFIX="/#"; pytest tests/buoi4
```

Mở terminal mới (hoặc xoá 3 biến) để quay lại PROD.

Trên CI không dùng site công khai: Cloudflare chặn trình duyệt chạy trên máy của GitHub. Mỗi job tự dựng Toolshop bằng Docker (thư mục `toolshop/`). Job BUGGY chỉ cần `SPRINT: sprint5-with-bugs` và `ROUTE_PREFIX: /#` trong `env:`.

## 6. Nhận bài giải sau mỗi buổi

Sau mỗi buổi, thầy đưa bài giải vào nhánh `bai-giai` của repo lớp (nhánh `main` giữ nguyên bài để trống, để bạn nào tạo repo muộn vẫn có bài để làm). Repo của em tạo từ template nên không tự cập nhật; lấy đúng các tệp cần bằng git (chỉ những tệp được nêu bị thay, bản em tự làm vẫn còn trong lịch sử commit):

```bash
git remote add lop https://github.com/jameboykks/toolshop-practice.git   # làm một lần
git fetch lop
git checkout lop/bai-giai -- pages tests/buoi1/test_b1_pom.py               # ví dụ: sau buổi 1
git commit -m "Take the session 1 reference solution"
```

| Sau buổi | Đường dẫn cần lấy |
|---|---|
| 1 | `pages tests/buoi1/test_b1_pom.py` |
| 2 | `tests/buoi2` |
| 3 | `tests/buoi3 .github/workflows/ci.yml` |
| 4 | `clinic/test_clinic_fixed.py` |

Muốn so bài của em với bài giải trước khi lấy: `git diff HEAD lop/bai-giai -- pages`.

Bài về nhà Sprint 1 (hạn đầu buổi 11/11): làm theo [docs/sprint-1.md](docs/sprint-1.md).

## 7. Bài đọc

Thư mục `bai-doc/` có một bài đọc cho mỗi buổi (25 - 35 phút), cuối bài có câu hỏi tự kiểm tra. Đọc sau buổi học để ôn và trước khi làm phần đồ án tương ứng.

Phiếu thực hành từng buổi (làm theo trên lớp, hoặc làm lại ở nhà nếu nghỉ buổi): `bai-doc/buoi-1-phieu-thuc-hanh.md`, `bai-doc/buoi-2-phieu-thuc-hanh.md`, `bai-doc/buoi-3-phieu-thuc-hanh.md`.

## 8. Bị kẹt?

- Đọc dòng `E ` trong output trước: nó nói locator nào, chờ gì, nhận được gì.
- Chạy `--headed --slowmo 500` để xem.
- Mở trace.
- Sau mỗi buổi giảng viên phát bản `pages/` hoàn chỉnh để ai chậm vẫn theo kịp buổi sau.

## 9. Kết quả thực hành Buổi 4

Kết quả chạy mới trên Chromium, nhánh `feature/buoi-4`. Cách đặt biến cho BUGGY nằm ở [mục 5](#5-chạy-trên-buggy-buổi-4).

| Bài | Lệnh kiểm tra | Kết quả |
|---|---|---|
| B4.1 | PROD `pytest clinic -k patient3_b -q` | `1 passed, 5 deselected`. |
| B4.1 | PROD `pytest clinic -q -n 2` | Ba lượt liên tiếp đều `6 passed` (13,65 s; 10,35 s; 11,54 s). |
| B4.2 | PROD `pytest tests/buoi1 -k b1_7 -v --tracing on` | `2 passed, 11 deselected`. Có trace cho hai chiều sắp xếp. |
| B4.3 | Hai môi trường chạy `pytest tests/buoi4/test_b4_loose.py -v` trước khi siết assertion | PROD `7 passed` (27,63 s). BUGGY `7 passed` (20,98 s). |
| B4.4 | Hai môi trường chạy lại 7 ca sau khi siết assertion | PROD `7 passed` (26,33 s). BUGGY `7 failed` (55,88 s, chạy với `-n 2` và ghi bằng chứng khi đỏ). |
| B4.5 | Xem ảnh và log của B4.b, B4.d trên BUGGY | Hai báo cáo có bước tái hiện và ảnh mới tại [BUG_REPORT.md](docs/BUG_REPORT.md). Chưa có lượt tái hiện độc lập của nhóm khác. |
| B4.6 | PROD `pytest tests/buoi4/test_b4_ai_contact.py -v` ở bản nháp, rồi `pytest tests/buoi4 -v` ở bản đã soát | Bản nháp `1 passed`. Toàn bộ Buổi 4 sau khi soát đạt `8 passed`, gồm ca Contact. |

### B4.1 – Điều đã kiểm tra trong clinic

| Ca | Nguy cơ chập chờn | Cách xử lý trong bản hiện tại |
|---|---|---|
| Tìm kiếm | Đọc danh sách cũ trước khi kết quả về | Chờ `search_completed` rồi mới đọc danh sách. |
| Sắp xếp | Chọn cùng giá trị hai lần, có thể ghép sai phản hồi hoặc chờ request không phát sinh | Đăng ký chờ trước, chọn một lần, kiểm HTTP và chờ `sorting_completed` trước khi đọc giá. Lượt chạy riêng trước khi sửa đã xanh, nên đây là nguy cơ thấy trong code. |
| Giỏ hàng | Một test có thể phụ thuộc giỏ do ca khác tạo | Fixture cấp giỏ riêng cho mỗi ca. Ca thêm sản phẩm chạy riêng được. |
| Đăng ký | Email dùng lại có thể đã tồn tại | Gọi `new_email()` cho từng lần đăng ký. |
| Thanh trượt | Đọc lưới trước khi cập nhật xong sau mỗi lần bấm | Mỗi lần `PageDown` chờ API và đợi tên trong lưới khớp dữ liệu phản hồi. |

### B4.2 – Ba câu trả lời từ trace giá tăng dần

1. Khi chọn giá tăng dần, trình duyệt gửi `QUERY /products` với body `{"page":"0","sort":"price,asc","between":"price,1,100","is_rental":"false"}`.
2. Bước mở trang và chờ phản hồi danh sách đầu tiên có khoảng chờ dài nhất, khoảng **3,13 giây**. Bước chờ dấu hiệu sắp xếp sau thao tác chọn mất khoảng **2,33 giây**.
3. `sorting_completed` đã hiện trong snapshot ngay trước khi đọc giá. Assertion kiểm dấu hiệu này đã chạy xong trước thao tác đọc danh sách.

### B4.4 – Đối chiếu 7 ca sau khi siết assertion

| Ca | PROD | Quan sát trên BUGGY |
|---|---|---|
| a | Đạt | Toast hiện `Oeps, something went wrong.` thay cho thông báo thêm giỏ thành công. |
| b | Đạt | Thành tiền dòng là `$00.00` thay vì `$28.30`. |
| c | Đạt | Có bộ đếm 0 kết quả, thiếu thông báo rỗng mà ca kiểm tra yêu cầu. |
| d | Đạt | Form trống hiện `Invalid email or password` và thiếu thông báo bắt buộc cho trường email. |
| e | Đạt | Liên kết hiện `Contakt` thay cho `Contact`. |
| f | Đạt | API báo 26 sản phẩm, 9 sản phẩm mỗi trang. Giao diện thiếu `data-test="pagination-next"` theo phiếu, dù log có mục `Next page`. Ca này kiểm locator của bài. |
| g | Đạt | Tìm `wrench` trả thêm các kết quả như `Phillips Screwdriver` và `Circular Saw`. |

### B4.6 – Soát test do AI đề xuất

| Kiểm tra | Bản nháp | Bản đã soát |
|---|---|---|
| Locator | Dùng nhóm lỗi chung của `ContactPage`. | Dùng locator `subject-error` trong page object, đã đối chiếu DOM từ trace bản nháp. |
| Chờ | Dùng assertion Playwright. | Vẫn dùng assertion chờ theo trạng thái. |
| Assertion | Tìm thông báo Subject trong nhóm lỗi. | Xác nhận Subject đang trống rồi kiểm nguyên văn lỗi ngay tại trường đó. |
| Đối chiếu API của page object | Dùng `open()`, `submit()` và `errors` có sẵn. | Dùng `subject` có sẵn và locator mới đã xác minh. |
| Cấu trúc | Dùng `ContactPage`. | Giữ `ContactPage` và thêm marker `ui`. |
