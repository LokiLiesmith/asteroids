import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
import sys

VERSION = pygame.version.ver

def main():
# INIT
	pygame.init()
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	clock = pygame.time.Clock()
	dt = 0
	# print(f"Starting Asteroids with pygame version: {VERSION}")
	# print(f"Screen width: {SCREEN_WIDTH}")
	# print(f"Screen height: {SCREEN_HEIGHT}")
	# print(f"clock: {clock.__name__}")
	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	shots = pygame.sprite.Group()

	Player.containers = (updatable, drawable)
	Asteroid.containers = (asteroids ,updatable, drawable)
	AsteroidField.containers = (updatable)
	Shot.containers = (shots, updatable, drawable)

	p1 = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
	af1 = AsteroidField()

# GAME LOOP
	while True:
		log_state()
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return
		screen.fill("black")
		updatable.update(dt)
		for i in asteroids:
			if i.collides_with(p1):
				log_event("player_hit")
				print("Game Over!")
				sys.exit()
		for i in asteroids:
			for shot in shots:
				if i.collides_with(shot):
					log_event("asteroid_shot")
					shot.kill()
					# i.kill()
					i.split()
		for i in drawable:
			i.draw(screen)
		# p1.draw(screen)
		# ast1.draw(screen)
		pygame.display.flip()
		dt = clock.tick(60) / 1000
			# print(f"{dt}")

if __name__ == "__main__":
	main()
