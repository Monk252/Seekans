import pygame as pg
import sys
import settings as st

class Player:
    def __init__(self):
        self.posx = st.width/2
        self.posy = st.height
        self.speed = 2
        self.downspeed = 0
        self.modelr = pg.image.load_extended("assets/images/character1.png")
        self.modell = pg.image.load_extended("assets/images/character2.png")
        self.modelr_rect = self.modelr.get_rect()
        self.modell_rect = self.modell.get_rect()
        self.direction = "right"
class Game:
    def __init__(self):
        pg.init()
        self.p = Player()
        self.running = True
        self.icon = pg.image.load_extended("assets/icon/icon.png")
        pg.display.set_icon(self.icon)
        self.screen = pg.display.set_mode((st.width, st.height), pg.RESIZABLE | pg.SCALED)
        pg.display.set_caption(st.caption)
        self.title_font = pg.font.Font(st.font, 100)
        self.title_surface = self.title_font.render(st.title, True, "black")
        self.title_rect = self.title_surface.get_rect(center=(st.width/2, st.height/4))
        self.btntxt_font = pg.font.Font(st.font, 36)
        self.btntxt_surface = self.btntxt_font.render(st.start_txt, True, "black")
        self.btn_rect = pg.Rect((st.width-st.btn_width)/2, (st.height-st.btn_height)/3*2, st.btn_width, st.btn_height)
        self.btntxt_rect = self.btntxt_surface.get_rect(center=self.btn_rect.center)
        self.vertxt_font = pg.font.Font(st.font, 20)
        self.vertxt_surface = self.vertxt_font.render(st.versiontxt, True, "black")
        self.vertxt_rect = self.vertxt_surface.get_rect()
        self.vertxt_rect.topleft = 10, 10
        self.clock = pg.time.Clock()
    def run(self):
        while self.running:
            pg.event.pump()
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    self.running = False
                if event.type == pg.MOUSEBUTTONDOWN:
                    if self.btn_rect.collidepoint(event.pos):
                        st.state = "playing"
                if event.type == pg.KEYDOWN:
                    if event.key == pg.K_SPACE and self.p.posy == st.height:
                        self.p.downspeed = -2
                    if event.key == pg.K_ESCAPE and st.state == "playing":
                        st.state = "menu"
            self.screen.fill("white")
            if st.state == "menu":
                self.screen.blit(self.title_surface, self.title_rect)
                pg.draw.rect(self.screen, st.btn_color, self.btn_rect)
                pg.draw.rect(self.screen, st.border_color, self.btn_rect, st.border_thkns)
                self.screen.blit(self.btntxt_surface, self.btntxt_rect)
                self.screen.blit(self.vertxt_surface, self.vertxt_rect)
                mouse_pos = pg.mouse.get_pos()
                if self.btn_rect.collidepoint(mouse_pos):
                    st.btn_color = "gray"
                else:
                    st.btn_color = "white"
            else:
                self.p.posx += self.p.speed
                self.p.posy += self.p.downspeed
                if self.p.direction == "right":
                    self.p.modelr_rect.midbottom = (self.p.posx, self.p.posy)
                    self.screen.blit(self.p.modelr, self.p.modelr_rect)
                else:
                    self.p.modell_rect.midbottom = (self.p.posx, self.p.posy)
                    self.screen.blit(self.p.modell, self.p.modell_rect)
                if self.p.posy < st.height:
                    self.p.downspeed += 0.1
                else:
                    self.p.downspeed = 0
                if self.p.posy > st.height:
                    self.p.posy = st.height
                keys = pg.key.get_pressed()
                if keys[pg.K_d] and self.p.posx < st.width-20:
                    self.p.speed = 2
                    self.p.direction = "right"
                elif keys[pg.K_a] and self.p.posx > 20:
                    self.p.speed = -2
                    self.p.direction = "left"
                else:
                    self.p.speed = 0
            pg.display.flip()
            self.clock.tick(st.fps)
        if not self.running:
            pg.quit()
            sys.exit()

if __name__ == "__main__":
    g = Game()
    g.run()
