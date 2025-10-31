# Trading Bot Nâng Cao (Giai Đoạn 1)

Chào mừng bạn đến với dự án bot giao dịch tự động. Dự án này được xây dựng theo từng giai đoạn, bắt đầu từ nền tảng cốt lõi và dần dần tích hợp các tính năng AI/ML phức tạp.

Phiên bản hiện tại hoàn thành **Giai đoạn 1: Xây Dựng Nền Tảng (Core & Data)**.

## 🎯 Mục Tiêu Giai Đoạn 1

- **Thiết Lập Nền Tảng**: Xây dựng cấu trúc thư mục rõ ràng và module hóa.
- **Kết Nối Dữ Liệu**: Lấy dữ liệu nến lịch sử từ API của OANDA.
- **Kỹ Thuật Tính Năng Cơ Bản**: Tính toán các chỉ báo kỹ thuật phổ biến (RSI, EMA, ATR, MACD).
- **Hệ Thống Thông Báo**: Gửi trạng thái hoạt động của bot đến kênh Discord.
- **Ghi Log Chi Tiết**: Triển khai hệ thống ghi log (logging) chuyên nghiệp để dễ dàng gỡ lỗi.

Ở giai đoạn này, bot **chưa** thực hiện giao dịch hay sử dụng bất kỳ mô hình AI nào.

## 📁 Cấu Trúc Thư Mục

```
.
├── config/
│   └── config.py           # Lưu trữ API keys, webhook URLs và các tham số
├── data_manager/
│   └── data_manager.py     # Module quản lý việc lấy dữ liệu từ OANDA
├── features/
│   └── feature_engineering.py # Module tính toán các chỉ báo kỹ thuật
├── utils/
│   ├── logging_setup.py    # Cấu hình hệ thống logging
│   └── notifications.py    # Module gửi thông báo qua Discord
├── .env.example            # File mẫu cho các biến môi trường
├── main.py                 # Điểm khởi đầu của ứng dụng
├── requirements.txt        # Danh sách các thư viện Python cần thiết
├── TradingBot_Colab.ipynb  # Notebook để chạy trên Google Colab
├── run_local.sh            # Script để chạy bot trên máy local
└── README.md               # Hướng dẫn sử dụng
```

## 🚀 Hướng Dẫn Cài Đặt và Chạy

### 1. Điều Kiện Tiên Quyết

- Python 3.8 trở lên.
- Một tài khoản OANDA (thực hành hoặc live) để lấy API Key.
- Một Discord Server và Webhook URL để nhận thông báo.

### 2. Cài Đặt

**a. Clone a Repository:**

```bash
git clone https://github.com/dangkhoa1402/Trading-Bot-N-ng-Cao.git
cd Trading-Bot-N-ng-Cao
```

**b. Tạo và Kích hoạt Môi trường ảo (Khuyến nghị):**

```bash
python -m venv venv
source venv/bin/activate  # Trên Windows: venv\Scripts\activate
```

**c. Cài đặt các thư viện cần thiết:**

```bash
pip install -r requirements.txt
```

**d. Cấu hình Biến Môi trường:**

Tạo một file `.env` từ file mẫu `.env.example`:

```bash
cp .env.example .env
```

Mở file `.env` và điền các thông tin của bạn vào:

```
OANDA_API_KEY="YOUR_OANDA_API_KEY"
OANDA_ACCOUNT_ID="YOUR_OANDA_ACCOUNT_ID"
DISCORD_WEBHOOK_URL="YOUR_DISCORD_WEBHOOK_URL"
```

### 3. Chạy Bot

#### a. Chạy trên máy Local (Cách đơn giản nhất)

Sử dụng script `run_local.sh`:

```bash
chmod +x run_local.sh
./run_local.sh
```

Hoặc chạy trực tiếp file `main.py`:

```bash
python main.py
```

Nếu mọi thứ thành công, bạn sẽ thấy log hiển thị trên terminal và nhận được hai thông báo trên kênh Discord: một khi bot khởi động và một khi đã tải và xử lý dữ liệu xong.

#### b. Chạy trên Google Colab

1. Mở [Google Colab](https://colab.research.google.com/).
2. Chọn `File > Open notebook`.
3. Chọn tab `GitHub`, dán URL của repository này và chọn file `TradingBot_Colab.ipynb`.
4. Làm theo các hướng dẫn trong notebook để cài đặt và chạy bot. Bạn sẽ cần phải dán các API key của mình trực tiếp vào các ô trong Colab.

## ✅ Kiểm Thử Giai Đoạn 1

Sau khi chạy bot, hãy kiểm tra:
1. **Console Output**: Log có được in ra màn hình không?
2. **Discord Notifications**: Bạn có nhận được thông báo "Bot Started" và "Data Loaded" không?
3. **Logs File**: Một thư mục `logs/` có được tạo ra cùng file `trading_bot.log` không?

---
Chúc mừng! Bạn đã hoàn thành việc thiết lập và chạy Giai đoạn 1 của dự án.
