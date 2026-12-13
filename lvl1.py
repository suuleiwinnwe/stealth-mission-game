# Made by Eliott Edeki
import tkinter 
import time

class Game:
  def __init__(self):
    self.tk = tkinter.Tk()
    self.tk.title("Stickman Adventures")
    self.tk.resizable(0,0)
    self.tk.wm_attributes("-topmost", 1)
    self.canvas = tkinter.Canvas(self.tk, width = 500, height = 500, highlightthickness = 0)
    self.canvas.pack()
    self.menu_button = tkinter.Button(self.tk,text="Menu",command=self.return_to_menu)
    self.menu_button.place(x=430,y=10)
    self.tk.update()
    self.canvas_height = 500
    self.canvas_width = 500
    self.bg = tkinter.PhotoImage(file="BG.gif")
    w = self.bg.width()   
    h = self.bg.height()
    for x in range(0,5):
        for y in range(0,5):
            self.canvas.create_image(x*w,y*h, image = self.bg, anchor = 'nw')
    self.sprites = []
    self.running = True
  def mainloop(self):
    while self.running:
        for sprite in self.sprites:
            sprite.move()

        try:
            self.tk.update_idletasks()
            self.tk.update()
        except tkinter.TclError:
            self.running = False

        time.sleep(0.01)
  def return_to_menu(self):
    self.running = False
    self.tk.destroy()
    Menu()

class Coords:
    def __init__(self, x1=0, y1=0,x2=0,y2=0):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
         

def collide_x(co1, co2):
    return (
        co1.x1 < co2.x2 and
        co1.x2 > co2.x1
    )

def collide_y(co1, co2):
    return (
        co1.y1 < co2.y2 and
        co1.y2 > co2.y1
    )

def collide_left(co1,co2):
    if collide_y(co1,co2):
        return(co1.x1 <= co2.x2 and co1.x1 >= co2.x1)
    return False

def collide_right(co1, co2):
    if collide_y(co1, co2):
        return(co1.x2 >= co2.x1 and co1.x2 <= co2.x2)
    return False 

def collide_above(co1, co2):
    if collide_x(co1,co2):
        return(co1.y1 <= co2.y2 and co1.y1 >= co2.y1)
    return False

def collide_below(y,co1, co2):
    if collide_x(co1, co2):
        y_val = co1.y2 + y
        return(y_val >= co2.y1 and y_val <= co2.y2)
    return False

class Sprite:
    def __init__(self, game):
        self.game = game
        self.endgame = False
        self.coordinates = None
    def move(self):
        pass
    def coords(self):
        return self.coordinates

class PlatformSprite(Sprite):
    def __init__(self,game,photo_image,x,y,width,height):
        Sprite.__init__(self,game)
        self.photo_image = photo_image
        self.image = game.canvas.create_image(x,y,image=self.photo_image, anchor='nw')
        self.coordinates = Coords(x,y, x + width, y + height)

class StickFigureSprite(Sprite):
    def __init__(self, game):
        Sprite.__init__(self, game)
        self.images_left = [
            tkinter.PhotoImage(file="RunSpriteLeft.gif"),
            tkinter.PhotoImage(file="RunSpriteLeft2.gif"),
            tkinter.PhotoImage(file="RunSpriteLeft3.gif")]
        self.images_right = [
            tkinter.PhotoImage(file="RunSpriteRight.gif"),
            tkinter.PhotoImage(file="RunSpriteRight2.gif"),
            tkinter.PhotoImage(file="RunSpriteRight3.gif")]
        self.start_x = 50
        self.start_y = 440
        self.image = game.canvas.create_image(50, 440, image=self.images_left[0], anchor='nw')
        self.x = 0
        self.y = 0
        self.current_image = 0
        self.current_image_add = 1
        self.jump_count = 0
        self.last_time = time.time()
        self.coordinates = Coords()
        game.canvas.bind_all('<KeyPress-Left>', self.turn_left)
        game.canvas.bind_all('<KeyPress-Right>', self.turn_right)
        game.canvas.bind_all('<KeyRelease-Left>', self.stop)
        game.canvas.bind_all('<KeyRelease-Right>', self.stop)
        game.canvas.bind_all('<space>', self.jump)
    def turn_left(self, evt):
        self.x = -4

    def turn_right(self, evt):
        self.x = 4

    def stop(self, evt):
        self.x = 0

    def jump(self, evt):
        if self.y == 0:
            self.y = -4
            self.jump_count = 0

    def animate(self):
        if self.x != 0 and self.y == 0:
            if time.time() - self.last_time > 0.1:
                self.last_time= time.time()
                self.current_image += self.current_image_add
                if self.current_image >= 2:
                    self.current_image_add = -1
                if self.current_image <= 0:
                    self.current_image_add = 1
        if self.x < 0:
            if self.y != 0:
                self.game.canvas.itemconfig(self.image,image=self.images_left[2])
            else:
                self.game.canvas.itemconfig(self.image,image=self.images_left[self.current_image])
        elif (self.x > 0):
            if self.y != 0:
                self.game.canvas.itemconfig(self.image,image=self.images_right[2])
            else:
                self.game.canvas.itemconfig(self.image, image=self.images_right[self.current_image])

    def coords(self):
        xy = self.game.canvas.coords(self.image)
        self.coordinates.x1 = xy[0]
        self.coordinates.y1 = xy[1]
        self.coordinates.x2 = xy[0] + 27
        self.coordinates.y2 = xy[1] + 30
        return self.coordinates

    def move(self):
        self.animate()
        if self.y < 0:
            self.jump_count += 1
        if self.jump_count > 20:
            self.y = 4
        if self.y > 0:
            self.jump_count -= 1
        co = self.coords()
        left = True
        right = True
        top = True
        bottom = True
        falling = True
        if co.y2 >= self.game.canvas_height:
            self.game.canvas.coords(self.image,self.start_x,self.start_y)
            self.x = 0
            self.y = 0
            self.jump_count = 0
            return
        elif self.y < 0 and co.y1 <= 0:
            self.y = 0
            top = False
        if self.x < 0 and co.x1 <= 0:
            self.x = 0
            left = False
        elif self.x > 0 and co.x2 >= self.game.canvas_width:
            self.x = 0
            right = False
        for sprite in self.game.sprites:
            if sprite == self:
                continue
            sprite_co = sprite.coords()
            if sprite.endgame and collide_x(co, sprite_co) and collide_y(co, sprite_co):
                self.game.running = False
            if top and self.y < 0 and collide_above(co, sprite_co):
                self.y = -self.y
                top = False
            if bottom and self.y > 0 and collide_below(self.y, co, sprite_co):
                self.y = sprite_co.y1 - co.y2
                if self.y < 0:
                    self.y = 0
                bottom = False
                top = False
            if bottom and falling and self.y == 0 and co.y2 < self.game.canvas_height and collide_below(1, co, sprite_co):
                falling = False
            if left and self.x < 0 and collide_left(co, sprite_co):
                self.x = 0
                left = False
            if right and self.x > 0 and collide_right(co, sprite_co):
                self.x = 0
                right = False
        if falling and bottom and self.y == 0 and co.y2 < self.game.canvas_height:
            self.y = 4
        self.game.canvas.move(self.image,self.x,self.y)

