import tkinter as tk
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class SterowanieRobotem(Node):

    def __init__(self):
        super().__init__('sterowanie_mysza')
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.get_logger().info('Start programu')

        self.declare_parameter('predkosc_jazdy', 0.15)
        self.predkosc_jazdy = self.get_parameter('predkosc_jazdy').value

        self.predkosc = 0.0

    def ustaw_predkosc(self, predkosc):
        ruch = Twist()
        ruch.linear.x = float(predkosc)
        self.pub.publish(ruch)

    def klikniecie(self, event):
        if event.y < 150:
            self.predkosc = self.predkosc_jazdy
        elif event.y > 150:
            self.predkosc = -self.predkosc_jazdy
        else:
            self.predkosc = 0.0

        self.ustaw_predkosc(self.predkosc)

    def zatrzymaj(self, event=None):
        self.predkosc = 0.0
        self.ustaw_predkosc(0.0)


def main():
    rclpy.init()
    robot = SterowanieRobotem()

    okno = tk.Tk()
    okno.title('Sterowanie robotem')
    okno.geometry('400x300')
    okno.resizable(False, False)

    pole = tk.Canvas(okno, width=400, height=300, bg='white',
                     highlightthickness=0)
    pole.pack()

    pole.create_line(0, 150, 400, 150)
    pole.create_text(200, 75, text='Jazda do przodu')
    pole.create_text(200, 225, text='Jazda do tylu')

    pole.bind('<Button-1>', robot.klikniecie)
    pole.bind('<ButtonRelease-1>', robot.zatrzymaj)

    def wyslij_ruch():
        robot.ustaw_predkosc(robot.predkosc)
        okno.after(100, wyslij_ruch)

    wyslij_ruch()

    try:
        okno.mainloop()
    finally:
        if rclpy.ok():
            robot.zatrzymaj()
        robot.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
    