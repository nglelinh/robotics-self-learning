window.EXPLORE_SCENES = {};
(function () {
  const K = window.ExploreKit;

  window.EXPLORE_SCENES["overview"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Robotics \u2014 Sense \u00b7 Plan \u00b7 Act Loop" : "Robot h\u1ecdc \u2014 V\u00f2ng l\u1eb7p Sense \u00b7 Plan \u00b7 Act", L === "en" ? "Click each block (\u2197) to zoom into SLAM, kinematics, and control" : "B\u1ea5m t\u1eebng kh\u1ed1i (\u2197) \u0111\u1ec3 ph\u00f3ng s\u00e2u v\u00e0o SLAM, \u0111\u1ed9ng h\u1ecdc v\u00e0 \u0111i\u1ec1u khi\u1ec3n");
    const c1 = K.card(svg, 42, 102, 274, 466, {
      accent: "#10b981",
      badge: L === "en" ? "BLOCK 1 \u00b7 SENSE" : "KH\u1ed0I 1 \u00b7 SENSE",
      title: L === "en" ? "Sensors, Kalman Filter & SLAM" : "C\u1ea3m bi\u1ebfn, L\u1ecdc Kalman & SLAM",
      sub: "IMU \u00b7 LiDAR \u00b7 EKF \u00b7 Bayes",
      formula: "x\u0302 = x\u0302\u207b + K(z - Hx\u0302\u207b)",
      targetId: "perception-slam", go: go
    });
    K.block(svg, "sensor-iot", 66, 212, 104, 92, { label: "IMU / LiDAR", targetId: "perception-slam", go: go });
    K.block(svg, "bayes-update", 188, 212, 104, 92, { label: "Kalman Filter", targetId: "perception-slam", go: go });
    K.block(svg, "graph-network", 94, 344, 170, 108, { label: "Pose Graph", targetId: "perception-slam", go: go });
    K.mathPill(svg, 179, 498, 224, "Predict \u2192 Measure \u2192 Update", { accent: "#10b981" });
    const c2 = K.card(svg, 343, 102, 274, 466, {
      accent: "#2563eb",
      badge: L === "en" ? "BLOCK 2 \u00b7 PLAN" : "KH\u1ed0I 2 \u00b7 PLAN",
      title: L === "en" ? "Kinematics SE(3) & Planning" : "\u0110\u1ed9ng h\u1ecdc SE(3) & T\u00ecm \u0111\u01b0\u1eddng",
      sub: "FK / IK \u00b7 Jacobian \u00b7 A* / RRT*",
      formula: "\u1e8b = J(q) q\u0307",
      targetId: "kinematics-planning", go: go
    });
    K.block(svg, "matrix-grid", 367, 212, 104, 92, { label: "Transform SE(3)", targetId: "kinematics-planning", go: go });
    K.block(svg, "eigen-transform", 489, 212, 104, 92, { label: "Jacobian J", targetId: "kinematics-planning", go: go });
    K.block(svg, "binary-tree", 395, 344, 170, 108, { label: "RRT* / A*", targetId: "kinematics-planning", go: go });
    K.mathPill(svg, 480, 498, 224, "SE(3): [R, p; 0, 1]", { accent: "#2563eb" });
    const c3 = K.card(svg, 644, 102, 274, 466, {
      accent: "#7c3aed",
      badge: L === "en" ? "BLOCK 3 \u00b7 ACT" : "KH\u1ed0I 3 \u00b7 ACT",
      title: L === "en" ? "PID/MPC Control & RL" : "\u0110i\u1ec1u khi\u1ec3n PID/MPC & RL",
      sub: "Feedback \u00b7 Optimal \u00b7 Sim2Real",
      formula: "u = Kp\u00b7e + Ki\u222be + Kd\u00b7\u0117",
      targetId: "control-rl", go: go
    });
    K.block(svg, "ode-phase-plane", 668, 212, 104, 92, { label: "PID Loop", targetId: "control-rl", go: go });
    K.block(svg, "optimization-valley", 790, 212, 104, 92, { label: "MPC Opt", targetId: "control-rl", go: go });
    K.block(svg, "rl-agent-env", 696, 344, 170, 108, { label: "RL Policy", targetId: "control-rl", go: go });
    K.mathPill(svg, 781, 498, 224, "MPC optimizes over horizon H", { accent: "#7c3aed" });
    K.connector(svg, [[316, 330], [343, 330]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[617, 330], [644, 330]], { arrow: true, flow: true, color: "#2563eb" });
    const steps = [
      {
            "ch": "01",
            "title": {
                  "vi": "Cảm nhận & SLAM",
                  "en": "Sense & SLAM"
            },
            "desc": {
                  "vi": "Hợp nhất LiDAR/IMU/Camera bằng bộ lọc Kalman để định vị.",
                  "en": "Fuses LiDAR/IMU/Camera via Kalman filtering for localization."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Động học & Đường đi",
                  "en": "Plan & Kinematics"
            },
            "desc": {
                  "vi": "Giải động học ngược IK và tìm đường tránh vật cản bằng A*/RRT.",
                  "en": "Solves inverse kinematics and collision-free paths with A*/RRT."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "Điều khiển & RL",
                  "en": "Control & RL"
            },
            "desc": {
                  "vi": "Xuất lệnh mô-men/vận tốc bằng PID, MPC hoặc chính sách RL.",
                  "en": "Commands torques/velocities via PID, MPC, or RL policies."
            }
      }
];
    const groups = [c1, c2, c3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["perception-slam"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Sensors, Kalman Filter & SLAM" : "C\u1ea3m bi\u1ebfn, L\u1ecdc Kalman & SLAM", L === "en" ? "Fusing noisy sensors into accurate pose estimates" : "H\u1ee3p nh\u1ea5t c\u1ea3m bi\u1ebfn nhi\u1ec5u \u0111\u1ec3 \u01b0\u1edbc l\u01b0\u1ee3ng tr\u1ea1ng th\u00e1i ch\u00ednh x\u00e1c");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Sensors" : "C\u1ea3m bi\u1ebfn th\u00f4",
      sub: "IMU / LiDAR / Cam",
      formula: "z = h(x) + v"
    });
    K.block(svg, "sensor-iot", 102, 256, 140, 118, { label: "Sensors" });
    K.mathPill(svg, 172, 428, 208, "Noisy streams", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Kalman Filter" : "L\u1ecdc Kalman",
      sub: "D\u1ef1 \u0111o\u00e1n & Hi\u1ec7u ch\u1ec9nh",
      formula: "K = PH\u1d40(HPH\u1d40+R)\u207b\u00b9"
    });
    K.block(svg, "bayes-update", 410, 256, 140, 118, { label: "EKF / Bayes" });
    K.mathPill(svg, 480, 428, 208, "Optimal fusion", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "Pose Graph" : "\u0110\u1ed3 th\u1ecb SLAM",
      sub: "Loop closure",
      formula: "min \u2211 \u2016e\u1d62\u2c7c\u2016\u00b2"
    });
    K.block(svg, "graph-network", 718, 256, 140, 118, { label: "SLAM Graph" });
    K.mathPill(svg, 788, 428, 208, "Consistent map", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "SLAM builds the map while localizing inside it", { accent: "#10b981" });
    const steps = [
      {
            "ch": "01",
            "title": {
                  "vi": "Cảm biến",
                  "en": "Sense"
            },
            "desc": {
                  "vi": "Đọc gia tốc IMU tần số cao và khoảng cách LiDAR.",
                  "en": "Streams high-rate IMU and spatial LiDAR measurements."
            }
      },
      {
            "ch": "01",
            "title": {
                  "vi": "Kalman",
                  "en": "Kalman"
            },
            "desc": {
                  "vi": "Cân trọng số tin cậy giữa mô hình vật lý và phép đo thực tế.",
                  "en": "Optimally weights motion prediction against noisy measurements."
            }
      },
      {
            "ch": "01",
            "title": {
                  "vi": "SLAM",
                  "en": "SLAM"
            },
            "desc": {
                  "vi": "Tối ưu đồ thị vị trí để khóa chặt bản đồ khi nhận ra vị trí cũ.",
                  "en": "Optimizes the pose graph on loop closures for global accuracy."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["kinematics-planning"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Kinematics SE(3) & Planning" : "\u0110\u1ed9ng h\u1ecdc SE(3) & T\u00ecm \u0111\u01b0\u1eddng", L === "en" ? "Frame transforms, inverse kinematics, and obstacle-free planning" : "Chuy\u1ec3n \u0111\u1ed5i h\u1ec7 t\u1ecda \u0111\u1ed9, \u0111\u1ed9ng h\u1ecdc ng\u01b0\u1ee3c v\u00e0 t\u00ecm \u0111\u01b0\u1eddng tr\u00e1nh va ch\u1ea1m");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Forward Kin." : "\u0110\u1ed9ng h\u1ecdc thu\u1eadn",
      sub: "Chu\u1ed7i ma tr\u1eadn SE(3)",
      formula: "T = T\u2081T\u2082...T\u2099"
    });
    K.block(svg, "matrix-grid", 102, 256, 140, 118, { label: "SE(3)" });
    K.mathPill(svg, 172, 428, 208, "DH parameters", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Inverse Kin." : "\u0110\u1ed9ng h\u1ecdc ng\u01b0\u1ee3c",
      sub: "Gi\u1ea3 ngh\u1ecbch \u0111\u1ea3o J\u207a",
      formula: "\u0394q = J\u207a\u0394x"
    });
    K.block(svg, "eigen-transform", 410, 256, 140, 118, { label: "Jacobian" });
    K.mathPill(svg, 480, 428, 208, "Avoid singularity", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "Path Planning" : "T\u00ecm \u0111\u01b0\u1eddng",
      sub: "A* / RRT*",
      formula: "Collision-free"
    });
    K.block(svg, "binary-tree", 718, 256, 140, 118, { label: "RRT* / A*" });
    K.mathPill(svg, 788, 428, 208, "Smooth trajectory", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "IK: \u0394q = J\u207a \u0394x  (damped least squares)", { accent: "#2563eb" });
    const steps = [
      {
            "ch": "02",
            "title": {
                  "vi": "Hệ tọa độ",
                  "en": "Transforms"
            },
            "desc": {
                  "vi": "Nhân chuỗi ma trận $SE(3)$ xác định vị trí đầu công tác.",
                  "en": "Chains $SE(3)$ matrices from base to end-effector."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Động học ngược",
                  "en": "IK"
            },
            "desc": {
                  "vi": "Tính góc khớp cần thiết bằng Jacobian giảm chấn.",
                  "en": "Solves required joint angles via damped Jacobian pseudoinverse."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Tránh va chạm",
                  "en": "Planning"
            },
            "desc": {
                  "vi": "A* / RRT* tìm đường tối ưu trong không gian cấu hình $C$-space.",
                  "en": "A* / RRT* searches collision-free paths in configuration space."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["control-rl"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "PID/MPC Control & RL" : "\u0110i\u1ec1u khi\u1ec3n PID/MPC & RL", L === "en" ? "From classical PID feedback to MPC and reinforcement learning" : "T\u1eeb v\u00f2ng ph\u1ea3n h\u1ed3i c\u1ed5 \u0111i\u1ec3n PID \u0111\u1ebfn t\u1ed1i \u01b0u MPC v\u00e0 h\u1ecdc t\u0103ng c\u01b0\u1eddng");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "PID Control" : "PID Ph\u1ea3n h\u1ed3i",
      sub: "T\u1ec9 l\u1ec7 / T\u00edch / Vi ph\u00e2n",
      formula: "e = ref - pos"
    });
    K.block(svg, "ode-phase-plane", 102, 256, 140, 118, { label: "PID" });
    K.mathPill(svg, 172, 428, 208, "Fast damping", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "MPC" : "T\u1ed1i \u01b0u MPC",
      sub: "C\u1eeda s\u1ed5 tr\u01b0\u1ee3t H b\u01b0\u1edbc",
      formula: "min \u2211 (x\u1d40Qx + u\u1d40Ru)"
    });
    K.block(svg, "optimization-valley", 410, 256, 140, 118, { label: "MPC" });
    K.mathPill(svg, 480, 428, 208, "Respects limits", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "RL Policy" : "H\u1ecdc t\u0103ng c\u01b0\u1eddng",
      sub: "PPO / Sim2Real",
      formula: "\u03c0(a | s)"
    });
    K.block(svg, "rl-agent-env", 718, 256, 140, 118, { label: "RL Agent" });
    K.mathPill(svg, 788, 428, 208, "Agile locomotion", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "RL: max E[\u2211 \u03b3\u1d57 r\u209c]  (Sim2Real)", { accent: "#7c3aed" });
    const steps = [
      {
            "ch": "03",
            "title": {
                  "vi": "PID",
                  "en": "PID"
            },
            "desc": {
                  "vi": "Triệt tiêu sai số tức thì (P), sai số xác lập (I) và vọt lố (D).",
                  "en": "Balances fast response (P), zero steady error (I), and damping (D)."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "MPC",
                  "en": "MPC"
            },
            "desc": {
                  "vi": "Dự đoán $H$ bước tương lai để tối ưu mà không vượt giới hạn động cơ.",
                  "en": "Plans $H$ steps ahead subject to actuator constraints."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "RL",
                  "en": "RL"
            },
            "desc": {
                  "vi": "Học chính sách điều khiển trực tiếp từ tương tác mô phỏng quy mô lớn.",
                  "en": "Learns agile policies via massively parallel simulation."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.CourseExplorer.init({
    storageKey: "robo-explore-lang",
    brand: { vi: "Kh\u00e1m ph\u00e1 Robot h\u1ecdc", en: "Robotics Explorer" },
    docTitle: { vi: "Kh\u00e1m ph\u00e1 Robot h\u1ecdc \u2014 Interactive Explorer", en: "Robotics Explorer \u2014 Interactive Concept Map" },
    rootId: "overview"
  });
})();
