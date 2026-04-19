import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MyTalker(Node):
    def __init__(self):
        super().__init__('my_talker')
        self.publisher = self.create_publisher(String, 'my_topic', 10)
        self.timer = self.create_timer(1.0, self.publish_message)

    def publish_message(self):
        msg = String()
        msg.data = 'Hello from Sinclair!'
        self.publisher.publish(msg)
        self.get_logger().info('Publishing: ' + msg.data)

def main():
    rclpy.init()
    node = MyTalker()
    rclpy.spin(node)
    rclpy.shutdown()
