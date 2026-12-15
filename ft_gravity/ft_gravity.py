initial_velocity = 0.0
velocity = initial_velocity

gravity = 9.81
dt = 0.1

initial_height = 100.0
height = initial_height

restitution = 0.7

max_time = 20

for i in range(int(max_time // dt)):
    velocity = velocity - (gravity * dt)
    old_height = height
    height = height + (velocity * dt)
    if height <= 0:
        ratio = height / (height - old_height)
        height = 0.0
        velocity = -velocity * restitution
        height = height + (velocity * dt * ratio)
    print(f"{height:.2f}")