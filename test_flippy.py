from base_robot import BaseRobot
from current_robot import current_robot

# This is a mission program. You will have one of these for each "mission"
# Normally a mission is one run from base, but there are ways to do more than
# that if needed.


def run(br: BaseRobot):
    # br.driveForDistance(300, 200)
    # br.robot.turn(-15)
    # br.driveForDistance(300, 200)
    # br.robot.arc(-1000, distance=-600)
    br.driveForDistance(350, 200)
    br.robot.arc(-650, distance=150)
    br.driveForDistance(-1000, 200)


# red to blue
if __name__ == "__main__":
    r = current_robot()
    run(r)
