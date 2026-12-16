from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.robotics import DriveBase
from pybricks.parameters import Port, Direction
from pybricks.tools import wait, StopWatch
from pybricks.parameters import Button, Color
from bot import Bot 

bot = Bot(gyro_use=True)

bot.DB.settings(straight_acceleration=500)

for i in range(0,20):
    bot.DB.drive(400, 0)
    print(bot.color_sensors["left"].color())
    while not bot.color_sensors["left"].color() == Color.NONE:
        wait(1)
    print("Done")
    bot.DB.hold()
    bot.DB.straight(-bot.DB.distance())
    bot.turn(40)

