# Exercise 01 · Đánh giá workload NYC Yellow Taxi tháng 01/2025

**Kết quả chính.** Với một người truy vấn tuần tự trên máy thử nghiệm, cả sáu lần đếm theo ngày và cả sáu lần tổng hợp tháng đều dưới một giây. Nhóm đề xuất tiếp tục xử lý lịch sử trên một máy. Ưu tiên trước khi mở rộng là xác minh ngoại lệ quãng đường và tiền cước.

## 1. Yêu cầu đề bài

Theo slide 53 [1], ước lượng 5V, mô tả cách truy cập, tính thay đổi và SLA, sau đó quyết định có cần phân tán. Tiêu chí quyết định là khả năng xử lý tải mục tiêu với chi phí và độ sẵn sàng chấp nhận được (slide 4–6, 30–32).

## 2. Bài toán và nguồn dữ liệu

Dùng [tệp Yellow Taxi tháng 01/2025](https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2025-01.parquet) từ NYC TLC [2] để tìm thời điểm, địa bàn tập trung chuyến và quy mô tiền ghi nhận. Một dòng đại diện một bản ghi chuyến. Lượt đón phản ánh nhu cầu đã được phục vụ, không đo khách chờ hoặc bị từ chối.

## 3. Phương pháp khảo sát

[Quy trình chạy](../../exercise_01/README.md) dùng PySpark local[2], America/New_York. Hai timestamp_ntz lưu giờ địa phương, không chuyển từ UTC. Kiểm tra chất lượng trên toàn tệp, gộp phép đếm và thống kê trong một aggregation. Đếm trùng riêng bằng tổng dòng trừ số tổ hợp phân biệt trên cả 20 cột. Chỉ đưa vào thống kê nhu cầu các pickup từ 00h ngày 01/01 đến trước 00h ngày 01/02. Từ số đếm mỗi giờ cụ thể, cộng theo ngày và giờ trong ngày. [Kết quả gốc](output.txt) gồm schema, năm dòng mẫu và số liệu chưa làm tròn. Dấu phẩy trong bài biểu thị phần thập phân.

## 4. Kết quả thống kê

|Chỉ tiêu|Kết quả|
|---|---|
|Toàn tệp|3.475.226 dòng × 20 cột|
|Pickup nhỏ nhất → lớn nhất|2024-12-31 20:47:55 → 2025-02-01 00:00:44|
|Dropoff nhỏ nhất → lớn nhất|2024-12-18 07:52:40 → 2025-02-01 23:44:11|
|Quãng đường trung bình toàn tệp|5,8551 mile|
|Pickup trong tháng, dropoff sau pickup, quãng đường dương|3.382.952 dòng, trung bình 6,0138 mile và 15,1292 phút|

Thời lượng bằng chênh lệch giây chia 60. Bộ lọc trên chỉ đảm bảo điều kiện logic tối thiểu. Giá trị lớn nhất 276.423,57 mile cho thấy trung bình vẫn dễ bị kéo lên. Cần xác minh đơn vị và so với trung vị trước khi dùng để lập tuyến.

|Hạng|Mã đón|Lượt|Mã trả|Lượt|
|---:|---:|---:|---:|---:|
|1|161|169.977|236|161.376|
|2|237|163.703|237|149.970|
|3|236|155.647|161|131.258|
|4|132|146.135|230|108.177|
|5|230|125.829|170|100.060|
|6|186|119.130|142|98.981|
|7|162|117.930|239|97.559|
|8|142|110.584|162|93.798|
|9|239|96.614|141|92.673|
|10|163|95.905|68|89.232|

![Lượt đón theo mã vùng](figures/zones.svg)

Hai bảng xếp hạng độc lập cùng chọn theo tháng đón. Vùng 161 có nhiều hơn 38.719 lượt đón so với trả. Cần tách theo giờ trước khi điều xe.

|Khoản tiền tháng 1 (USD)|Số dòng|Trung bình|Tổng|
|---|---:|---:|---:|
|Cước, mọi dấu|3.475.204|17,08|59.362.716,98|
|Cước ≥ 0|3.331.086|18,32|61.038.943,39|
|Tổng tiền, mọi dấu|3.475.204|25,61|89.004.415,50|
|Tổng tiền ≥ 0|3.412.167|26,57|90.661.905,07|

Quy đổi từng khoản sang Decimal(18,2), lọc riêng theo dấu của từng cột. Bỏ tổng tiền âm làm tổng tăng 1.657.489,57 USD. Tổng tiền từ −901 đến 863.380,37 USD, cước từ −900 đến 863.372,12 USD. Cần đối soát cả cực trị dương lẫn giao dịch âm. Tổng tiền đã gồm nhiều khoản, không cộng thêm cước và không suy ra doanh thu thuần.

