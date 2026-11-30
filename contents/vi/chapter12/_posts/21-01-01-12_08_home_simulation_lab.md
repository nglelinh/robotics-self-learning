---
layout: post
title: "Phòng lab mô phỏng tại nhà"
chapter: "12"
order: 8
owner: "Nguyen Le Linh"
lang: vi
categories:
  - chapter12
lesson_type: optional
draft: false
---

Thời lượng: **40–60 phút** để đọc và chọn một lối đi phù hợp với máy bạn đang có. Bài này không yêu cầu mua máy hay thuê GPU trong tuần học chính.

Đây là hướng dẫn generic cho người học sau khi đã đi hết lộ trình khóa: khi nào cần Isaac Sim, khi nào chỉ cần Isaac Lab hoặc MuJoCo, và bước phần cứng đầu tiên nếu muốn làm robot hình người. Bài **không** thay kit Capstone, không bắt buộc cho checklist chương 12, và không phải danh sách mua sắm phải theo từng món.

## Mục tiêu

Sau bài này bạn phân biệt được bốn lối đi (máy không có GPU NVIDIA / Mac, thuê GPU trên mây, tầng vào với card 16 GB, tầng đủ theo mức “Good” của Isaac Sim), nêu đúng yêu cầu chính thức của Isaac Sim, và viết được một thí nghiệm đầu tiên vừa tầm máy mình. Bạn cũng biết vì sao không nên bắt đầu bằng cả một robot hình người.

## Kiến thức cần trước

Đã đọc bài 12-05 và chọn hướng tháng tới. Nếu quan tâm sim-to-real, xem lại bài 10-05. Không cần đã cài Isaac Sim.

## Bốn lối đi, ngắn gọn

Isaac Sim và Isaac Lab **không** cùng một sàn phần cứng.

