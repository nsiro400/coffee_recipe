# SPDX-FileCopyrightText: 2026 Shiro Nagashima <n.siro400@gmail.com>
# SPDX-License-Identifier: BSD-3-Clause

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64, String


class RecipeCalculator(Node):
    def __init__(self):
        super().__init__('recipe_calculator')
        self.sub = self.create_subscription(
            Float64, 'beans_weight', self.cb, 10
        )
        self.pub = self.create_publisher(String, 'brew_recipe', 10)

    def cb(self, msg):
        weight = msg.data
        if weight <= 0.0:
            self.get_logger().warn(f'Invalid bean weight: {weight} g')
            return

        total = weight * 15.0
        bloom = weight * 3.0
        pour = (total - bloom) / 2.0

        out = String()
        out.data = (
            f'Total: {total:.1f} ml | '
            f'Bloom: {bloom:.1f} ml | '
            f'2nd: {pour:.1f} ml | '
            f'3rd: {pour:.1f} ml'
        )
        self.pub.publish(out)
        self.get_logger().info(out.data)


def main():
    rclpy.init()
    node = RecipeCalculator()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
