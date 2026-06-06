import sys

import rclpy
from rclpy.action import ActionClient
from rclpy.node import Node

from prime_action_interfaces.action import FindPrimes


class PrimeActionClient(Node):
    def __init__(self):
        super().__init__('prime_action_client')

        self.action_client = ActionClient(
            self,
            FindPrimes,
            'find_primes'
        )

    def send_goal(self, target_number):
        goal_msg = FindPrimes.Goal()
        goal_msg.target_number = target_number

        self.get_logger().info(f'Sending goal: {target_number}')

        self.action_client.wait_for_server()

        self.send_goal_future = self.action_client.send_goal_async(
            goal_msg,
            feedback_callback=self.feedback_callback
        )

        self.send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()

        if not goal_handle.accepted:
            self.get_logger().info('Goal rejected')
            return

        self.get_logger().info('Goal accepted')

        self.get_result_future = goal_handle.get_result_async()
        self.get_result_future.add_done_callback(self.get_result_callback)

    def feedback_callback(self, feedback_msg):
        feedback = feedback_msg.feedback

        self.get_logger().info(
            f'Feedback: current prime = {feedback.current_prime}, '
            f'current sum = {feedback.current_sum}'
        )

    def get_result_callback(self, future):
        result = future.result().result

        self.get_logger().info(f'Result primes: {list(result.primes)}')

        rclpy.shutdown()


def main(args=None):
    rclpy.init(args=args)

    node = PrimeActionClient()

    if len(sys.argv) > 1:
        target_number = int(sys.argv[1])
    else:
        target_number = 20

    node.send_goal(target_number)

    rclpy.spin(node)


if __name__ == '__main__':
    main()
