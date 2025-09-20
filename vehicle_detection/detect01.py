import cv2 as cv
from torch.xpu import device
from ultralytics import YOLO
import math


model = YOLO('yolo_models/yolo11l.pt')
model.to('cuda') # dont write if you have no GPU with cuda install
class_names = model.names
lst = ['car','bicycle','motorcycle','bus','truck']
cap = cv.VideoCapture(r'D:\DL\Pytorch_Basics\Data\car_traffic.mp4')
mask = cv.imread(r'D:\DL\Pytorch_Basics\vehicle_detection\mask.jpg')
line_y = 360  # y-coordinate of counting line
line_offset = 5

vehicle_count ={v:0 for v in lst}
counted_ids = set()
while True:
    success,img = cap.read()
    image_reg = cv.bitwise_and(img,mask)
    if not success:
        print("Video ended or cannot read the frame.")
        break

    results = model.track(image_reg,stream=True,persist=True)
    for r  in results:
        boxes = r.boxes
        for box in boxes:
            x1,y1,x2,y2 = box.xyxy[0]
            x1,y1,x2,y2 = int(x1),int(y1),int(x2),int(y2)
            w=x2-x1
            h=y2-y1
            cx = x1 + w//2
            cy = y1 + h//2
            track_id = None
            if box.id is not None:
                track_id = int(box.id)
            conf = math.ceil((box.conf[0]*100))/100
            cls = str(class_names[int(box.cls[0])])
            if cls in lst and conf>0.4 and track_id is not None:
                cv.rectangle(img,(x1,y1),(x2,y2),(255,0,255),1, lineType=cv.LINE_AA)
                cv.circle(img,(cx,cy),2,(0,0,255),-1)
                cv.putText(img, f"{cls} {conf} id{track_id}", (x1, y1 - 10), cv.FONT_HERSHEY_SIMPLEX,
                        0.5, (255, 0, 255), 1)
                if track_id not in counted_ids:
                    if abs(cy - line_y) <= line_offset:
                        vehicle_count[cls] += 1
                        counted_ids.add(track_id)

        y0 = 50
        dy = 30
        for i, (v_type, count) in enumerate(vehicle_count.items()):
            cv.putText(img, f"{v_type}: {count}", (10, y0 + i * dy),
                       cv.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    cv.line(img, (70, line_y), (850, line_y), (0, 255, 0), 2)
    cv.imshow("image",img)
    # cv.imshow('imgr',image_reg)
    key = cv.waitKey(10) & 0xFF
    if key == ord('q') or key == ord('Q'):
        break

cap.release()
cv.destroyAllWindows()