## 5. Volume

59.158.238 byte tương đương 59,158238 MB (chia 10⁶) hay 56,4177 MiB (chia 2²⁰). Với m tháng cùng quy mô và mức nén, N(m) = 3.475.226 × m, S(m) = 59,158238 × m MB.

|Tháng|Dòng ước tính|MB|
|---:|---:|---:|
|6|20.851.356|354,95|
|12|41.702.712|709,90|
|24|83.405.424|1.419,80|
|60|208.513.560|3.549,49|

![Ngoại suy dung lượng](figures/volume.svg)

Một bản sao lưu đầy đủ nâng phần nguồn 5 năm lên khoảng 7,10 GB thập phân. Cần cộng bảng sạch, đầu ra, metadata ngoài tệp và phiên bản cũ. Kích thước Parquet nén không dự báo trực tiếp RAM khi giải mã, tạo bảng băm hoặc shuffle. Chưa đo đỉnh bộ nhớ hay biến động mùa vụ.

## 6. Velocity

3.475.204 / 31 = 112.103,35 lượt/ngày. Chia tiếp cho 24 được 4.670,97 lượt/giờ và cho 3.600 được 1,2975 lượt/giây. Ngày 05/01 thấp nhất (79.624), ngày 16/01 cao nhất (138.711).

![Theo ngày](figures/days.svg)

Cộng 31 ngày, khung 04–05h thấp nhất (20.033), 18–19h cao nhất (267.951). Riêng 18–19h ngày 16/01 đạt 13.288 / 3.600 = 3,6911 lượt/giây, khoảng 2,84 lần trung bình tháng.

![Theo giờ](figures/hours.svg)

Đây là trung bình theo thời điểm đón. TLC công bố theo tháng, thường trễ khoảng hai tháng để nhận đủ dữ liệu [2]. Tốc độ nạp phụ thuộc lượng byte và thời gian tải thực tế. Tốc độ xử lý phụ thuộc phép toán và tài nguyên. Không có nhật ký ingestion hay luồng trực tiếp để suy ra đỉnh từng giây. Nạp theo lô phù hợp với nguồn này.

## 7. Variety

Tệp có cấu trúc bảng. Phân loại theo schema quan sát và ý nghĩa nghiệp vụ [3].

|Kiểu Spark|Cột và ý nghĩa|
|---|---|
|timestamp_ntz|tpep_pickup_datetime, tpep_dropoff_datetime ghi giờ đón và trả|
|int|VendorID mã nhà cung cấp, PULocationID và DOLocationID mã vùng đón và trả|
|bigint|passenger_count số khách, RatecodeID mã biểu giá, payment_type mã thanh toán|
|string|store_and_fwd_flag cho biết bản ghi có được lưu rồi chuyển sau|
|double|trip_distance tính bằng mile|
|double, USD|fare_amount cước, extra phụ phí, mta_tax thuế, tip_amount tiền tip ghi nhận, tolls_amount phí cầu đường|
|double, USD|improvement_surcharge phụ phí cải thiện dịch vụ, total_amount tổng tiền, congestion_surcharge phụ phí ùn tắc, Airport_fee phí sân bay, cbd_congestion_fee phí vùng trung tâm|

Mã số là biến phân loại. Parquet lưu theo cột [4], thuận lợi khi đếm theo giờ chỉ cần đọc thời gian. Kiểm tra schema từng tháng trước khi hợp nhất vì TLC bổ sung cbd_congestion_fee từ 2025 [2]. Giữ null cho cột chưa tồn tại. Có thể nối Taxi Zone hai lần theo mã vùng, nối thời tiết và giao thông theo vùng–giờ sau khi chuẩn hóa thời gian và kiểm tra khóa duy nhất. Ba nguồn bổ sung chưa được dùng.

## 8. Veracity

Mẫu số của mỗi tỷ lệ là 3.475.226. Các nhóm có thể giao nhau.

|Điều kiện|Dòng|%|
|---|---:|---:|
|Null ở từng cột passenger_count, RatecodeID, store_and_fwd_flag, congestion_surcharge, Airport_fee|540.149 mỗi cột|15,54285|
|Null ở từng cột còn lại|0|0|
|Trùng dư toàn dòng|0|0|
|Pickup ngoài tháng|22|0,00063|
|Trả trước đón|124|0,00357|
|Trả cùng lúc đón|1.927|0,05545|
|Quãng đường bằng 0|90.893|2,61546|
|Quãng đường âm|0|0|
|Trên 100 mile|162|0,00466|
|Số khách bằng 0|24.656|0,70948|
|Số khách âm|0|0|
|Cước âm|144.118|4,14701|
|Tổng tiền âm|63.037|1,81390|

