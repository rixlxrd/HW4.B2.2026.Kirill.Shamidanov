import subprocess
import time

import rclpy
from rclpy.action import ActionClient
from rclpy.node import Node

from prime_action_interfaces.action import FindPrimes


def test_hw4_action_returns_prime_numbers():
    server_process = subprocess.Popen(
        ['ros2', 'run', 'prime_action_python', 'prime_action_server']
    )

    time.sleep(3.0)

    rclpy.init()

    node = Node('test_hw4_action_node')

    action_client = ActionClient(
        node,
        FindPrimes,
        'find_primes'
    )

    assert action_client.wait_for_server(timeout_sec=5.0)

    goal_msg = FindPrimes.Goal()
    goal_msg.target_number = 20

    send_goal_future = action_client.send_goal_async(goal_msg)

    rclpy.spin_until_future_complete(node, send_goal_future, timeout_sec=5.0)

    goal_handle = send_goal_future.result()

    assert goal_handle is not None
    assert goal_handle.accepted

    get_result_future = goal_handle.get_result_async()

    rclpy.spin_until_future_complete(node, get_result_future, timeout_sec=15.0)

    result = get_result_future.result().result

    node.destroy_node()
    rclpy.shutdown()

    server_process.terminate()
    server_process.wait()

    assert list(result.primes) == [2, 3, 5, 7, 11]

