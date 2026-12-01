# Acknowledgement to the original authors of the code on which this
# example is based.
require 'gosu'

SCREEN_HEIGHT = 400
SCREEN_WIDTH = 400


class GameWindow < Gosu::Window
  def initialize
    super(SCREEN_WIDTH, SCREEN_HEIGHT)
    self.caption = "Gosu Example"

    @square_length = 60
    @done = false
    @is_blue = true
    @x = 30
    @y = 30

    @time = Gosu
  end

  def update
    close if @done 

    # input handling (no event queue like pygame, use button_down?/down?)
    if button_down?(Gosu::KB_LEFT) && (@x - 3 >= 0)
      @x -= 3
    end

    if button_down?(Gosu::KB_RIGHT) && (@x + @square_length + 3 <= SCREEN_WIDTH)
      @x += 3
    end

    if button_down?(Gosu::KB_UP) && (@y - 3 >= 0)
      @y -= 3
    end

    if button_down?(Gosu::KB_DOWN) && (@y + @square_length + 3 <= SCREEN_HEIGHT)
      @y += 3
    end

    if button_down?(Gosu::KB_W) && (@square_length + 3 <= 120)
      @square_length += 3
    end

    if button_down?(Gosu::KB_Q) && (@square_length - 3 >= 0)
      @square_length -= 3
    end

    puts "x is #{@x} y is #{@y} timer is #{Gosu.milliseconds}"
  end

  def draw
    # screen.fill((0, 0, 0))
    Gosu.draw_rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT, Gosu::Color::BLACK)

    if @is_blue
      color = Gosu::Color.rgb(0, 128, 255)
    else
      color = Gosu::Color.rgb(255, 100, 0)
    end

    # rect = pygame.Rect(x, y, 60, 60)
    Gosu.draw_rect(@x, @y, @square_length, @square_length, color)
  end

  def button_down(id)
    if id == Gosu::KB_ESCAPE
      @done = true
    end

    # toggle on space press (edge-triggered)
    if id == Gosu::KB_SPACE
      @is_blue = !@is_blue 
    end
  end
end

window = GameWindow.new
window.show