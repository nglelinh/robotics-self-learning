"""Lời dẫn tiếng Việt cho reel ros2_why_amr.py (public/videos/reels/ros2-why-amr_vi.mp4, 236 giây = 3:56).

Bản phát hành đầu tiên: video im lặng, chưa thu lời. Khi thu (ElevenLabs nếu còn credit, rồi Gemini TTS giọng Algenib
theo skill course-manim-voice), mỗi đoạn phải đọc xong trước mốc của đoạn sau; nếu dài hơn thì kéo dài cảnh trong
ros2_why_amr.py rồi render lại, không tăng tốc giọng.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên (chỉ phần được đọc).
Mỗi câu ứng với một thay đổi hình (ghi ở chú thích ngay dưới). Tên topic đọc là "scan", "cmd vel", "base link".
Ý tưởng học từ reel Facebook của NhatTran Tech (04/12/2026), hình và lời làm lại hoàn toàn.
"""

# (start_sec, scene_key, narration)
BEATS = [
    # --- 1. Mở đầu (0–20)
    (0.5, 'hook_ab', 'Một con robot nhỏ cần đi từ điểm A tới điểm B trong nhà kho.'),
    # 0–1 bản đồ kho, cờ A và B
    (5.5, 'hook_modules', 'Muốn vậy, phần mềm của nó phải làm năm việc: cảm nhận, lập bản đồ, định vị, lập kế hoạch và điều khiển.'),
    # 6, 7, 8, 9, 10: năm thẻ hiện lần lượt
    (12.5, 'hook_diy', 'Bạn hoàn toàn có thể tự viết cả năm việc này mà không cần ROS 2.'),
    # 12.5–13.7 dòng "tự viết" dưới từng thẻ
    (16.5, 'hook_q', 'Vậy ROS 2 giúp mình được gì? Mình cùng xem từng bước nhé.'),
    # 16.5 bản đồ tối đi, chữ "ROS 2 ?" và vòng sáng

    # --- 2. Một vòng pipeline (20–58)
    (20.5, 'lidar', 'Đầu tiên là cảm nhận. LiDAR quét một vòng, mỗi tia dừng lại ở vật cản gần nhất.'),
    # 20.5–24 tia quét quay một vòng (dò tia thật trên bản đồ), điểm chạm màu trắng
    (26.5, 'map', 'Gom các điểm chạm lại, robot tô dần một bản đồ ô lưới: ô trống, ô có vật, và ô chưa biết.'),
    # 26.5 ô lưới lan ra từ robot; 26–38 robot chạy dọc hành lang, bản đồ lớn dần
    (33.0, 'loc', 'Có bản đồ rồi, robot phải biết mình đang ở đâu. Đó là định vị.'),
    # 33–38 đám hạt đoán vị trí co lại, sigma giảm từ 1,1 m xuống 0,08 m
    (38.5, 'slam', 'Thật ra lập bản đồ và định vị thường chạy cùng lúc. Người ta gọi là SLAM.'),
    # 38.5 ngoặc vàng "SLAM" ôm hai thẻ Bản đồ + Định vị
    (43.5, 'plan', 'Tiếp theo, bộ lập kế hoạch tìm một đường ngắn vòng qua kệ hàng.'),
    # 43.5–46.5 bút sáng vẽ đường A* (đã nới vật cản) tới B
    (48.0, 'control', 'Cuối cùng, bộ điều khiển biến đường đi thành vận tốc tiến và vận tốc quay cho robot. Robot chạy tới B.'),
    # 48–57 robot bám đường, dòng /cmd_vel v, omega đổi theo; 57 chớp ở B

    # --- 3. Không có ROS 2 (58–95)
    (58.5, 'blocks', 'Giờ mình tách năm việc đó thành năm khối phần mềm riêng.'),
    # 58–60.5 năm thẻ trượt thành ngũ giác; "Cảm nhận" thành "LiDAR A"
    (62.5, 'wires', 'Không có khung chung, mỗi cặp khối phải tự thống nhất cách nói chuyện, mỗi chỗ một kiểu.'),
    # 62.5–67 mười dây lần lượt hiện, mỗi dây một giao thức (UART, TCP, JSON...)
    (68.0, 'count', 'Năm khối đã cần mười đường nối riêng.'),
    # 68 dòng "5 khối → 5·4/2 = 10 đường nối"
    (72.5, 'swap', 'Giờ đổi cảm biến LiDAR sang một loại khác.'),
    # 72.6 LiDAR A → LiDAR B, vòng cam
    (76.0, 'break', 'Mọi đường nối vào nó đều gãy, phải viết lại cả bốn.'),
    # 76 bốn dây của LiDAR đỏ và đứt
    (80.5, 'grow', 'Thêm camera, pin và tay gắp, số đường nối tăng lên hai mươi tám.'),
    # 80.5–85 ngũ giác thành bát giác, 18 dây mới, "8·7/2 = 28"
    (85.5, 'cost', 'Xây, ghép, rồi bảo trì. Phần lớn công sức đổ vào ống nối, chưa phải vào robot.'),
    # 85.5 dòng "Xây · Ghép · Bảo trì"
    (90.5, 'honest', 'Tất nhiên vẫn có các thư viện truyền tin khác, nhưng ghép chúng lại vẫn là việc của bạn.'),
    # 90.5 dòng chú thích nhỏ (MQTT, ZeroMQ...)

    # --- 4. Graph ROS 2 (95–157)
    (95.5, 'nodes', 'Với ROS 2, mỗi khối là một node, và các node nói chuyện qua những kênh có tên.'),
    # 95.5 các node lidar_driver, slam_toolbox, rviz2, planner, controller
    (100.5, 'topic', 'Kênh thứ nhất là topic. Node driver LiDAR đăng dữ liệu lên topic tên là scan, kiểu LaserScan.'),
    # 100.5 hộp /scan (sensor_msgs/LaserScan), xung cyan chạy vào mỗi 0,5 s
    (106.0, 'subs', 'Ai cần thì đăng ký nghe. SLAM nghe, RViz cũng nghe, còn người đăng không cần biết ai đang nghe.'),
    # 106 hai mũi tên tới slam_toolbox và rviz2, xung tách đôi, chớp khi tới
    (111.5, 'cmdvel', 'Tương tự, bộ lập kế hoạch gửi vận tốc lên topic cmd vel, bộ điều khiển nhận và quay bánh.'),
    # 111.5 hàng /cmd_vel (geometry_msgs/Twist), xung xanh chanh
    (117.0, 'service', 'Kênh thứ hai là service: hỏi một câu, nhận một câu trả lời.'),
    # 117 hàng nav_client → /map_server/load_map → map_server; hàng trên mờ đi
    (121.5, 'srv_call', 'Ví dụ, gọi map server nạp bản đồ. Yêu cầu đi sang, phản hồi quay về, thế là xong.'),
    # 122–123.2 xung yêu cầu; 123.6–124.8 xung phản hồi; 124.8 bản đồ nhỏ hiện cạnh nav_client
    (129.0, 'action', 'Kênh thứ ba là action, dành cho việc kéo dài, như đi tới một điểm đích.'),
    # 129 hàng /navigate_to_pose; 130.5 xung mục tiêu; 131.5 robot trong hành lang 12 m bắt đầu chạy
    (134.5, 'feedback', 'Nav2 nhận mục tiêu, rồi đều đặn gửi phản hồi: còn cách đích bao nhiêu mét.'),
    # 132.5–141.5 xung feedback mỗi giây, số mét còn lại giảm
    (141.5, 'cancel', 'Đang đi mà đổi ý thì gửi yêu cầu hủy. Robot dừng lại, và báo là đã hủy.'),
    # 141.5 xung đỏ "hủy"; 142.3–144 robot giảm tốc; 144.8 status ĐÃ HỦY
    (147.0, 'success', 'Gửi lại mục tiêu. Lần này robot đi tới nơi, và nhận kết quả: thành công.'),
    # 147 mục tiêu mới; 148–154 robot chạy tới cờ; 154.8 status THÀNH CÔNG

    # --- 5. Chuẩn hoá và TF (157–192)
    (157.5, 'swap_b', 'Vì topic scan có kiểu dữ liệu chuẩn, mình thay LiDAR A bằng LiDAR B.'),
    # 159–160.5 driver A → driver B, chấm LiDAR đổi màu
    (162.5, 'still_ok', 'Driver B vẫn đăng đúng kiểu LaserScan lên scan, nên SLAM chạy tiếp, không phải sửa dòng nào.'),
    # 160.5 xung chạy lại, điểm quét xanh khớp tường, "bản đồ khớp"
    (168.0, 'not_enough', 'Nhưng cùng kiểu dữ liệu thì chưa đủ.'),
    # 168 dòng header.frame_id và dòng TF yaw = 0°
    (170.5, 'wrong_tf', 'Nếu LiDAR B lắp quay ngược mà TF vẫn khai như cũ, các điểm quét lệch khỏi tường, bản đồ nhòe ngay.'),
    # 170.5–172 LiDAR trên robot quay 180°; điểm quét đỏ, đối xứng qua LiDAR, nhòe khi robot quay
    (177.5, 'fix_tf', 'Sửa bằng cách khai đúng phép biến đổi từ base link sang laser: quay một trăm tám mươi độ.'),
    # 177.5–179.5 yaw trong TF tăng 0° → 180°, đám điểm quay về khớp tường
    (183.5, 'rule', 'Nhớ nhé: khác thiết bị, giao diện tương thích, nhưng vẫn cần driver, hệ tọa độ và cấu hình đúng.'),
    # 183.8, 184.4, 185.0 ba thẻ điều kiện

    # --- 6. Hệ sinh thái (192–216)
    (192.5, 'slam_tb', 'Phần còn lại là hệ sinh thái có sẵn. SLAM Toolbox dựng bản đồ ngay khi robot quét.'),
    # 192.5–198 bản đồ ô lưới lan từ robot ở góc trên trái
    (198.0, 'nav2', 'Nav2 lập đường đi, rồi điều khiển robot bám theo.'),
    # 198–199.5 vẽ đường A*; 199.5 robot chạy
    (203.5, 'replan', 'Một thùng hàng bất ngờ chắn đường. Nav2 tìm ngay một đường vòng mới.'),
    # 203.5 thùng cam hiện, đường cũ đỏ rồi tắt; 203.8–205 đường mới; 205 robot đi đường vòng
    (209.0, 'rviz', 'RViz2 vẽ tất cả lên màn hình: tia quét, bản đồ, đường đi và vị trí robot.'),
    # 209 khung RViz2 + chú giải bốn lớp, nhãn "dữ liệu minh họa"

    # --- 7. Tóm lại (216–236)
    (216.5, 'summary', 'Tóm lại, ROS 2 cho mình ba thứ: hạ tầng dùng lại được, giao diện chuẩn, và một hệ sinh thái lớn.'),
    # 216.5, 218.1, 219.7 ba viên, bút sáng chạy quanh viền
    (223.0, 'focus', 'ROS 2 không viết hộ chức năng cho robot. Nó cho các khối nói cùng một ngôn ngữ, để mình tập trung vào việc chính.'),
    # 223, 224.8 hai dòng chốt
    (229.0, 'next', 'Bài tiếp theo: node và topic, service và action, rồi TF2. Sau đó là SLAM và Nav2 ở chương mười một.'),
    # 229.3–231.1 năm thẻ bài 09_02, 09_03, 09_05, 11_01, 11_02
]

# Nguồn kiểm tra (dùng làm chú thích video):
# - ROS 2 Jazzy: About Topics / Services / Actions — docs.ros.org/en/jazzy/Concepts/Basic/
# - sensor_msgs/msg/LaserScan — github.com/ros2/common_interfaces (nhánh jazzy)
# - nav2_msgs/action/NavigateToPose, nav2_msgs/srv/LoadMap — docs.nav2.org
# - SLAM Toolbox — github.com/SteveMacenski/slam_toolbox; TF2 và REP-105 (base_link, laser)
