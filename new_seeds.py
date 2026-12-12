from base_robot import BaseRobot
from current_robot import current_robot
from pybricks.tools import wait

# This is a mission program. You will have one of these for each "mission"
# Normally a mission is one run from base, but there are ways to do more than
# that if needed.


def run(br: BaseRobot):
    br.driveForDistance(90, 200)
    br.robot.turn(45)
    br.rightAttachmentMotor.run_until_stalled(-200, duty_limit=50)
    br.driveForDistance(400, 200)
    br.rightDriveMotor.settings(max_voltage=3000)
    br.leftDriveMotor.settings(max_voltage=3000)
    br.robot.straight(2000, wait=False)
    # br.driveForDistance(400, 250)
    # br.rightDriveMotor.dc(35)
    # br.leftDriveMotor.dc(30)
    while br.robot.stalled() == False:
        br.hub.display.char("a")
    br.robot.stop()
    br.driveForDistance(-20, 200)
    # br.rightAttachmentMotor.run_until_stalled(200, duty_limit=60)
    br.rightAttachmentMotor.run_angle(80, 400, wait=False)
    wait(120)
    br.driveForDistance(-1000, 200)
    br.rightDriveMotor.settings(max_voltage=9000)
    br.leftDriveMotor.settings(max_voltage=9000)


# red to blue
if __name__ == "__main__":
    r = current_robot()
    run(r)