![Thiếu theo cột](figures/missing.svg)
![Nhóm kiểm tra theo mã trong output](figures/issues.svg)

Trả trước đón vi phạm thứ tự thời gian, cần cách ly khỏi phân tích thời lượng. Ngoài tháng vi phạm phạm vi báo cáo nhưng có thể là chuyến thật. Các giá trị 0, trên 100 mile (ngưỡng sàng lọc đề xuất) hoặc tiền âm cần kiểm tra thiết bị, hủy chuyến và điều chỉnh thanh toán. Chưa đủ căn cứ gán nguyên nhân. Không chia cho thời lượng bằng 0.

Số null bằng nhau chưa chứng minh thiếu trên cùng dòng. Điền 0 sẽ làm sai số khách trung bình và tỷ lệ miễn phí. Giữ nguồn bất biến, lưu cờ lỗi trên bản dẫn xuất, theo dõi tỷ lệ theo tháng và VendorID, kiểm tra biến động với tháng trước, đối soát trước khi sửa và ghi lại phiên bản quy tắc. Không trùng toàn dòng vẫn có thể có cùng chuyến được điều chỉnh.

## 9. Value

|Ứng dụng|Đầu vào và phương pháp|Đầu ra và quyết định|
|---|---|---|
|Dự báo|Chuỗi đón theo vùng, thứ và giờ, kiểm định theo thời gian khi có thêm tháng|Dự báo lượt để lập ca|
|Điểm nóng|Xếp hạng mã đón theo giờ|Danh sách vùng để chọn điểm chờ|
|Điều phối|So sánh lượt đón và trả từng vùng–giờ|Chênh lệch luồng để thử điều xe rỗng|
|Tài chính|Tách cước và tổng tiền theo dấu, payment_type|Bảng đối soát để rà soát khoản điều chỉnh|
|Ngoại lệ|So quãng đường, thời lượng và tiền với phân vị từng tuyến|Danh sách ưu tiên kiểm tra thiết bị và giao dịch|
|Quản lý đô thị|So thời lượng trung vị cùng cặp vùng giữa các giờ|Chọn hành lang cần khảo sát ùn tắc|

Các quyết định này cần kiểm chứng thêm, nhất là khi thiếu dữ liệu cung xe và tiền tip tiền mặt [3].

## 10. Access Patterns

Kịch bản giả định của nhóm phân tích nhỏ. Số người đồng thời theo từng tác vụ chưa được thử tải.

|Truy vấn|Cách đọc và xử lý|Tần suất|Người đồng thời|
|---|---|---|---:|
|Ngày|Filter khoảng pickup, count|20 lần/ngày|1–3|
|Tháng|Filter tháng, aggregation số chuyến và tổng tiền|5 lần/ngày|1–2|
|Năm|Đọc 12 tháng, group theo tháng|2 lần/tháng|1|
|Khu vực|Filter tháng, group vùng, join Taxi Zone nếu cần tên|10 lần/ngày|1–3|
|Cao điểm|Group theo ngày và giờ, sắp giảm|Hằng ngày|1–2|
|Lịch sử|Full scan, tổng hợp hoặc kiểm tra trùng toàn dòng|Hằng quý|1|

Giữ nguyên tệp hiện tại. Khi tích lũy nhiều tháng, phân vùng bảng phân tích theo năm/tháng pickup để loại phân vùng ngoài khoảng. Lọc ngày trong tháng, chỉ chia ngày nếu đo được lợi ích. Chia tiếp theo từng vùng dễ sinh nhiều tệp nhỏ. Có thể lưu bảng tổng hợp vùng–giờ cho truy vấn lặp.

## 11. Mutability

Lịch sử chủ yếu append-only. Mỗi lần công bố, lưu tệp nguồn theo tháng công bố và phiên bản, ghi checksum, thời điểm nhận, schema và số dòng. Bỏ qua lần nạp lại cùng phiên bản. Kiểm tra chất lượng trước khi công bố bảng mới. Với chuyến đến muộn, xây lại phân vùng tháng pickup bị ảnh hưởng và các tổng liên quan. Khi TLC thay tệp, đối chiếu hai phiên bản và thay phần đóng góp của bản cũ. Không dùng riêng timestamp làm khóa update. Chỉ xóa bản nạp nhầm khỏi bảng phục vụ sau xác minh hoặc xóa theo chính sách lưu giữ. Giữ nhật ký và khả năng quay lại phiên bản trước.

## 12. SLA

Đề xuất của nhóm cho hệ thống lịch sử, độc lập với cam kết của TLC. Đo từ lúc gọi action đến khi nhận kết quả trong phiên sẵn sàng.

