# Báo cáo lỗi Toolshop BUGGY

Hai ca dưới đây được chạy trên Chromium ngày 02/12/2026 từ nhánh `feature/buoi-4`. Cùng một bộ assertion đạt trên PROD và phát hiện các hành vi dưới đây trên BUGGY.

Chạy lại hai ca trong Terminal BUGGY.

```bash
pytest tests/buoi4/test_b4_loose.py -k 'b4_b or b4_d' -v \
  --screenshot only-on-failure --tracing retain-on-failure
```

| Mã | Chức năng | Tóm tắt | Mức độ đề xuất | Ca phát hiện |
|---|---|---|---|---|
| BUG-001 | Giỏ hàng | Thành tiền từng dòng hiển thị bằng 0 | Trung bình | B4.b |
| BUG-002 | Đăng nhập | Form trống chỉ báo lỗi thông tin đăng nhập chung | Thấp | B4.d |

## BUG-001 – Thành tiền sản phẩm hiển thị bằng 0

- **Môi trường** [Toolshop BUGGY](https://with-bugs.practicesoftwaretesting.com/)
- **Các bước tái hiện**
  1. Mở trang chủ trong phiên mới có giỏ rỗng.
  2. Mở **Combination Pliers**, nhập số lượng **2** và bấm **Add to cart**.
  3. Mở giỏ bằng biểu tượng trên thanh điều hướng. Đọc **Quantity**, **Price** và **Total** của dòng sản phẩm.
- **Mong đợi** Với số lượng `2` và đơn giá `$14.15`, cả thành tiền dòng và tổng giỏ một sản phẩm đều là `$28.30`.
- **Thực tế** Thành tiền dòng là `$00.00`, còn tổng giỏ là `$28.30`.
- **Test** `tests/buoi4/test_b4_loose.py::test_b4_b_cart_has_a_total`
- **Bằng chứng** [Ảnh giỏ hàng](screenshots/BUG-001.png)

## BUG-002 – Đăng nhập trống thiếu lỗi của từng trường

- **Môi trường** [Trang đăng nhập BUGGY](https://with-bugs.practicesoftwaretesting.com/#/auth/login)
- **Các bước tái hiện**
  1. Mở trang đăng nhập.
  2. Để trống cả email và mật khẩu, rồi bấm **Login**.
  3. Quan sát thông báo cạnh các trường và dưới nút **Login**.
- **Mong đợi** Trang vẫn ở màn hình đăng nhập và hiển thị `Email is required` cùng `Password is required`.
- **Thực tế** Trang vẫn ở màn hình đăng nhập nhưng chỉ hiện `Invalid email or password`.
- **Test** `tests/buoi4/test_b4_loose.py::test_b4_d_login_empty_form_stays_on_login`
- **Bằng chứng** [Ảnh lỗi đăng nhập](screenshots/BUG-002.png)
