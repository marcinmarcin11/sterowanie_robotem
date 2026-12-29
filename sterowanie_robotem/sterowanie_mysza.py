import tkinter as tk
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class SterowanieRobotem(Node):

    def __init__(self):
        super().__init__('sterowanie_mysza')
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.get_logger().info('Start programu')

    def ustaw_predkosc(self, predkosc):
        ruch = Twist()
        ruch.linear.x = float(predkosc)
        self.pub.publish(ruch)


def main():
    rclpy.init()
    robot = SterowanieRobotem()

    okno = tk.Tk()
    okno.title('Sterowanie robotem')
    okno.geometry('400x300')
    okno.resizable(False, False)

    pole = tk.Canvas(okno, width=400, height=300, bg='white')
    pole.pack()

    pole.create_line(0, 150, 400, 150)
    pole.create_text(200, 75, text='Jazda do przodu')
    pole.create_text(200, 225, text='Jazda do tylu')

    try:
        okno.mainloop()
    finally:
        robot.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
