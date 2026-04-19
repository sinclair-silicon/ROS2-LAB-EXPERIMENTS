import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MyListener(Node):
    def __init__(self):
        super().__init__('my_listener')
        self.subscription = self.create_subscription(
            String,
            'my_topic',
            self.receive_message,
            10
        )

    def receive_message(self, msg):
        self.get_logger().info('I heard: ' + msg.data)

def main():
    rclpy.init()
    node = MyListener()
    rclpy.spin(node)
    rclpy.shutdown()
