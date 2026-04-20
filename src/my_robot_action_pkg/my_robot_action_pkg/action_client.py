#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String, Float32
from example_interfaces.srv import AddTwoInts

class DoTaskActionClient(Node):
    def __init__(self):
        super().__init__('do_task_action_client')
        self.feedback_sub = self.create_subscription(
            Float32, 'task_feedback', self.feedback_callback, 10)
        self.status_sub = self.create_subscription(
            String, 'task_status', self.status_callback, 10)
        self.client = self.create_client(AddTwoInts, 'do_task')
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for server...')
        self.get_logger().info('Server found! Sending goal...')
        self.send_goal(15)

    def send_goal(self, task_duration):
        request = AddTwoInts.Request()
        request.a = task_duration
        request.b = 0
        self.client.call_async(request)

    def feedback_callback(self, msg):
        self.get_logger().info(f'Feedback: {msg.data}%')

    def status_callback(self, msg):
        self.get_logger().info(f'Result: {msg.data}')

def main(args=None):
    rclpy.init(args=args)
    node = DoTaskActionClient()
    rclpy.spin(node)

if __name__ == '__main__':
    main()
