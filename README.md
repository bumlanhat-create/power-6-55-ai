# Power 6/55 AI

Ứng dụng phân tích xác suất tham khảo cho Power 6/55.

> Cảnh báo: ứng dụng không thể biết trước tương lai và không đảm bảo trúng thưởng. Kết quả xổ số là ngẫu nhiên; bộ số sinh ra chỉ phục vụ nghiên cứu dữ liệu và giải trí.

## Chạy nhanh

Yêu cầu Python 3.10+.

```bash
python predictor.py --data data/sample_draws.csv --seed 2026
```

Dữ liệu CSV gồm: `date,n1,n2,n3,n4,n5,n6,special`.

## Phương pháp

- Tính tần suất xuất hiện có trọng số theo độ mới của kỳ quay.
- Sinh bộ số tham khảo bằng lựa chọn có trọng số.
- Phân tích số đặc biệt độc lập.
- Không tuyên bố đây là khả năng tiên tri hay dự đoán chắc chắn.

## Thu thập dữ liệu

Ứng dụng có bộ thu thập dữ liệu riêng và tự nạp `data/power655_history.csv`. Workflow GitHub Actions cập nhật theo lịch hằng ngày và có thể chạy thủ công. Nguồn hiện tại là trang thống kê công khai bên thứ ba [Xem Nhanh Power 6/55](https://xemnhanh.vn/thong-ke/vietlott/power655/theo-ky); nên đối chiếu với nguồn chính thức trước khi sử dụng.