#!/usr/bin/env python3
import rclpy
import time
import threading
from rclpy.node import Node
from std_msgs.msg import String, Float32
from example_interfaces.srv import AddTwoInts

class DoTaskActionServer(Node):
    def __init__(self):
        super().__init__('do_task_action_server')
        self.feedback_pub = self.create_publisher(Float32, 'task_feedback', 10)
        self.status_pub = self.create_publisher(String, 'task_status', 10)
        self.srv = self.create_service(AddTwoInts, 'do_task', self.handle_goal)
        self.get_logger().info("Action Server is ready!")

    def handle_goal(self, request, response):
        task_duration = request.a
        self.get_logger().info(f"Received goal: task duration = {task_duration}s")
        thread = threading.Thread(target=self.execute_task, args=(task_duration,))
        thread.start()
        response.sum = task_duration
        return response

    def execute_task(self, total_duration):
        for i in range(1, 11):
            progress = (i / 10.0) * 100
            msg = Float32()
            msg.data = progress
            self.feedback_pub.publish(msg)
            self.get_logger().info(f"Progress: {progress}%")
            time.sleep(total_duration / 10.0)
        status = String()
        status.data = "Task completed successfully!"
        self.status_pub.publish(status)
        self.get_logger().info("Task completed successfully!")

def main(args=None):
    rclpy.init(args=args)
    node = DoTaskActionServer()
    rclpy.spin(node)

if __name__ == '__main__':
    main()
