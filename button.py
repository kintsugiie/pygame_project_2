import pygame

class Button:
    def __init__(self, x, y, w, h, text, font, on_click):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.font = font
        self.on_click = on_click
        self.color_idle = (100, 100, 100)
        self.color_hover = (150, 150, 150)
        self.color = self.color_idle

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)
        txt_surf = self.font.render(self.text, True, (255,255,255))
        txt_rect = txt_surf.get_rect(center=self.rect.center)
        screen.blit(txt_surf, txt_rect)

    def handle_event(self, event):
        pos = pygame.mouse.get_pos()
        if self.rect.collidepoint(pos):
            self.color = self.color_hover
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self.on_click()
        else:
            self.color = self.color_idle
