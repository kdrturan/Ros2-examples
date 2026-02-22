#!/usr/bin/env python3
import rclpy
from rclpy.node import Node



class MyFirstNode(Node):
	def __init__(self):
		super().__init__("node_name") #Modify the node name here




def main(args=None):
	rclpy.init(args=args)
	node = MyFirstNode()
	rclpy.spin(node)
	rclpy.shutdown()


if __name__ == "__main__":
	main()
	