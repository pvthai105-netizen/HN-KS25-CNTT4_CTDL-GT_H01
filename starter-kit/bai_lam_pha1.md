# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên: Phạm Văn Thái**
- **Lớp: CNTT4**
- **Link repository: https://github.com/pvthai105-netizen/HN-KS25-CNTT4_CTDL-GT_H01.git**
- **Hệ điều hành (Windows/macOS): Windows**
- **Phiên bản Python (gõ `python --version`): Python 3.14.5**

## 4.1. Phân tích độ phức tạp


| Hàm         | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                                                                                                                                                                 |
| ------------ | --------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| tim_don_giat | O(n)                                    | trường hợp xấu nhất là (đơn giặt không tồn tại hoặc ở cuối) phải duyệt toàn bộ danh sách                                                                                       |
| loc_trung    | O(n)                                    | trường hợp xấu nhất là không có đơn nào trong mảng ket_qua trùng với ds hiện tại phải duyệt toàn bộ và thêm lần lượt vào duyệt toàn bộ là O(n) thêm append là O(1) |
| goi_het      | O(n)                                    | trường hợp xấu nhất là khi còn phần tử trong danh sách thì vòng lặp vẫn tiếp tục chạy                                                                                            |

## 4.2. Hàng đơn giặt chờ giặt

> Chấm trực tiếp trên file cleanpro/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [X]  enqueue
- [X]  dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [X]  size

## 4.3. Lịch nhận đồ có nút Hoàn tác

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [X]  huy_nhan
- [X]  hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [X]  hoan_tac đẩy thao tác vào _lam_lai
- [X]  lam_lai
- [X]  dat_nhan, huy_nhan xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file cleanpro/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
la_doi_xung("TT")
```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range

```

### b) Nguyên nhân

Nguyên nhân là trường hợp cơ sở đang xét thiếu trường hợp dẫn tới hàm chẵn sẽ không bao giờ bị bắt vì luôn bắt 2 phần tử đầu cuối tới khi còn lại sẽ là 0 mà trường hợp cơ sở chỉ bắt 1 nên 0 bị bỏ xót dẫn tới lỗi ngoài phạm vi hàm và chỉ bắt được trường hợp lẻ phần tử