- **Isaac Sim** (kèm dựng cảnh, render RTX, Asset Search): theo [yêu cầu chính thức](https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html) (docs “latest” tại 30/11/2026), mức tối thiểu trên máy x86_64 là Ubuntu 22.04 hoặc 24.04, hoặc Windows 11; RAM 32 GB; SSD khoảng 50 GB; GPU GeForce **RTX 4080**, **16 GB** VRAM. Mức “Good” là RTX 5080 (vẫn 16 GB VRAM trên bảng, nhưng cùng hạng GPU được nêu). GPU **không có RT Core** (A100, H100) **không được hỗ trợ**. Ubuntu 22.04 đang bị đánh dấu sẽ bỏ trong một bản sau; Windows 10 không còn được hỗ trợ. Container Isaac Sim chỉ chạy trên Linux. Train Isaac Lab kèm Isaac Sim thường cần thêm RAM/VRAM.
- **Isaac Lab** (mặc định Newton/Warp, có thể không cài Isaac Sim): theo [hướng dẫn cài](https://docs.nvidia.com/isaaclab/isaac-lab/installation), môi trường train mặc định cần GPU NVIDIA **Turing trở lên** (compute capability 7.5+). Mô phỏng Newton **headless không đòi RTX**. Chỉ khi bạn cần render RTX hay workflow Isaac Sim thì mới áp dụng sàn RTX 4080 ở trên.

Chọn **một** lối, đừng dựng cả bốn cùng lúc.

### 1. Mac hoặc máy không có GPU NVIDIA

Bạn vẫn học được phần lớn ý tưởng mô phỏng.

- Xem và kiểm tra file OpenUSD (khối lượng, khớp, collision) bằng `usdview` hoặc thư viện `usd-core`; xem mesh trong Blender. Đây là cách đọc asset, không thay Isaac Sim chạy vật lý đầy đủ — hãy coi là bước xem trước.
- Chạy **sim-to-sim** trên MuJoCo, ví dụ kiểm tra chính sách của [Berkeley Humanoid Lite](https://lite.berkeley-humanoid.org/) theo tài liệu dự án (bài 10-05).
- Đọc asset [SimReady Central](https://huggingface.co/spaces/nvidia/simready-central) (siêu dữ liệu, báo cáo profile), rồi ghi chú license từng gói trước khi tải.

Khi cần một phiên Isaac Sim hoặc train nặng, chuyển sang lối mây ở mục 2, theo giờ, rồi tắt máy khi xong.

### 2. Thuê GPU trên mây

Hợp khi bạn chỉ cần vài buổi Isaac Sim hoặc train Isaac Lab, chưa muốn mua máy.

Một lựa chọn thực tế là card **L40S** (48 GB, có RT Core, khác A100/H100). Giá công khai trên [RunPod](https://www.runpod.io/pricing) khoảng **0,79 USD/giờ** (Community Cloud) và **1,09 USD/giờ** (Secure Cloud), chốt ngày 30/11/2026; các nền tảng khác như Brev thường nằm quanh **1,1–1,2 USD/giờ**. Giá thay đổi theo ngày và vùng: hãy đối chiếu trang giá ngay trước khi thuê, nhớ tắt máy khi xong, và kiểm tra điều khoản, khu vực dữ liệu cùng yêu cầu tài khoản.

Đừng chọn A100/H100 cho Isaac Sim. Trên mây vẫn giữ thói quen của khóa: không để tiến trình train chạy vô thời hạn không người trông.

### 3. Tầng vào — card 16 GB tại nhà

Sàn VRAM chính thức của Isaac Sim là 16 GB, nhưng GPU được nêu tên là **RTX 4080**. Một card 16 GB rẻ hơn (ví dụ RTX 5060 Ti 16 GB) **đạt số VRAM** nhưng **không** nằm trong cột “Minimum” của NVIDIA; hãy coi đó là máy thử Isaac Lab headless và cảnh nhẹ, không phải lời hứa mọi hướng dẫn Isaac Sim đều chạy được. RTX 5070 12 GB **không** đạt sàn 16 GB.

Khung giá niêm yết tham khảo trên GearVN, **khoảng, ngày 30/11/2026**, luôn phải xem lại trước khi mua:

| Hạng mục | Khung giá gần đúng (VND) | Ghi chú |
|----------|--------------------------|---------|
| RTX 5060 Ti 16 GB | 14–21 triệu | Đạt VRAM, dưới hạng GPU chính thức của Isaac Sim |
| RTX 4080 Super (nếu còn hàng) | 32–35 triệu | Gần với GPU được nêu ở mức tối thiểu; hàng thay đổi rất nhanh |
| RAM DDR5 32 GB | 3–8 triệu | Sàn RAM của Isaac Sim là 32 GB, không phải 16 GB |
| SSD 2 TB | 3–10 triệu | Mức “Good” ghi 500 GB; 2 TB thoải hơn cho dataset |
| Nguồn 850 W | 2,3–4 triệu | Chọn công suất theo card thực tế, không mua dư vô tội vạ |

Một máy bộ sẵn gắn RTX 5070 Ti từng được niêm yết khoảng 79 triệu, nhưng cấu hình kèm RAM 16 GB: muốn làm Isaac Sim thì vẫn phải nâng lên ít nhất 32 GB. Giá trên không gồm thuế, bảo hành khác nhau, hay máy cũ.

Hệ điều hành: Ubuntu 24.04 là lựa chọn bền hơn (22.04 sắp bị bỏ); Windows 11 cũng nằm trong bảng hỗ trợ. Mac không chạy Isaac Sim.

### 4. Tầng đủ — mức “Good”: RTX 5080

Nếu bạn dựng cảnh Isaac Sim thường xuyên, render RTX, hoặc train kèm cảm biến, hãy nhắm mức **Good**: RTX 5080, RAM 64 GB nếu có thể, SSD lớn. Card lẻ RTX 5080 trên GearVN khoảng **39–46 triệu** (30/11/2026, giá niêm yết, chỉ là khung). Cộng CPU, main, RAM 32–64 GB, SSD và nguồn; một máy hoàn chỉnh sẽ cao hơn nhiều. RTX 5090 (khoảng 104–130 triệu cho card) là mức dư với phần lớn bài học, không phải điểm xuất phát.

## Bước phần cứng: một actuator cycloid, chưa phải cả robot hình người

Nếu hướng của bạn là robot hình người mã mở (ví dụ Berkeley Humanoid Lite ở bài 06-03 và 10-05), **đừng** in và lắp cả máy 16 kg ngay. Bước đầu hợp lý là **một** actuator hộp số cycloid in 3D (cỡ 6512) trên bàn thử: nguồn, driver, encoder, đo góc, mô-men và độ rơ, có công tắc ngắt nguồn trong tầm tay.

BOM công khai của actuator 6512 (động cơ, driver, bạc, nhựa in) vào khoảng **190 USD** theo giá Mỹ trên tài liệu dự án; tại Việt Nam phải tính thêm vận chuyển và thay thế linh kiện tương đương. Làm theo [tài liệu phần cứng](https://berkeley-humanoid-lite.gitbook.io/docs) và bài kiểm 06-03. Nhớ: hộp in 3D sẽ mòn; phát hành v1.1.0 đã nói hướng V2 xét actuator mua sẵn.

## Thí nghiệm đầu tiên (chọn một)

1. **Không có GPU NVIDIA:** tải một gói SimReady, đọc license, mở USD bằng `usdview` hoặc Blender, ghi lại profile (khớp, khối lượng, collision) có trong gói.
2. **MuJoCo / sim-to-sim:** chạy kiểm tra chính sách Berkeley Humanoid Lite trên máy hiện có, đối chiếu với bảng kiểm bài 10-05.
3. **GPU Turing+ (kể cả thuê giờ):** cài Isaac Lab (Newton headless), mở một env nhỏ (ví dụ Cartpole) hoặc env đi bộ; mục tiêu là đọc observation/action, không bắt buộc train tới hội tụ.
4. **Đủ sàn Isaac Sim:** tìm trên [SimReady Central](https://huggingface.co/spaces/nvidia/simready-central) một tay UR và gripper Robotiq, rồi làm theo bài [pick-and-place](https://huggingface.co/blog/nvidia/simready-assets-robot-pick-and-place) (ví dụ UR17G + Robotiq 2F-140 + lon nước) trong Isaac Sim. Kiểm tra khớp, chuyển động nhỏ và tiếp xúc trước khi chạy cả chu trình gắp.
5. **Bàn thử actuator:** in và lắp một hộp cycloid, quay có tải nhẹ, ghi độ rơ; chưa chuyển sang lắp chân hay thân.

Tạo props bằng NVIDIA AI Blueprint 3D Object Generation chỉ là việc phụ: file `.glb` **chưa** phải SimReady (xem trang tham khảo của khóa học).

## An toàn

Mạch động cơ và pin LiPo của actuator không phải đồ chơi. Giữ công tắc ngắt nguồn phần cứng trong tầm tay, đúng quy tắc chương 00 và 10. Máy in 3D cần thông thoáng. Trên mây, tắt máy ảo khi không dùng.

## Bài tập

1. Viết một câu: máy bạn đang có thuộc lối 1, 2, 3 hay 4, và thí nghiệm đầu tiên bạn sẽ làm là mục nào ở trên. Nếu chưa đủ phần cứng, câu trả lời hợp lệ là lối 1 hoặc 2.
2. Isaac Sim có chạy được trên A100 không? Vì sao? *Gợi ý:* không được hỗ trợ vì không có RT Core.
3. Một máy có RTX 5060 Ti 16 GB và RAM 16 GB thiếu những gì so với bảng tối thiểu của Isaac Sim?
4. Kể một lý do để làm một actuator trên bàn thử trước khi đóng cả robot hình người.

### Gợi ý đáp án

1. Câu phải nêu đúng lối và đúng một thí nghiệm; không viết “làm tất cả”. 2. Không; A100/H100 không có RT Core, tài liệu Isaac Sim ghi rõ không hỗ trợ. 3. Thiếu hạng GPU RTX 4080 được nêu tên, và thiếu RAM 32 GB. 4. Kiểm tra hộp số, độ rơ và mạch trước khi nhân lên hàng chục khớp; hộp in 3D còn mòn và yếu hơn bản kim loại.

## Đọc thêm

- [Yêu cầu Isaac Sim](https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html)
- [Cài Isaac Lab](https://docs.nvidia.com/isaaclab/isaac-lab/installation)
- [SimReady Central trên Hugging Face](https://huggingface.co/spaces/nvidia/simready-central) và [docs](https://docs.omniverse.nvidia.com/simready/latest/simready-central.html)
- [Pick-and-place với asset SimReady](https://huggingface.co/blog/nvidia/simready-assets-robot-pick-and-place)
- [Berkeley Humanoid Lite](https://lite.berkeley-humanoid.org/) — tài liệu phần cứng và sim2sim
- Trang tham khảo của khóa học (SimReady Central, blueprint tạo vật 3D)
