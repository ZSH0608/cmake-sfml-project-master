import cv2
import mediapipe as mp
import numpy as np
from collections import deque
import matplotlib.pyplot as plt

# --- 1. 角度计算函数 ---
# 输入三个关键点坐标 (A, B, C)，返回以 B 为顶点的夹角（度数）
def calculate_angle(a, b, c):
    a = np.array(a)  
    b = np.array(b) 
    c = np.array(c) 
    
    ba = a - b
    bc = c - b
    
    cosine_angle = np.dot(ba, bc) / (np.linalg.norm(ba) * np.linalg.norm(bc))
    cosine_angle = np.clip(cosine_angle, -1.0, 1.0)
    
    angle_rad = np.arccos(cosine_angle)
    angle_deg = np.degrees(angle_rad)
    
    return angle_deg

# --- 2. MediaPipe 初始化 ---
mp_drawing = mp.solutions.drawing_utils
mp_pose = mp.solutions.pose

# ****** 核心修改点 1: 替换为视频文件路径 ******
# 请确保该文件存在于您运行脚本的同一目录下，或者提供完整路径
video_file_path = 'your_pushup_video.mp4' 
cap = cv2.VideoCapture(video_file_path)
# **********************************************

# 检查视频文件是否成功打开
if not cap.isOpened():
    print(f"错误：无法打开视频文件 {video_file_path}。请检查路径。")
    exit()

state="ready"
counter=0
swing_start_frame = 0
last_swing_duration = 0 # 单位是“帧”