|Phạm vi|Mục tiêu|Căn cứ|
|---|---|---|
|Đếm một ngày|< 5 giây|Tra cứu tương tác|
|Tổng hợp tháng|< 15 giây|Chấp nhận chờ khi đối soát|
|Báo cáo năm|< 60 giây|Báo cáo định kỳ ít truy cập|
|Tệp mới|≤ 24 giờ từ khi công bố đến khi tích hợp|Cho phép kiểm tra và chạy lại trong chu kỳ ngày|

## 13. Benchmark

Apple M5, 10 CPU logic, RAM 24 GiB, macOS 26.5.1 arm64, Python 3.12.16, Java 17.0.21.1, PySpark 4.0.1, hai luồng local. [CSV từng lần](benchmark_results.csv) ghi giây. Mỗi truy vấn gọi collect sáu lần liên tiếp trong cùng phiên, không cache DataFrame chủ động. Đo bằng perf_counter, loại thời gian tạo phiên, đọc schema ban đầu và dựng DataFrame. Lần đầu của mỗi truy vấn có thể hưởng lợi từ JVM và bộ đệm hệ điều hành đã nóng. Count có thể tận dụng metadata nên không đại diện cho đọc đủ 20 cột.

|Truy vấn|Đầu|Min 2–6|Median 2–6|Max 2–6|SLA trong mẫu|
|---|---:|---:|---:|---:|---|
|Đếm toàn tệp|0,427081|0,047964|0,051130|0,056726|Không đặt|
|Đếm ngày 16/01|0,441803|0,058535|0,059685|0,072535|PASS 6/6|
|Đếm theo vùng đón|0,213843|0,076119|0,079946|0,096696|Không đặt|
|Đếm theo giờ|0,151977|0,093571|0,095313|0,110351|Không đặt|
|Đếm và cộng total_amount theo tháng|0,964418|0,575856|0,577878|0,649102|PASS 6/6|

![SLA và độ trễ](figures/sla.svg)

Phép cộng tiền Decimal cùng nhóm tháng có trung vị cao nhất. Chênh lệch với đếm ngày còn phụ thuộc số cột đọc và kế hoạch thực thi. Sáu lần đo chưa đủ để cam kết độ trễ khi nhiều người dùng. Báo cáo năm và nạp trong 24 giờ đều **NOT RUN**.

## 14. Một máy hay hệ thống phân tán?

|Yếu tố|Một máy|Cụm Spark|
|---|---|---|
|Dung lượng và tài nguyên|59,16 MB nguồn, RAM máy 24 GiB, đã chạy được khảo sát|Chia dữ liệu khi giải mã, join hoặc shuffle vượt khả năng một máy|
|Tốc độ và SLA|Lô tháng, 1,30 lượt/s theo giờ sự kiện, truy vấn ngày và tháng dưới 1 giây|Có thể tăng thông lượng lô lớn, phải trả chi phí lập lịch và truyền mạng|
|Đồng thời và mở rộng|Tăng CPU, RAM hoặc dùng bảng tổng hợp, giới hạn bởi máy|Thêm worker, chia tài nguyên cho nhiều tác vụ, có thể nghẽn tại kho chung|
|Sẵn sàng|Hỏng máy làm gián đoạn, cần phục hồi từ bản sao|Có thể chạy lại tác vụ mất worker, vẫn cần dự phòng driver và kho lưu trữ|
|Vận hành|Dễ tái hiện, tận dụng máy sẵn có|Thêm chi phí máy, mạng, giám sát và điều phối|

PySpark local[2] chỉ song song trên một máy. Chưa có phép đo cluster. Thử phân tán khi đã tối ưu phân vùng và tổng hợp mà tải đồng thời thực vẫn vượt SLA, khi chi phí nâng một máy quá cao, khi cần co giãn mạnh hoặc cần tiếp tục phục vụ dù mất một máy.

## 15. Kết luận, giới hạn và hướng phát triển

Một máy đủ cho phạm vi tháng 01/2025 đã thử. Ngay cả ngoại suy 5 năm cũng chỉ mô tả dung lượng nén. Bước tiếp theo là đo đủ 12 tháng, thu thập RAM đỉnh và dung lượng ghi tạm, thử 1–3 người đồng thời, đo thời gian nạp từ lúc công bố và xác minh ngoại lệ với nhà cung cấp trước khi dự báo.

## 16. Tài liệu tham khảo

1. BigData_Lecture01.pdf, Week 01, Chapter 1, slide 4–13, 30–32 và 53, tài liệu môn học.
2. NYC TLC, [Trip Record Data](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page).
3. NYC TLC, [Yellow Taxi Trip Records Data Dictionary](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf).
4. Apache Spark 4.0.1, [Parquet Files](https://spark.apache.org/docs/4.0.1/sql-data-sources-parquet.html).
