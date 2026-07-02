# ==================== PHẦN 1: CHỈ RA LỖI BẰNG TEST CASE ====================

# Test case 1
# Dữ liệu gửi lên:
#     order_id = 999
#
# Kết quả hiện tại:
#     HTTP 200 OK
#     {
#         "message": "Order not found"
#     }
#
# Kết quả đúng mong muốn:
#     HTTP 404 Not Found
#     {
#         "detail": "Không tìm thấy đơn hàng"
#     }
#
# Lỗi phát hiện:
#     API không trả về đúng mã lỗi HTTP 404 khi không tìm thấy đơn hàng.


# Test case 2
# Dữ liệu gửi lên:
#     order_id = 1
#
# Kết quả hiện tại:
#     HTTP 200 OK
#     {
#         "id": 1,
#         "customer_name": "Nguyen Van A",
#         "total_amount": 1500000.0,
#         "profit_margin": 0.25,
#         "supplier_id": "SUP_DELL_01"
#     }
#
# Kết quả đúng mong muốn:
#     HTTP 200 OK
#     {
#         "id": 1,
#         "customer_name": "Nguyen Van A",
#         "total_amount": 1500000.0
#     }
#
# Lỗi phát hiện:
#     API trả về cả hai trường nhạy cảm là profit_margin và supplier_id,
#     vi phạm yêu cầu bảo mật thông tin.