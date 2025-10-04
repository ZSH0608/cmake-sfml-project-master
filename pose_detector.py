import cv2
import mediapipe as mp

# 1. 初始化 MediaPipe
mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils

# 2. 开启摄像头 (0 通常是默认摄像头)
cap = cv2.VideoCapture(0)

# 3. 初始化姿态模型，设置最小检测置信度
with mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5) as pose:
    
    # 循环读取视频帧
    while cap.isOpened():
        success, image = cap.read()
        if not success:
            continue

        # 4. 图像处理与姿态估计
        # MediaPipe 需要 RGB 格式，OpenCV 默认是 BGR
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        image_rgb.flags.writeable = False
        results = pose.process(image_rgb)
        
        # 5. 绘制骨架
        image.flags.writeable = True
        image = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2BGR)
        
        # 绘制关键点和连接线
        mp_drawing.draw_landmarks(
            image,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS,
            mp_drawing.DrawingSpec(color=(245, 117, 66), thickness=2, circle_radius=2),
            mp_drawing.DrawingSpec(color=(245, 66, 230), thickness=2, circle_radius=2)
        )

        # 6. 显示结果
        cv2.imshow('MediaPipe Pose Detector', image)

        # 7. 按 'q' 退出
        if cv2.waitKey(5) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()