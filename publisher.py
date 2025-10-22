import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import random
import time

class TempPublisher(Node):
    def __init__(self):
        super().__init__('temp_publisher')
        self.publisher = self.create_publisher(Float32, 'temperature', 10)
        self.timer = self.create_timer(1.0, self.publish_temp)

    def publish_temp(self):
        temp = random.uniform(20.0, 40.0)
        msg = Float32()
        msg.data = temp
        self.publisher.publish(msg)
        self.get_logger().info(f'Published temperature: {temp:.2f}°C')

def main():
    rclpy.init()
    node = TempPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