# 初始化姿态模型
with mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5) as pose:
    trajectory_points = deque(maxlen=50) # 用于存储手腕轨迹的点
    all_swings_data = []
    current_swing_data = []
    while cap.isOpened():
        success, image = cap.read()
        
        # ****** 核心修改点 2: 处理视频结束 ******
        # 如果读取帧失败 (success 为 False)，则意味着视频已播放完毕
        if not success:
            print("视频文件播放完毕或读取失败。")
            break
        # ***************************************

        # 将图像从 BGR 转换为 RGB
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        image_rgb.flags.writeable = False
        
        # 姿态估计处理
        results = pose.process(image_rgb)
        
        # 将图像转换回 BGR 以便在 OpenCV 中显示
        image_bgr = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2BGR)

        try:
            # --- 3. 提取关键点坐标 ---
            landmarks = results.pose_landmarks.landmark
            
            #右臂
            shoulder_r=[landmarks[12].x,landmarks[12].y,landmarks[12].z]
            elbow_r=[landmarks[14].x,landmarks[14].y,landmarks[14].z]
            wrist_r=[landmarks[16].x,landmarks[16].y,landmarks[16].z]
            #左臂
            shoulder_l=[landmarks[11].x,landmarks[11].y,landmarks[11].z]
            elbow_l=[landmarks[13].x,landmarks[13].y,landmarks[13].z]
            wrist_l=[landmarks[15].x,landmarks[15].y,landmarks[15].z]
            #右腿
            hip_r=[landmarks[24].x,landmarks[24].y,landmarks[24].z]
            knee_r=[landmarks[26].x,landmarks[26].y,landmarks[26].z]
            ankle_r=[landmarks[28].x,landmarks[28].y,landmarks[28].z]
            #左腿
            hip_l=[landmarks[23].x,landmarks[23].y,landmarks[23].z]
            knee_l=[landmarks[25].x,landmarks[25].y,landmarks[25].z]
            ankle_l=[landmarks[27].x,landmarks[27].y,landmarks[27].z]
            #右脚
            heel_r=[landmarks[32].x,landmarks[32].y,landmarks[32].z]
            toe_r=[landmarks[30].x,landmarks[30].y,landmarks[30].z]
            #左脚
            heel_l=[landmarks[29].x,landmarks[29].y,landmarks[29].z]
            toe_l=[landmarks[31].x,landmarks[31].y,landmarks[31].z]
            #右髋
            hip_r=[landmarks[24].x,landmarks[24].y,landmarks[24].z]
            #左髋
            hip_l=[landmarks[23].x,landmarks[23].y,landmarks[23].z]

            if wrist_r[1] < wrist_l[1]:
                racket_holding_hand = 'right'
            else:
                racket_holding_hand = 'left'
            # 根据判断结果，将关键点统一到 "持拍臂(hitting)" 和 "平衡臂(balance)" 的变量中
            if racket_holding_hand == 'right':
                # 持拍臂关键点
                shoulder_hitting = shoulder_r
                elbow_hitting = elbow_r
                wrist_hitting = wrist_r
                
                # 平衡臂关键点 (如果需要计算平衡臂的角度)
                shoulder_balance = shoulder_l
                elbow_balance = elbow_l
                wrist_balance = wrist_l
            else: # racket_holding_hand == 'left'
                # 持拍臂关键点
                shoulder_hitting = shoulder_l
                elbow_hitting = elbow_l
                wrist_hitting = wrist_l
                
                # 平衡臂关键点
                shoulder_balance = shoulder_r
                elbow_balance = elbow_r
                wrist_balance = wrist_r

            #躯干中点
            hip_mid=[(landmarks[23].x+landmarks[24].x)/2,(landmarks[23].y+landmarks[24].y)/2,(landmarks[23].z+landmarks[24].z)/2]
            shoulder_mid=[(landmarks[11].x+landmarks[12].x)/2,(landmarks[11].y+landmarks[12].y)/2,(landmarks[11].z+landmarks[12].z)/2]
            H_mid=np.array(hip_mid)
            S_mid=np.array(shoulder_mid)
            #躯干向量、大臂向量
            torso_vector=S_mid-H_mid
            upper_arm_vector=np.array(elbow_hitting)-np.array(shoulder_hitting)

            #躯干平面
            body_plane_vector1 = np.array(hip_r) - np.array(shoulder_r)
            body_plane_vector2 = np.array(hip_l) - np.array(shoulder_r)
            forward_vector_normal = np.cross(body_plane_vector1, body_plane_vector2)

            # --- 4. 计算角度 ---
            # 持拍臂肘部角度
            elbow_angle_hitting = calculate_angle(shoulder_hitting, elbow_hitting, wrist_hitting)

            #身体扭转角(计算两个向量在XZ平面（俯视平面）上的夹角)
            torso_twist_angle_rad=np.arctan2(torso_vector[0],torso_vector[2])-np.arctan2(forward_vector_normal[0],forward_vector_normal[2])
            torso_twist_angle_deg=np.abs(np.degrees(torso_twist_angle_rad))
            
            #大臂抬升角
            # 计算大臂与躯干的夹角
            dot_product = np.dot(upper_arm_vector, torso_vector)
            norm_product = np.linalg.norm(upper_arm_vector) * np.linalg.norm(torso_vector)
            # 防止除以零
            if norm_product == 0:
                cos_upper_arm_elevation_angle = 1.0 # 如果向量长度为0，则夹角为0
            else:
                cos_upper_arm_elevation_angle = dot_product / norm_product

            # 【优化】增加了np.clip，增强稳健性
            cos_upper_arm_elevation_angle = np.clip(cos_upper_arm_elevation_angle, -1.0, 1.0)
            upper_arm_elevation_angle_rad = np.arccos(cos_upper_arm_elevation_angle)
            upper_arm_elevation_angle_deg = np.degrees(upper_arm_elevation_angle_rad)

            # --- 5. 实时显示角度 ---
            display_info=[
                f"hand:{racket_holding_hand.title()}",
                f"State: {state}",
                f"Counter: {counter}",
                f"Swing Duration: {int(last_swing_duration)} frames", #显示挥拍时长
                f"Elbow Angle: {int(elbow_angle_hitting)} deg",
                f"Torso Twist: {int(torso_twist_angle_deg)} deg",
                f"Upper Arm Elevation: {int(upper_arm_elevation_angle_deg)} deg"
            ]
            x1,y1,x2,y2=10,10,300,40+20*len(display_info)*30
            sub_img=image_bgr[y1:y2,x1:x2]
            alpha=0.6
            cv2.rectangle(image_bgr, (x1, y1), (x2, y2), (0, 0, 0), -1)
            image_bgr[y1:y2, x1:x2] = cv2.addWeighted(sub_img, 1 - alpha, image_bgr[y1:y2, x1:x2], alpha, 0)
            for i, info in enumerate(display_info):
                y_pos = 40+i * 30
                cv2.putText(image_bgr, info, (20, y_pos),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2, cv2.LINE_AA)

            """
            cv2.putText(image_bgr, 
                        f"持拍臂肘部角度: {int(elbow_angle_hitting)} deg", 
                        (10, 30), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2, cv2.LINE_AA)
            cv2.putText(image_bgr, 
                        f"躯干扭转角: {int(torso_twist_angle_rad)} deg", 
                        (10, 60), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2, cv2.LINE_AA)
            cv2.putText(image_bgr, 
                        f"大臂抬升角: {int(upper_arm_elevation_angle_rad)} deg", 
                        (10, 90), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2, cv2.LINE_AA)
                        """
        except:
            pass
        
        # 6. 绘制骨架图
        mp_drawing.draw_landmarks(
            image_bgr,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS,
            mp_drawing.DrawingSpec(color=(245, 117, 66), thickness=2, circle_radius=2),
            mp_drawing.DrawingSpec(color=(245, 66, 230), thickness=2, circle_radius=2)
        )

        ##状态机
       
        try:
            current_frame = cap.get(cv2.CAP_PROP_POS_FRAMES)
            if state=="ready" and torso_twist_angle_deg>70 and elbow_angle_hitting<120 :
                state="swing"
                print("进入挥拍状态")
                swing_start_frame = current_frame
                current_swing_data = []
            if state == "swing":
                current_swing_data.append([
                    current_frame, 
                    elbow_angle_hitting, 
                    torso_twist_angle_deg,
                    upper_arm_elevation_angle_deg
    ])
            if state=="swing" and torso_twist_angle_deg<30 and elbow_angle_hitting>160:
                state="ready"
                counter+=1
                print(f"完成一次高远球，总数:{counter}")
                last_swing_duration = current_frame - swing_start_frame
                if len(current_swing_data) > 0: # 确保记录到了数据
                    all_swings_data.append(current_swing_data)
                #挥拍结束，清空轨迹点
                trajectory_points.clear()

            cv2.putText(image, state, (10, 120), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2, cv2.LINE_AA)
            cv2.putText(image, f"Count: {counter}", (10, 150), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2, cv2.LINE_AA)
        except:
            pass

            # --- 7. 挥拍轨迹记录与绘制 ---
        try:
            # 首先，需要获取手腕的像素坐标
            h, w, _ = image_bgr.shape
            wrist_pixel_coords = (int(wrist_hitting[0] * w), int(wrist_hitting[1] * h))

            # 仅在“挥拍”状态下记录轨迹点
            if state == "swing":
                trajectory_points.append(wrist_pixel_coords)
            
            # 绘制轨迹
            # 循环遍历列表中的点，并将相邻的点用线条连接
            for i in range(1, len(trajectory_points)):
                # 如果前一个点或当前点不存在，则跳过
                if trajectory_points[i - 1] is None or trajectory_points[i] is None:
                    continue
                # 设置线条逐渐变细的效果
                thickness = int(np.sqrt(len(trajectory_points) / float(i + 1)) * 2.5)
                cv2.line(image_bgr, trajectory_points[i - 1], trajectory_points[i], (0, 255, 255), thickness)

        except Exception as e:
            pass

        # 7. 显示和退出逻辑
        cv2.imshow('Video Angle Tracker', image_bgr)

        # ****** 注意：这里使用 1 毫秒延迟，以尽可能快的速度播放视频 ******
        # 如果您想按视频的实际速度播放，需要计算帧率，但 1ms 更适合快速调试
        if cv2.waitKey(1) & 0xFF == ord('q'): 
            break

