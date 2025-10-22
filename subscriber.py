import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class TempSubscriber(Node):
    def __init__(self):
        super().__init__('temp_subscriber')
        self.subscription = self.create_subscription(Float32, 'temperature', self.listener_callback, 10)

    def listener_callback(self, msg):
        self.get_logger().info(f'Received temperature: {msg.data:.2f}°C')

def main():
    rclpy.init()
    node = TempSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
