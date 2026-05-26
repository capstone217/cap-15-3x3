from rplidar import RPLidar
import time

PORT = "/dev/ttyUSB1"
BAUDRATE = 115200

OBSTACLE_DISTANCE_MM = 300  # 30cm
MIN_VALID_DISTANCE_MM = 50

lidar = RPLidar(PORT, baudrate=BAUDRATE)

try:
    print("LiDAR 장애물 감지 시작")
    print("30cm 이내면 장애물 감지")
    print("Ctrl+C 종료\n")

    lidar.start_motor()
    time.sleep(2)

    buffer = []

    for new_scan, quality, angle, distance in lidar.iter_measures():
        if distance > MIN_VALID_DISTANCE_MM:
            buffer.append((angle, distance, quality))

        if len(buffer) >= 100:
            nearest = min(buffer, key=lambda x: x[1])
            angle, distance, quality = nearest

            if distance <= OBSTACLE_DISTANCE_MM:
                print(f"🚨 장애물 감지! 거리={distance/10:.1f}cm, 각도={angle:.1f}도, 품질={quality}")
            else:
                print(f"✅ 가까운 장애물 없음 | 최단거리={distance/10:.1f}cm, 각도={angle:.1f}도")

            buffer.clear()
            time.sleep(0.2)

except KeyboardInterrupt:
    print("\n종료")

except Exception as e:
    print("에러:", e)

finally:
    try:
        lidar.stop()
        lidar.stop_motor()
        lidar.disconnect()
    except:
        pass