import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class TalkerNode(Node):
    def __init__(self):
        super().__init__('talker_node')
        self.publisher = self.create_publisher(String, 'group_info', 10)
        self.timer = self.create_timer(1/10, self.publish_info)

    def publish_info(self):
        msg = String()
        msg.data = "Amaechina Sinclair Ifeanyi, Group 2, Matric: 230407058"
        self.publisher.publish(msg)
        self.get_logger().info(f'Publishing: {msg.data}')

def main(args=None):
    rclpy.init(args=args)
    node = TalkerNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
