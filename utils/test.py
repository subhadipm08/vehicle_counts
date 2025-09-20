import math
mask_points = [
    0.46339296875, 0.1248388890625, 0.25892890625, 0.140702778125,
    0.24285703125000002, 0.21684444374999998, 0, 0.81488194375,
    0.65714296875, 0.7926736109375, 0.58125, 0.4040291671875,
    0.52232109375, 0.23905277812499998, 0.46339296875, 0.1248388890625
]
original_width, original_height = 640, 640
new_width, new_height = 1280, 720

scaled_points = []

for i, value in enumerate(mask_points):

    if i % 2 == 0:  # x-coordinate
        p = (value * new_width)
    else:  # y-coordinate
        p = (value * new_height)

    scaled_points.append(p)
lst = []
for i in range(0,len(scaled_points),2):
    x= math.ceil(scaled_points[i])
    y= math.ceil(scaled_points[i+1])
    lst.append((x,y))
print(lst)