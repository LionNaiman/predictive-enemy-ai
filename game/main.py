import pygame
from bullet import Bullet
from data_recorder import DataRecorder
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "raw"
DATA_DIR.mkdir(parents=True, exist_ok=True)
session_id = datetime.now().strftime("%Y%m%d_%H%M%S_%f")  #the variable session_id is created to store the current date and time in a specific format (YYYYMMDD_HHMMSS_microseconds). This unique identifier can be used to differentiate between different game sessions, especially when saving data or logs. It ensures that each session has a distinct name based on the exact moment it was created, which is useful for organizing and retrieving session-specific data later on.
filename = DATA_DIR / f"session_{session_id}.csv"   #filename is created to store the full path of the CSV file where the game session data will be recorded. It combines the DATA_DIR path with a filename that includes the unique session_id, resulting in a file named like "session_YYYYMMDD_HHMMSS_microseconds.csv". This ensures that each game session's data is saved in a separate, uniquely named file within the designated data directory.

# Window settings
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
BACKGROUND_COLOR = (40, 40, 40)

# Player settings
PLAYER_SIZE = 30
PLAYER_COLOR = (0, 0, 255)
PLAYER_SPEED = 200  # Pixels per second

#enemy settings
ENEMY_SIZE = 40
ENEMY_COLOR = (255, 0, 0)

#time stamp for data recording
SAMPLE_INTERVAL = 0.1
sample_timer = 0.0
elapsed_time = 0.0

# Initialize Pygame and game state
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
running = True
player_x = (SCREEN_WIDTH - PLAYER_SIZE) / 2
player_y = (SCREEN_HEIGHT - PLAYER_SIZE) / 2
enemy_y= 100
enemy_x= (SCREEN_WIDTH - ENEMY_SIZE) / 2
direction = pygame.math.Vector2(0, 0)

# Bullet settings for shooting
bullets = []
SHOOT_INTERVAL = 1.0
shoot_timer = 0.0
shots_fired = 0
hits = 0

#initialize data recorder
data_recorder = DataRecorder(filename)  # Create an instance of DataRecorder to record game data

while running: # a loop that continues until the user closes the window
    dt = clock.tick(FPS) / 1000.0 #a variable to keep track of the time between frames, which can be used for smooth movement and animations
    
    elapsed_time += dt
    sample_timer += dt
    
    shoot_timer += dt #a variable to keep track of the time since the last bullet was shot
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed() # Get the state of all keyboard buttons
    if keys[pygame.K_LEFT]: # If the left arrow key is pressed
        direction.x = -1 # Move left
    elif keys[pygame.K_RIGHT]: # If the right arrow key is pressed
        direction.x = 1 # Move right
    else:
        direction.x = 0 # Stop horizontal movement
    if keys[pygame.K_UP]: # If the up arrow key is pressed
        direction.y = -1 # Move up
    elif keys[pygame.K_DOWN]: # If the down arrow key is pressed
        direction.y = 1 # Move down
    else:
        direction.y = 0 # Stop vertical movement
    if direction.length() > 0: # If there is any movement
        direction = direction.normalize() # Normalize the direction vector to have a length of 1
    player_x += direction.x * PLAYER_SPEED * dt # Update the x position of the square based on the direction and speed
    player_y += direction.y * PLAYER_SPEED * dt # Update the y position of the square based on the direction and speed
    player_x = max(0, min(player_x, SCREEN_WIDTH - PLAYER_SIZE))
    player_y = max(0, min(player_y, SCREEN_HEIGHT - PLAYER_SIZE))
   
    if sample_timer >= SAMPLE_INTERVAL:
        # Keep the remaining sampling time
        sample_timer %= SAMPLE_INTERVAL # Reset the sample timer to the remainder after dividingת by SAMPLE_INTERVAL, ensuring that any leftover time is carried over to the next sampling interval.
        # Calculate the player's center
        player_center_x = player_x + PLAYER_SIZE / 2
        player_center_y = player_y + PLAYER_SIZE / 2
      # Record the current sample
        data_recorder.record(elapsed_time, player_center_x, player_center_y)
   
    #the following code creates a rectangle representing the player's position and size. This rectangle is used for collision detection with bullets. The player's position is updated based on user input, and the rectangle is created using the current player_x and player_y coordinates, along with the defined PLAYER_SIZE.
    
    player_rect = pygame.Rect(
    player_x,
    player_y,
    PLAYER_SIZE,
    PLAYER_SIZE
)
    
    
    #this block of code handles the shooting mechanism for the enemy. It checks if enough time has passed since the last shot (based on SHOOT_INTERVAL). If so, it calculates the direction from the enemy to the player, normalizes it, and creates a new bullet at the edge of the enemy's position, moving towards the player. The bullet is then added to the bullets list for further updates and rendering.
    if shoot_timer >= SHOOT_INTERVAL:
        shoot_timer -= SHOOT_INTERVAL
        enemy_center = pygame.math.Vector2(enemy_x + ENEMY_SIZE / 2, enemy_y + ENEMY_SIZE / 2)
        player_center = pygame.math.Vector2(player_x + PLAYER_SIZE / 2, player_y + PLAYER_SIZE / 2)
        bullet_direction = player_center - enemy_center # Aim from the enemy toward the player
        if bullet_direction.length_squared() > 0: # Check if the direction vector is not zero to avoid division by zero when normalizing
            bullet_direction = bullet_direction.normalize()
            edge_distance = (ENEMY_SIZE / 2) / max(abs(bullet_direction.x), abs(bullet_direction.y))
            bullet_position = enemy_center + bullet_direction * (edge_distance + Bullet.BULLET_RADIUS)
            bullets.append(Bullet(bullet_position, bullet_direction))
            shots_fired += 1
            print(f"Enemy shot! Total shots fired: {shots_fired}")
    
    #this block of code updates the position of each bullet in the bullets list based on its direction and speed. It also checks if any bullet has moved out of the screen boundaries using the is_out_of_bounds method. If a bullet is out of bounds, it is removed from the bullets list to prevent unnecessary processing and rendering.
    for bullet in bullets[:]: # Iterate over a copy of the list of bullets
        bullet.update(dt) # Update the position of the bullet
        if bullet.is_out_of_bounds(SCREEN_WIDTH, SCREEN_HEIGHT): # If the bullet is out of bounds
            bullets.remove(bullet) # Remove it from the list of bullets
        elif bullet.collides_with_rect(player_rect): # If the bullet collides with the player
            bullets.remove(bullet) # Remove the bullet from the list of bullets
            hits += 1 # Increment the hit counter
            print(f"Player hit! Total hits: {hits}") # Print a message indicating that the player was hit and the total number of hits
          
    screen.fill(BACKGROUND_COLOR) # Fill the screen with a dark gray color
    pygame.draw.rect(screen, PLAYER_COLOR, (player_x, player_y, PLAYER_SIZE, PLAYER_SIZE)) # Draw the player on the screen
    pygame.draw.rect(screen, ENEMY_COLOR, (enemy_x, enemy_y, ENEMY_SIZE, ENEMY_SIZE)) # Draw the enemy on the screen
    for bullet in bullets: # Iterate over the list of bullets
        bullet.draw(screen) # Draw each bullet on the screen
    pygame.display.flip() # Update the display
    
data_recorder.close()
pygame.quit()

