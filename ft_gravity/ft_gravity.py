initial_velocity = 0.0
velocity = initial_velocity

gravity = 9.81
dt = 0.1

initial_height = 100.0
height = initial_height

print(velocity)

while height > 0:
    velocity = velocity - (gravity * dt)
    height = height + (velocity * dt)
    if height < 0:
        height = 0.0
    print(f"velocity: {velocity:.2f}, height: {height:.2f}")