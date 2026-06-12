from graphics import Canvas
import random
import time
    
CANVAS_WIDTH     = 400
CANVAS_HEIGHT    = 400
LANE_WIDTH       = 50
LANE_HEIGHT      = 10
LANE_GAP         = 100
BODY_HEIGHT      = 20
BODY_WIDTH_CAR   = 40
BODY_WIDTH_TRUCK = 80
BODY_WIDTH_AUTO  = 30
TYRE_WIDTH       = 5

def main():
    canvas = Canvas(CANVAS_WIDTH, CANVAS_HEIGHT)
    Create_Lanes(canvas)
    x = CANVAS_WIDTH / 8
    y = CANVAS_HEIGHT / 2

    Player      = Create_car(canvas, x, y)
    Race_Stripe = canvas.create_line(x - BODY_WIDTH_CAR / 2, y + BODY_HEIGHT / 4, x + BODY_WIDTH_CAR, y + BODY_HEIGHT / 4, "white")
    Player.append(Race_Stripe)

    Final_Score = Play_Game(canvas, Player, x, y) 

    canvas.clear()
    Game       = canvas.create_text( CANVAS_WIDTH / 2 - CANVAS_WIDTH / 4, CANVAS_HEIGHT / 2 - CANVAS_HEIGHT / 8, "Game", 'Courier', 60, "Red")
    Over       = canvas.create_text( CANVAS_WIDTH / 2 - CANVAS_WIDTH / 8, CANVAS_HEIGHT / 2, "Over!", 'Courier', 60, "Red")
    Score_text = canvas.create_text(CANVAS_WIDTH / 4 + 30 , 10, "SCORE:" + str(Final_Score) , "Courier", 30, "Red")

def Colour_Code():
    return f"#{random.randint(0, 0xFFFFFF):06x}"
    
def Play_Game(canvas, Player, x, y):
    Score       = 0
    Obstacle_1  = Create_car(canvas, CANVAS_WIDTH * 7 / 8, CANVAS_HEIGHT / 2)
    Lane_Choice   = [CANVAS_HEIGHT / 6, CANVAS_HEIGHT / 2, CANVAS_HEIGHT * 5 / 6]
    Obstacle_type = [Create_car, Create_auto, Create_truck]
    i             = random.randint(0,2)
    a             = random.randint(0,2)
    Obstacle_2    = []
    Score_text    = canvas.create_text(CANVAS_WIDTH / 4 + 60 , 10, "xxx" , "Courier", 15, "Red")

    Front_of_Player = x - BODY_WIDTH_CAR / 2 - TYRE_WIDTH
    while True:
        canvas.delete(Score_text)
        Score_text        = canvas.create_text(CANVAS_WIDTH / 4 + 60 , 10, "SCORE:" + str(Score) , "Courier", 15, "Red")
        End_of_Obstacle_1 = canvas.get_left_x(Obstacle_1[3]) + canvas.get_object_width(Obstacle_1[3]) 

        if End_of_Obstacle_1 < CANVAS_WIDTH / 2:
            j          = random.randint(0,2)
            b          = random.randint(0,2)
            Obstacle_2 = Obstacle_type[b](canvas, CANVAS_WIDTH * 7 / 8, Lane_Choice[j])
            Temp       = Obstacle_1
            Obstacle_1 = Obstacle_2
            Obstacle_2 = Temp

        Left_Bound_of_Player   = canvas.get_left_x(Player[3])
        Top_Bound_of_Player    = canvas.get_top_y(Player[4])
        Right_Bound_of_Player  = canvas.get_left_x(Player[4]) + canvas.get_object_width(Player[4])
        Bottom_Bound_of_Player = canvas.get_top_y(Player[3]) + canvas.get_object_height(Player[3])
        if Left_Bound_of_Player < 0 or Right_Bound_of_Player > CANVAS_WIDTH:
            return

        Velocity_x = -40
        Velocity_y = 0
        for part in Obstacle_1:
            canvas.move(part, Velocity_x, Velocity_y)
        Front_of_Player -= Velocity_x
        if (Obstacle_2):
            for part in Obstacle_2:
                canvas.move(part, Velocity_x, Velocity_y)
            Front_of_Player -= Velocity_x
        if (Obstacle_2):
            End_of_Obstacle2 = canvas.get_left_x(Obstacle_2[3]) + canvas.get_object_width(Obstacle_2[3]) 
            if End_of_Obstacle2 < 0:
                Score += 10
                Obstacle_2 = []
        time.sleep(0.1)
        Move_Player(canvas, x, y, Player, Top_Bound_of_Player, Bottom_Bound_of_Player)

        Collisions = canvas.find_overlapping(Left_Bound_of_Player, Top_Bound_of_Player, Right_Bound_of_Player, Bottom_Bound_of_Player)
        for i in range(len(Collisions)):
            if i > 4:
                return Score    