cap.release()
cv2.destroyAllWindows()

# --- 8. 视频处理结束后，生成并显示分析图表 ---

# 检查是否有记录到挥拍数据
if all_swings_data:
    print("正在生成动作分析图表...")
    
    # 创建一个图表，figsize可以控制图表大小
    fig, axes = plt.subplots(3, 1, figsize=(10, 15), sharex=True)
    fig.suptitle('高远球动作分析报告 (Action Analysis Report)', fontsize=16)

    # 定义要绘制的角度和它们的标题
    angle_labels = ['Elbow Angle (deg)', 'Torso Twist (deg)', 'Arm Elevation (deg)']
    
    # 循环绘制每一次挥拍的曲线
    for i, swing_data in enumerate(all_swings_data):
        # 将数据从list of lists转为numpy array，方便按列提取
        swing_data = np.array(swing_data)
        frames = swing_data[:, 0] # 第0列是帧号
        
        # 绘制肘部角度
        axes[0].plot(frames, swing_data[:, 1], label=f'Swing {i+1}')
        # 绘制扭转角
        axes[1].plot(frames, swing_data[:, 2], label=f'Swing {i+1}')
        # 绘制抬升角
        axes[2].plot(frames, swing_data[:, 3], label=f'Swing {i+1}')

    # 设置每个子图的标题和图例
    for i, ax in enumerate(axes):
        ax.set_title(angle_labels[i])
        ax.set_ylabel('Angle (Degrees)')
        ax.legend()
        ax.grid(True)
    
    # 设置共享的X轴标签
    axes[-1].set_xlabel('Frame Number')
    
    # 调整布局并显示图表
    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.show()
else:
    print("没有检测到完整的挥拍动作，无法生成图表。")