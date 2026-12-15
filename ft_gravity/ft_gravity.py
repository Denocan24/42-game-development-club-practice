MAX_TIME = 20

def ft_gravity(
        initial_height = 100.0,
        gravity = 9.8,
        restitution = 0.7,
        dt = 0.1,
        stop_threshold = 0.1
    ):
    velocity = 0.0
    heights = []
    height = initial_height

    for _ in range(int(MAX_TIME // dt)):
        velocity = velocity - (gravity * dt)
        old_height = height
        height = height + (velocity * dt)
        if height <= 0:
            rising_ratio = height / (height - old_height)
            height = 0.0
            velocity = -velocity * restitution

            max_height = (velocity ** 2) / (gravity * 2)
            if max_height < stop_threshold: 
                heights.append(height)
                break

            height = height + (velocity * dt * rising_ratio)
        heights.append(height)
        
    return heights