def Move_Player(canvas, x, y, Player, Top_Bound_of_Player, Bottom_Bound_of_Player):
    key = canvas.get_last_key_press()
    if key == "LEFT_ARROW" :
        for part in Player:
            canvas.move(part, - CANVAS_HEIGHT / 3, 0)
    elif key == "RIGHT_ARROW":
        for part in Player:
            canvas.move(part, CANVAS_HEIGHT / 3, 0)
    elif key == "UP_ARROW":
        if Top_Bound_of_Player > 52:
            for part in Player:
                canvas.move(part,0, -CANVAS_HEIGHT / 3)
    elif key == "DOWN_ARROW":
        if Bottom_Bound_of_Player <= 300:
            for part in Player:
                canvas.move(part, 0, CANVAS_HEIGHT / 3)
    time.sleep(0.1)



def Create_car(canvas, x, y):
    Color = Colour_Code()
    Left_Back_Tyre_Car  = canvas.create_oval(x - BODY_WIDTH_CAR / 2 - TYRE_WIDTH, y + BODY_HEIGHT / 2, x, y + TYRE_WIDTH + BODY_HEIGHT, "black" , "white")
    Right_Back_Tyre_Car = canvas.create_oval(x + BODY_WIDTH_CAR / 2, y + BODY_HEIGHT / 2, x + TYRE_WIDTH + BODY_WIDTH_CAR, y + TYRE_WIDTH + BODY_HEIGHT, "black" , "white")
    Left_Top_Tyre_Car   = canvas.create_oval(x - BODY_WIDTH_CAR / 2 - TYRE_WIDTH, y - BODY_HEIGHT / 2 - TYRE_WIDTH, x, y, "black" , "white")
    Right_Top_Tyre_Car  = canvas.create_oval(x + BODY_WIDTH_CAR / 2, y - BODY_HEIGHT / 2 - TYRE_WIDTH, x + TYRE_WIDTH + BODY_WIDTH_CAR, y, "black" , "white")
    Body_car            = canvas.create_rectangle(x - BODY_WIDTH_CAR / 2, y - BODY_HEIGHT / 2, x + BODY_WIDTH_CAR, y + BODY_HEIGHT, Color)

    return [Body_car, Left_Back_Tyre_Car, Left_Top_Tyre_Car, Right_Back_Tyre_Car, Right_Top_Tyre_Car]
    
def Create_auto(canvas, x, y):
    Left_Tyre_Auto       = canvas.create_oval(x - BODY_WIDTH_AUTO - TYRE_WIDTH / 2, y - TYRE_WIDTH, x - BODY_WIDTH_AUTO + TYRE_WIDTH * 7 / 4, y + TYRE_WIDTH)
    Right_Top_Tyre_Auto  = canvas.create_oval(x + TYRE_WIDTH / 2, y - BODY_WIDTH_AUTO / 2 - TYRE_WIDTH / 2, x + 5 / 2 * TYRE_WIDTH, y - BODY_WIDTH_AUTO / 2 + 3 / 2 * TYRE_WIDTH)
    Right_Back_Tyre_Auto = canvas.create_oval(x + TYRE_WIDTH / 2, y + BODY_WIDTH_AUTO / 2 - 3 / 2 * TYRE_WIDTH, x + 5 / 2 * TYRE_WIDTH, y + BODY_WIDTH_AUTO / 2 + TYRE_WIDTH / 2)
    Triangle_Body_Auto   = canvas.create_polygon(x - BODY_WIDTH_AUTO, y, x - BODY_WIDTH_AUTO / 2, y + BODY_WIDTH_AUTO / 3, x, y + BODY_WIDTH_AUTO / 2, x, y - BODY_WIDTH_AUTO / 2, x - BODY_WIDTH_AUTO / 2, y - BODY_WIDTH_AUTO / 3, color = "Yellow")
    Rectangle_Body_Auto  = canvas.create_rectangle(x, y - BODY_WIDTH_AUTO / 2, x + 10, y + BODY_WIDTH_AUTO / 2, "Green")

    return [Triangle_Body_Auto, Rectangle_Body_Auto, Left_Tyre_Auto, Right_Top_Tyre_Auto, Right_Back_Tyre_Auto]
 