class DoorSprite(Sprite):
    def __init__(self, game, photo_image, x, y, width, height):
        Sprite.__init__(self, game)
        self.photo_image = photo_image
        self.image = game.canvas.create_image(x, y,image=self.photo_image,anchor='nw')
        self.coordinates = Coords(x, y,x + (width / 2),y + height)
        self.endgame = True

    def coords(self):
        return self.coordinates
 

class Menu:
    def __init__(self):
        self.root = tkinter.Tk()
        self.root.title("Stickman Adventures")
        self.root.geometry("500x500")
        self.bg = tkinter.PhotoImage(file="MenuBG.gif")
        bg_label = tkinter.Label(self.root,image=self.bg)
        bg_label.place(x=0,y=0,relwidth=1,relheight=1)
        title = tkinter.Label(self.root,text="Stickman Adventures",font=("Arial", 24))
        title.pack(pady=50)
        instructions = tkinter.Label(self.root,text="Left Arrow = Move Left\nRight Arrow = Move Right\nSpace Bar = Jump",
        font=("Arial", 12),justify="center")
        instructions.pack(pady=10)
        start_button = tkinter.Button(self.root,text="Level 1",font=("Arial", 16),command=self.start_level1)
        start_button.pack(pady=20)
        quit_button = tkinter.Button(self.root,text="Quit",font=("Arial", 16),command=self.root.destroy)
        quit_button.pack(pady=20)
        self.root.mainloop()
    def start_level1(self):
        self.root.destroy()
        g = Game()
        platform1 = PlatformSprite(g, tkinter.PhotoImage(file="BigPlatform.gif"), 20, 470, 75, 10)
        platform2 = PlatformSprite(g, tkinter.PhotoImage(file="BigPlatform.gif"), 110, 420, 75, 10)
        platform3 = PlatformSprite(g, tkinter.PhotoImage(file="BigPlatform.gif"), 200, 370, 75, 10)
        platform4 = PlatformSprite(g, tkinter.PhotoImage(file="BigPlatform.gif"), 290, 320, 75, 10)
        platform5 = PlatformSprite(g, tkinter.PhotoImage(file="Platform.gif"), 240, 270, 55, 10)
        platform6 = PlatformSprite(g, tkinter.PhotoImage(file="Platform.gif"), 180, 220, 55, 10)
        platform7 = PlatformSprite(g, tkinter.PhotoImage(file="Platform.gif"), 120, 170, 55, 10)
        platform8 = PlatformSprite(g, tkinter.PhotoImage(file="Platform.gif"), 60, 120, 55, 10)
        platform9 = PlatformSprite(g, tkinter.PhotoImage(file="SmallPlatform.gif"), 120, 70, 28, 10)
        g.sprites.append(platform1)
        g.sprites.append(platform2)
        g.sprites.append(platform3)
        g.sprites.append(platform4)
        g.sprites.append(platform5)
        g.sprites.append(platform6)
        g.sprites.append(platform7)
        g.sprites.append(platform8)
        g.sprites.append(platform9)
        door = DoorSprite(g,tkinter.PhotoImage(file="Exit.gif"),120, 35,40, 35)
        g.sprites.append(door)
        sf = StickFigureSprite(g)
        g.sprites.append(sf)
        g.mainloop()
    
Menu()

