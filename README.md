# Add2Num — Big Number Addition

Cài đặt thuật toán cộng 2 số lớn (biểu diễn dạng chuỗi).

## Cấu trúc project

```
Add2Num/
├── src/
│   └── my_big_number.py      # class MyBigNumber
├── tests/
│   └── test_add.py # Unit tests
├── Makefile
├── README.md
├── pyproject.toml
├── requirements.txt
└── add2num.log
```

## Yêu cầu

- Python 3.8+
- Không cần cài thêm thư viện nào (chỉ dùng thư viện chuẩn)

## Cách clone về máy

```bash
git clone https://github.com/laveanfield/Add2Num
```

## Cài đặt và sử dụng
Ở đây chúng ta sẽ test 3 phương pháp cộng hai số gồm sum, sum1, sum2 thì để lựa chọn test cho hàm sum nào thì ta sẽ set SUM_IMPL tương ứng sum đó trước lệnh command.

```bash
cd Add2Num

python3 -m venv venv

source venv/bin/activate
```

### Người dùng bình thường

```bash
pip install .

add2num "999999999" "1"
# → 1000000000
```

### Developer

```bash
pip install -e ".[dev]"

# Chạy test
SUM_IMPL=sum  python tests/test_add.py
SUM_IMPL=sum1 python tests/test_add.py
SUM_IMPL=sum2 python tests/test_add.py

# Chạy coverage
make coverage
```