def Create_truck(canvas, x, y):
    Color = Colour_Code()

    Left_back_Tyre_Truck   = canvas.create_oval(x - BODY_WIDTH_TRUCK / 2, y + BODY_HEIGHT / 2, x - BODY_WIDTH_TRUCK / 6 + TYRE_WIDTH, y + TYRE_WIDTH + BODY_HEIGHT * 3 / 2)
    Right_Back_Tyre_Truck  = canvas.create_oval(x + BODY_WIDTH_TRUCK * 2 / 3 - TYRE_WIDTH, y + BODY_HEIGHT / 2, x + BODY_WIDTH_TRUCK, y + TYRE_WIDTH + BODY_HEIGHT * 3 / 2)
    Left_Top_Tyre_Truck    = canvas.create_oval(x - BODY_WIDTH_TRUCK / 2, y - BODY_HEIGHT * 3 / 4 - TYRE_WIDTH, x - BODY_WIDTH_TRUCK / 6 + TYRE_WIDTH, y + BODY_HEIGHT / 4)
    Right_Top_Tyre_Truck   = canvas.create_oval(x + BODY_WIDTH_TRUCK * 2 / 3 - TYRE_WIDTH, y - BODY_HEIGHT * 3 / 4 - TYRE_WIDTH, x + BODY_WIDTH_TRUCK, y + BODY_HEIGHT / 4)
    Middle_Top_Tyre_Truck  = canvas.create_oval(x - 3 * TYRE_WIDTH + BODY_WIDTH_TRUCK / 3, y - BODY_HEIGHT * 3 / 4 - TYRE_WIDTH, x + BODY_WIDTH_TRUCK * 2 / 3 - 2 * TYRE_WIDTH, y + BODY_HEIGHT / 4)
    Middle_Back_Tyre_Truck = canvas.create_oval(x - 3 * TYRE_WIDTH + BODY_WIDTH_TRUCK / 3, y + BODY_HEIGHT / 2, x + BODY_WIDTH_TRUCK * 2 / 3 - 2 * TYRE_WIDTH, y + TYRE_WIDTH + BODY_HEIGHT * 3 / 2)
    Small_Body_Truck       = canvas.create_rectangle(x - BODY_WIDTH_TRUCK / 2, y - BODY_HEIGHT / 2, x, y + BODY_HEIGHT, Color)
    Big_Body_Truck         = canvas.create_rectangle(x + 3, y - BODY_HEIGHT / 2, x + BODY_WIDTH_TRUCK, y + BODY_HEIGHT, Color)
    
    return [Small_Body_Truck, Big_Body_Truck, Right_Back_Tyre_Truck, Right_Top_Tyre_Truck, Left_back_Tyre_Truck, Left_Top_Tyre_Truck, Middle_Top_Tyre_Truck, Middle_Back_Tyre_Truck]

def Create_Lanes(canvas):
    Lane_Dash_1 = 20
    Lane_Dash_2 = 120
    Lane_Dash_3 = 220
    Lane_1_Height = CANVAS_HEIGHT / 3 - LANE_HEIGHT / 2
    Lane_2_Height = CANVAS_HEIGHT * 2 / 3 - LANE_HEIGHT / 2
    for i in range(4):
        canvas.create_rectangle(Lane_Dash_1 + (i * LANE_GAP), Lane_1_Height, Lane_Dash_1 + LANE_WIDTH + (i * LANE_GAP), Lane_1_Height + LANE_HEIGHT, "black", "white")
    for i in range(4):
        canvas.create_rectangle(Lane_Dash_1 + (i * LANE_GAP), Lane_2_Height, Lane_Dash_1 + LANE_WIDTH + (i * LANE_GAP), Lane_2_Height + LANE_HEIGHT, "black", "white")



if __name__ == '__main__':
    main()