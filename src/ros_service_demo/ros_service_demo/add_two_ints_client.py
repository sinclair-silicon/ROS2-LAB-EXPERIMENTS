#!/usr/bin/env python3
import sys
import rclpy
from example_interfaces.srv import AddTwoInts

def main():
    rclpy.init()
    node = rclpy.create_node('add_two_ints_client')
    client = node.create_client(AddTwoInts, 'add_two_ints')
    while not client.wait_for_service(timeout_sec=1.0):
        node.get_logger().info('Waiting for service...')
    request = AddTwoInts.Request()
    request.a = int(sys.argv[1])
    request.b = int(sys.argv[2])
    future = client.call_async(request)
    rclpy.spin_until_future_complete(node, future)
    result = future.result()
    node.get_logger().info(f"Result: {request.a} + {request.b} = {result.sum}")
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
