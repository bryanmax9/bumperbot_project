import rclpy 
from rclpy.node import Node
from std_msgs.msg import String

class SimplePublisher(Node):
    def __init__(self):
        super().__init__("simple_publisher") #initialize the component of the Node class we are inheriting from rclpy and name the node "simple_publisher"

        self.pub_ = self.create_publisher(String, "chatter", 10) #create the publisher that sends string messages into the "chatter" topic with a queue size of 10 (how many messages can be held while waiting to be sent)

        self.counter_ = 0 # count number of messages that we publish though the chatter topic
        self.frequency_ = 1.0 # time in seconds between messages (a period, not Hz): 1.0 = 1 message per second, 2.0 = 1 message every 2 seconds

        self.get_logger().info("Publishing at %d Hz" % self.frequency_)

        self.timer_ = self.create_timer(self.frequency_, self.timerCallback) # created timer object to define ros2 timer that executes a especific function repeateadly  with a certain frequency that we want to execute the function

    def timerCallback(self):
        msg = String()
        msg.data = "Hello ROS 2 - Counter: %d" % self.counter_

        self.pub_.publish(msg)
        self.counter_ += 1

def main():
    rclpy.init() # initialize the ROS2 interface
    simple_publisher = SimplePublisher()
    rclpy.spin(simple_publisher) #too keep the node up and running of simple_publisher
    
    # if we terminate we are gonna ensure its properly destroyed
    simple_publisher.destroy_node()
    rclpy.shutdown()



if __name__ == '__main__':
    main()