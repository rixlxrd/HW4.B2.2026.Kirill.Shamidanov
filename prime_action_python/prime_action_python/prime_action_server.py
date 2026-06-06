import time

import rclpy
from rclpy.action import ActionServer
from rclpy.node import Node

from prime_action_interfaces.action import FindPrimes


class PrimeActionServer(Node):
    def __init__(self):
        super().__init__('prime_action_server')

        self.action_server = ActionServer(
            self,
            FindPrimes,
            'find_primes',
            self.execute_callback
        )

        self.get_logger().info('Prime action server started')

    def is_prime(self, number):
        if number < 2:
            return False

        for divisor in range(2, int(number ** 0.5) + 1):
            if number % divisor == 0:
                return False

        return True

    def execute_callback(self, goal_handle):
        target_number = goal_handle.request.target_number

        self.get_logger().info(f'Received goal: {target_number}')

        primes = []
        current_sum = 0
        current_number = 2

        feedback_msg = FindPrimes.Feedback()

        while current_sum <= target_number:
            if self.is_prime(current_number):
                primes.append(current_number)
                current_sum += current_number

                feedback_msg.current_prime = current_number
                feedback_msg.current_sum = current_sum

                goal_handle.publish_feedback(feedback_msg)

                self.get_logger().info(
                    f'Feedback: prime={current_number}, sum={current_sum}'
                )

                time.sleep(1.0)

            current_number += 1

        goal_handle.succeed()

        result = FindPrimes.Result()
        result.primes = primes

        self.get_logger().info(f'Result: {primes}')

        return result


def main(args=None):
    rclpy.init(args=args)

    node = PrimeActionServer()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
