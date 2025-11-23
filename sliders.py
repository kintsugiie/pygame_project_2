import pygame


class Slider:
    def __init__(self, x, y, w, h, min_val, max_val, start_val, label, font):
        self.rect = pygame.Rect(x, y, w, h)
        self.min_val = min_val
        self.max_val = max_val
        self.value = start_val
        self.handle_pos = x + (start_val - min_val) / (max_val - min_val) * w
        self.dragging = False
        self.label = label
        self.font = font

    def handle_event(self, event):    # when slide moves
        if event.type == pygame.MOUSEBUTTONDOWN and self.rect.collidepoint(event.pos):
            self.dragging = True

        elif event.type == pygame.MOUSEBUTTONUP:
            self.dragging = False
            
        elif event.type == pygame.MOUSEMOTION and self.dragging:
            x = max(self.rect.left, min(event.pos[0], self.rect.right))
            self.handle_pos = x
            self.value = self.min_val + (x - self.rect.left) / self.rect.width * (self.max_val - self.min_val)

    def draw(self, screen):
        pygame.draw.rect(screen, (180, 180, 180), self.rect)
        pygame.draw.circle(screen, (50, 50, 255), (int(self.handle_pos), self.rect.centery), self.rect.height // 2)
        text_surface = self.font.render(f"{self.label}: {self.value:.3f}", True, (255,255,255))
        screen.blit(text_surface, (self.rect.left, self.rect.top - 18))