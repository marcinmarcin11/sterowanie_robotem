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

    try:
        rclpy.spin(robot)
    except KeyboardInterrupt:
        pass
    finally:
        robot.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
