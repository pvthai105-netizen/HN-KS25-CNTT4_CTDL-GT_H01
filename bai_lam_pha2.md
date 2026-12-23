# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên: Phạm Văn Thái**
- **Lớp: CNTT4**
- **Link repository: https://github.com/pvthai105-netizen/HN-KS25-CNTT4_CTDL-GT_H01.git**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini): ChatGPT**
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng: https://chatgpt.com/share/6b2b7f4b-8290-83ec-ad5a-751ec8fd17c4**

## 4.6. Đơn giặt rời hàng chờ

> Chấm trực tiếp trên file cleanpro/hang_doi.py (phương thức roi_hang).

- [X]  roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file cleanpro/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                                                                                                                                [100%]
2 passed in 0.01s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("DG-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có DG-111, đơn giặt đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng DG-111, DG-222, DG-333; đơn giặt cuối rời hàng, sau đó thêm DG-444
   roi_hang trả True; to_list() = ['DG-111', 'DG-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm DG-444: to_list() = ['DG-111', 'DG-222', 'DG-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng DG-111, DG-222; gọi roi_hang("DG-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['DG-111', 'DG-222']; size() = 2; head is None: False; tail is None: False

```


| Trường hợp                                                        | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
| -------------------------------------------------------------------- | --------------------------- | ------------------ |
| TH1. Hàng rỗng                                                     | Đúng                      |                    |
| TH2. Hàng chỉ có 1 đơn giặt, đơn giặt đó rời hàng       | Đúng                      |                    |
| TH3. Đơn giặt cuối rời hàng, sau đó thêm 1 đơn giặt mới | Đúng                      |                    |
| TH4. Mã đơn giặt không có trong hàng                          | Đúng                      |                    |

### b) Độ phức tạp của roi_hang


| Bước                                                              | Độ phức tạp (xấu nhất) | Lý do (một câu)                                                                                                             |
| ------------------------------------------------------------------- | ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| Tìm node có giá trị value                                       | O(n)                         | trường hợp xấu nhất là không tồn tại giá trị và giá trị nằm ở self.tail vì cả 2 đều phải duyệt tới hết |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1)                         | vì đã có head nên chỉ cần trỏ head sang node tiếp theo là được                                                    |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Nếu đổi sang ds liên kết đôi thì độ phức tạp không đổi vì vẫn phải tìm value trong hàng
