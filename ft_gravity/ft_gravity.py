velocity = 0
gravity = 9.81
dt = 0.1

print(velocity)

for i in range(10):
    velocity = velocity - (gravity * dt)
    print(velocity)