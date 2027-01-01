window.EXPLORE_CHAPTERS = {
  "01": {
    "vi": "Cảm biến & Định vị (SLAM / KF)",
    "en": "Perception & SLAM / Kalman"
  },
  "02": {
    "vi": "Động học & Lập kế hoạch",
    "en": "Kinematics & Planning"
  },
  "03": {
    "vi": "Điều khiển & Học tăng cường (RL)",
    "en": "Control & RL"
  }
};

window.EXPLORE_NODES = {
  "overview": {
    "id": "overview",
    "level": 1,
    "parent": null,
    "scene": "overview",
    "children": [
      "perception-slam",
      "kinematics-planning",
      "control-rl"
    ],
    "rel": [],
    "chapters": [
      "01",
      "02",
      "03"
    ],
    "title": {
      "vi": "Bản đồ Hệ thống Robot tự hành",
      "en": "Autonomous Robotics Stack Map"
    },
    "lead": {
      "vi": "Chu trình khép kín Cảm nhận (Perception/SLAM) → Lập kế hoạch (Kinematics/A*) → Điều khiển (PID/MPC/RL).",
      "en": "Closed-loop stack: Perception/SLAM → Kinematics & Planning → Control & RL."
    },
    "what": {
      "vi": "Robot hiện đại kết hợp cơ khí, điện tử, toán ma trận quay SE(3), ước lượng xác suất và trí tuệ nhân tạo.",
      "en": "Modern robotics unites mechanics, sensors, SE(3) transforms, probabilistic estimation, and AI."
    },
    "how": {
      "vi": "Chu trình phản hồi thời gian thực: $$\\mathbf{x}_{k+1} = f(\\mathbf{x}_k, \\mathbf{u}_k) + \\mathbf{w}_k,\\quad \\mathbf{z}_k = h(\\mathbf{x}_k) + \\mathbf{v}_k$$",
      "en": "Real-time state-space loop: $$\\mathbf{x}_{k+1} = f(\\mathbf{x}_k, \\mathbf{u}_k) + \\mathbf{w}_k,\\quad \\mathbf{z}_k = h(\\mathbf{x}_k) + \\mathbf{v}_k$$"
    },
    "why": {
      "vi": "Nền tảng cho xe tự hành, drone, cánh tay công nghiệp và robot hình người.",
      "en": "Powers autonomous vehicles, drones, industrial arms, and humanoids."
    },
    "specs": [
      [
        {
          "vi": "Ước lượng",
          "en": "Estimation"
        },
        "Kalman Filter, EKF, Particle Filter, SLAM"
      ],
      [
        {
          "vi": "Động học",
          "en": "Kinematics"
        },
        "Homogeneous $SE(3)$, Jacobian $J(q)$"
      ],
      [
        {
          "vi": "Điều khiển",
          "en": "Control"
        },
        "PID, LQR, MPC, PPO/RL"
      ]
    ],
    "fact": {
      "vi": "Mọi robot tự hành đều lặp lại vòng lặp Sense → Plan → Act ở tần số hàng chục đến hàng trăm Hz.",
      "en": "Autonomous robots execute Sense → Plan → Act continuously at 10–500 Hz."
    }
  },
  "perception-slam": {
    "id": "perception-slam",
    "level": 2,
    "parent": "overview",
    "scene": "perception-slam",
    "children": [],
    "rel": [
      "kinematics-planning",
      "control-rl"
    ],
    "chapters": [
      "01"
    ],
    "title": {
      "vi": "Cảm biến, Lọc Kalman & SLAM",
      "en": "Sensors, Kalman Filter & SLAM"
    },
    "lead": {
      "vi": "Bộ lọc Kalman là trường hợp tuyến tính–Gauss tối ưu của cập nhật Bayes.",
      "en": "The Kalman filter is the exact optimal linear-Gaussian Bayes estimator."
    },
    "what": {
      "vi": "Liên tục dự đoán trạng thái từ mô hình chuyển động rồi hiệu chỉnh lại bằng phép đo LiDAR/Camera/IMU.",
      "en": "Predicts state from motion dynamics and corrects with sensor observations."
    },
    "how": {
      "vi": "Cập nhật trạng thái Kalman: $$\\hat{x}_{k|k} = \\hat{x}_{k|k-1} + K_k (z_k - H\\hat{x}_{k|k-1})$$",
      "en": "Kalman update step: $$\\hat{x}_{k|k} = \\hat{x}_{k|k-1} + K_k (z_k - H\\hat{x}_{k|k-1})$$"
    },
    "why": {
      "vi": "Khắc phục nhiễu cảm biến và trôi dạt (drift) khi định vị thời gian thực.",
      "en": "Eliminates sensor noise and odometry drift during real-time navigation."
    },
    "specs": [
      [
        {
          "vi": "Phi tuyến",
          "en": "Nonlinear"
        },
        "EKF (Jacobian), UKF, Factor Graph"
      ],
      [
        {
          "vi": "Đầu ra SLAM",
          "en": "SLAM output"
        },
        "Quỹ đạo 6-DOF + bản đồ điểm/lưới"
      ]
    ],
    "fact": {
      "vi": "Phát hiện quay lại chỗ cũ (loop closure) giúp triệt tiêu sai số tích lũy của cả bản đồ.",
      "en": "Loop closure snaps drifted pose graphs back into global consistency."
    }
  },
  "kinematics-planning": {
    "id": "kinematics-planning",
    "level": 2,
    "parent": "overview",
    "scene": "kinematics-planning",
    "children": [],
    "rel": [
      "perception-slam",
      "control-rl"
    ],
    "chapters": [
      "02"
    ],
    "title": {
      "vi": "Động học SE(3) & Tìm đường",
      "en": "Kinematics SE(3) & Planning"
    },
    "lead": {
      "vi": "Ma trận đồng nhất $4\\times 4$ ghép nối mượt mà mọi khớp quay và tịnh tiến của robot.",
      "en": "$4\\times 4$ homogeneous transforms chain every joint rotation and translation effortlessly."
    },
    "what": {
      "vi": "Động học thuận tính vị trí đầu gắp từ góc khớp; ngược lại, IK và A*/RRT* tìm quỹ đạo khả thi không va chạm.",
      "en": "Forward kinematics maps joint angles to pose; IK and A*/RRT* plan collision-free paths."
    },
    "how": {
      "vi": "Ma trận biến đổi cứng $SE(3)$: $$T = \\begin{bmatrix} R & p \\\\ 0 & 1 \\end{bmatrix},\\quad \\dot{x} = J(q)\\dot{q}$$",
      "en": "Rigid transform in $SE(3)$: $$T = \\begin{bmatrix} R & p \\\\ 0 & 1 \\end{bmatrix},\\quad \\dot{x} = J(q)\\dot{q}$$"
    },
    "why": {
      "vi": "Điều phối chính xác cánh tay công nghiệp và tránh chướng ngại vật động.",
      "en": "Moves manipulators accurately and navigates dynamic cluttered spaces."
    },
    "specs": [
      [
        {
          "vi": "Lưới thấp chiều",
          "en": "Low-dim"
        },
        "A*, Dijkstra, Hybrid A*"
      ],
      [
        {
          "vi": "Cao chiều (arm)",
          "en": "High-dim"
        },
        "RRT, RRT*, PRM"
      ]
    ],
    "fact": {
      "vi": "Điểm kỳ dị Jacobian ($\\det J = 0$) là tư thế cánh tay bị khóa mất bậc tự do.",
      "en": "Jacobian singularities ($\\det J = 0$) lock out end-effector motion directions."
    }
  },
  "control-rl": {
    "id": "control-rl",
    "level": 2,
    "parent": "overview",
    "scene": "control-rl",
    "children": [],
    "rel": [
      "perception-slam",
      "kinematics-planning"
    ],
    "chapters": [
      "03"
    ],
    "title": {
      "vi": "Điều khiển PID/MPC & RL",
      "en": "PID/MPC Control & RL"
    },
    "lead": {
      "vi": "PID ổn định hầu hết cơ cấu; MPC xử lý ràng buộc; RL mở khóa dáng đi phức tạp cho robot chân.",
      "en": "PID handles standard loops; MPC respects constraints; RL unlocks agile legged locomotion."
    },
    "what": {
      "vi": "Chuyển quỹ đạo mong muốn thành tín hiệu mô-men/PWM ổn định bất chấp nhiễu gió, ma sát và tải trọng thay đổi.",
      "en": "Tracks planned trajectories with torque/PWM commands despite disturbances."
    },
    "how": {
      "vi": "Luật điều khiển PID phản hồi sai số $e(t) = r(t) - y(t)$: $$u(t) = K_p e + K_i \\int e\\, dt + K_d \\dot{e}$$",
      "en": "PID control law on tracking error $e(t)$: $$u(t) = K_p e + K_i \\int e\\, dt + K_d \\dot{e}$$"
    },
    "why": {
      "vi": "Quyết định trực tiếp độ mượt, tốc độ đáp ứng và an toàn của robot thực tế.",
      "en": "Directly governs stability, smoothness, and real-world safety."
    },
    "specs": [
      [
        {
          "vi": "PID",
          "en": "PID"
        },
        "Đơn giản, tần số cao (1 kHz)"
      ],
      [
        {
          "vi": "RL / Sim2Real",
          "en": "RL"
        },
        "Huấn luyện song song Isaac/MuJoCo"
      ]
    ],
    "fact": {
      "vi": "Domain randomization (ngẫu nhiên hóa ma sát/khối lượng trong mô phỏng) giúp chuyển RL sang robot thật mượt hơn.",
      "en": "Domain randomization in simulation bridges the Sim2Real transfer gap."
    }
  }
};
