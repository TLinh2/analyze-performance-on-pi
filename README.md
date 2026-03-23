# Benchmark MobileNet trên Raspberry Pi

Dự án này nghiên cứu đặc tính hiệu năng của quá trình suy luận (inference) MobileNet trên Raspberry Pi dưới các cấu hình hệ thống khác nhau. Trọng tâm là tìm hiểu cách **batch size**, **song song theo thread**, và **các biến thể model** ảnh hưởng đến cả hiệu năng mô hình và hành vi hệ thống.

Dự án được xây dựng theo tư duy **kết hợp Systems + AI**, nhấn mạnh vào **tính tái lập (reproducibility)**, **cấu trúc thí nghiệm rõ ràng**, và **phân tích dựa trên insight**, thay vì chỉ thu thập dữ liệu thô.

---

## 📌 Mục tiêu

* Phân tích **batch size scaling**
* Đánh giá **thread scaling (song song hóa)**
* So sánh **các biến thể model khác nhau**
* Đo lường **các chỉ số hệ thống** (CPU, RAM, IPC, v.v.)
* Xác định **điểm nghẽn hiệu năng**
* Hiểu giới hạn của việc mở rộng (ví dụ: hành vi theo định luật Amdahl)

---

## Cấu trúc dự án

```
scripts/
├── batch_size/
│   ├── benchmark_model_performance.sh
│   └── ...
├── model/
├── threads/

src/
├── benchmark/
│   ├── benchmark_batch_size/
│   │   ├── model_performance.py
│   │   └── system_behavior.py
│   ├── benchmark_models/
│   └── benchmark_threads/
│
├── utils/
│   ├── plot_models/
│   ├── plot_batch_size/
│   └── plot_threads/
│
└── summary/
    ├── batch_scaling/
    │   ├── plots/
    │   ├── experiment-config.md
    │   ├── model_performance.csv
    │   └── system_behavior.csv
    │
    ├── model_scaling/
    └── thread_scaling/
```

---

## Quy trình thực nghiệm

### 1. Chạy benchmark

#### Batch Size Scaling

```bash
bash scripts/batch_size/benchmark_model_performance.sh
bash scripts/batch_size/benchmark_system_behavior.sh
```

#### Thread Scaling

```bash
bash scripts/threads/benchmark_model_performance.sh
bash scripts/threads/benchmark_system_behavior.sh
```

#### So sánh model

```bash
bash scripts/model/benchmark_models.sh
```

---

### 2. Thu thập dữ liệu

Mỗi thí nghiệm sẽ sinh ra:

* Log thô (không đưa lên Git)
* Các chỉ số hệ thống (CPU, RAM, IPC, v.v.)
  
---

### 3. Trực quan hóa

```bash
python src/utils/plot_batch_size/plot_model_performance.py
python src/utils/plot_batch_size/plot_system_behavior.py

python src/utils/plot_models/plot_models.py

python src/utils/plot_threads/plot_model_performance.py
python src/utils/plot_threads/plot_system_behavior.py
```

Các biểu đồ được lưu tại:

```
src/summary/<experiment>/plots/
```

---

### 4. Tổng hợp kết quả

Tất cả kết quả cuối cùng được tổ chức trong:

```
src/summary/
```

Mỗi thư mục thí nghiệm bao gồm:

* `experiment-config.md` → cấu hình thí nghiệm (threads, batch size, model)
* `model_performance.csv` → latency, throughput
* `system_behavior.csv` → CPU, RAM, IPC, cache
* `plots/` → biểu đồ trực quan

---

## Các chỉ số đo lường

### Hiệu năng mô hình

* **Latency (ms)** = Tổng thời gian / Batch size
* **Throughput (ảnh/giây)** = Batch size / Tổng thời gian

### Hành vi hệ thống

* Mức sử dụng CPU (%)
* Bộ nhớ (KB)
* IPC (Instructions per Cycle)
* Tỷ lệ cache miss
* Hiệu quả song song theo thread

---

## Insight chính (tóm tắt)

* Throughput tăng theo số thread nhưng **không tuyến tính**
* IPC giảm khi tăng số thread → cho thấy **tranh chấp tài nguyên**
* CPU tiến gần trạng thái bão hòa khi số thread cao
* Tỷ lệ cache miss thấp → **không phải bottleneck về bộ nhớ**
* Hiệu năng bị giới hạn bởi **khả năng mở rộng song song**, phù hợp với định luật Amdahl

---

## Quy định repository

Để giữ repo gọn gàng và có thể tái lập:

### Bao gồm

* Source code
* Script benchmark
* File cấu hình
* Kết quả đã tổng hợp
* Biểu đồ cuối cùng

### Không bao gồm

* Model lớn (`.tflite`, `.pt`, `.onnx`)
* Log thô
* Dữ liệu trung gian

Nếu cần, model sẽ được cung cấp qua link ngoài (Google Drive, Hugging Face, GitHub Releases).

---

## Thiết lập môi trường

### Raspberry Pi (Inference & Benchmark)

* Python 3.11
* tflite-runtime
* numpy

Cài đặt:

```bash
pip install -r requirements/pi.txt
```

---
## Hướng phát triển

* Tự động hóa pipeline benchmark
* So sánh đa thiết bị (CPU, GPU, Edge TPU)
* Profiling ở mức kernel/operator
* Tích hợp công cụ tracking experiment (MLflow / Weights & Biases)
* Tối ưu ở mức hệ thống và compiler

---

## Liên hệ

Dự án này là một phần trong hành trình nghiên cứu về:

* AI systems
* Edge computing
* Tối ưu hiệu năng
* Machine learning gắn với phần cứng

Bạn có thể fork, thử nghiệm hoặc mở rộng dự án.
