import pygame
import json
from sliders import Slider
from fern import BarnsleyFern
from button import Button

file_path = "barnsley/coefficients.json"  # path to file

def load_coefficients(filename):  # load our json file with coefficients for barnsley fern
    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)
    return [*data["set1"], *data["set2"], *data["set3"], *data["set4"]]


pygame.init()
screen = pygame.display.set_mode((1300, 600))
pygame.display.set_caption("Barnsley Fern")
font = pygame.font.SysFont("Courier", 16)

fern_surface = pygame.Surface((600, 600))  #  create a dots surface for optimization

coefficients = load_coefficients(file_path)
labels = ['a', 'b', 'c', 'd', 'e', 'f']    #  our coefficients' names

fern = BarnsleyFern(fern_surface, coefficients)   # create a fern 

sliders = []
slider_w, slider_h = 280, 18
padding_x, padding_y = 20, 40

for idx, val in enumerate(coefficients):      # creating a list of sliders
    x = 700 + (idx // 12) * (slider_w + padding_x)
    y = padding_y + (idx % 12) * (slider_h + 24)
    label = f"Set{idx // 6 + 1} {labels[idx % 6]}"
    min_val, max_val = (-3.0, 3.0) if (idx % 6) >= 4 else (-1.0, 1.0)
    sliders.append(Slider(x, y, slider_w, slider_h, min_val, max_val, val, label, font))

speed_slider = Slider(700, 550, 200, 18, 1, 1000, 1000, "Speed(points/fr)", font)

def reset_coefficients():    # resetting coeficients when slider has moved
    for idx, val in enumerate(coefficients):
        slider = sliders[idx]
        slider.value = val
        slider.handle_pos = slider.rect.left + (val - slider.min_val) / (slider.max_val - slider.min_val) * slider.rect.width

    fern.coef = coefficients
    fern.reset()

reset_button = Button(1000, 550, 200, 40, "Reset Coefficients", font, reset_coefficients)

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        for slider in sliders:
            slider.handle_event(event)
        reset_button.handle_event(event)
        speed_slider.handle_event(event)

    new_coeffs = [slider.value for slider in sliders]  # tracking slide changes
    if new_coeffs != fern.coef:
        fern.coef = new_coeffs
        fern.reset()

    fern.update(int(speed_slider.value))                         # draw
    screen.fill((30,30,30))
    screen.blit(fern_surface, (0,0))
    reset_button.draw(screen)
    for slider in sliders:
        slider.draw(screen)
    speed_slider.draw(screen)
    pygame.display.flip()
    clock.tick(20)

pygame.quit()
