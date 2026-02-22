#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from turtlesim.srv import Spawn
import random
import math
from my_robot_interfaces.msg import TurtleInfo
class SpawnTurtleNode(Node):
	def __init__(self):
		super().__init__("spawn_turtle_node")

		#Publisher
		self.turtle_publisher_ = self.create_publisher(TurtleInfo, "spawned_turtle", 10)

		self.spawn_client_ = self.create_client(Spawn, "spawn")
		self.turtle_counter_ = 0
		self.create_timer(2.0, self.call_spawn_turtle)

	def call_spawn_turtle(self):
		while not self.spawn_client_.wait_for_service(1.0):
			self.get_logger().warn("Waiting connection for spawn server.")
		self.get_logger().info("Has been connected spawn server.")

		request = Spawn.Request()
		request.x = random.uniform(2, 10)
		request.y = random.uniform(2, 10)
		request.theta = random.uniform(0.0, 2 * math.pi)
		request.name = f"spawn_turtle_{self.turtle_counter_}" 
		
		future = self.spawn_client_.call_async(request)
		future.add_done_callback(self.callback_spawn_turtle)

		self.publish_spawned_turtle(request)


	def callback_spawn_turtle(self, future):
		response: Spawn.Response = future.result()
		self.get_logger().info(f"Spawn turtle: {response.name}")
		self.turtle_counter_ += 1

	def publish_spawned_turtle(self, turtle: Spawn.Request):
		msg = TurtleInfo()
		msg.x = turtle.x
		msg.y = turtle.y
		msg.name = turtle.name
		msg.theta = turtle.theta
		self.turtle_publisher_.publish(msg)
		self.get_logger().info(f"Published {msg.name}.")

def main(args=None):
	rclpy.init(args=args)
	node = SpawnTurtleNode()
	rclpy.spin(node)
	rclpy.shutdown()


if __name__ == "__main__":
	main()
	